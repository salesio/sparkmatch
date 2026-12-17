import 'dart:async';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/foundation.dart';

class PhoneAuthService {
  static final PhoneAuthService _instance = PhoneAuthService._internal();
  factory PhoneAuthService() => _instance;
  PhoneAuthService._internal();

  ConfirmationResult? _webConfirmationResult;
  String? _mobileVerificationId;
  int? _mobileResendToken;

  ConfirmationResult? get webConfirmationResult => _webConfirmationResult;
  String? get mobileVerificationId => _mobileVerificationId;

  /// Send verification SMS code to phone number (e.g. "+258841234567")
  Future<void> sendVerificationCode({
    required String phoneNumber,
    required Function(String verificationId) onCodeSent,
    required Function(FirebaseAuthException error) onVerificationFailed,
    required Function(PhoneAuthCredential credential) onAutoVerified,
    required Function(String verificationId) onTimeout,
  }) async {
    final cleanPhone = phoneNumber.replaceAll(RegExp(r'\s+'), '');

    if (kIsWeb) {
      try {
        _webConfirmationResult = await FirebaseAuth.instance.signInWithPhoneNumber(
          cleanPhone,
        );
        onCodeSent(_webConfirmationResult?.verificationId ?? 'web_verification_id');
      } on FirebaseAuthException catch (e) {
        onVerificationFailed(e);
      } catch (e) {
        onVerificationFailed(
          FirebaseAuthException(
            code: 'web-phone-error',
            message: e.toString(),
          ),
        );
      }
    } else {
      await FirebaseAuth.instance.verifyPhoneNumber(
        phoneNumber: cleanPhone,
        timeout: const Duration(seconds: 60),
        verificationCompleted: (PhoneAuthCredential credential) async {
          onAutoVerified(credential);
        },
        verificationFailed: (FirebaseAuthException e) {
          onVerificationFailed(e);
        },
        codeSent: (String verificationId, int? resendToken) {
          _mobileVerificationId = verificationId;
          _mobileResendToken = resendToken;
          onCodeSent(verificationId);
        },
        codeAutoRetrievalTimeout: (String verificationId) {
          _mobileVerificationId = verificationId;
          onTimeout(verificationId);
        },
        forceResendingToken: _mobileResendToken,
      );
    }
  }

  /// Verify the SMS code and complete sign-in
  Future<UserCredential> verifySmsCode({
    required String smsCode,
    String? verificationId,
  }) async {
    final cleanCode = smsCode.trim().replaceAll(' ', '');

    if (kIsWeb) {
      if (_webConfirmationResult != null) {
        return await _webConfirmationResult!.confirm(cleanCode);
      } else {
        throw FirebaseAuthException(
          code: 'session-expired',
          message: 'Sessão de verificação expirada. Por favor solicita um novo código SMS.',
        );
      }
    } else {
      final vid = verificationId ?? _mobileVerificationId;
      if (vid == null || vid.isEmpty) {
        throw FirebaseAuthException(
          code: 'invalid-verification-id',
          message: 'Identificador de verificação não encontrado. Por favor solicita um novo código.',
        );
      }
      final credential = PhoneAuthProvider.credential(
        verificationId: vid,
        smsCode: cleanCode,
      );
      return await FirebaseAuth.instance.signInWithCredential(credential);
    }
  }
}
