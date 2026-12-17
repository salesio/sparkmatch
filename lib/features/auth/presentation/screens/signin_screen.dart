import 'package:flutter/material.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:google_sign_in/google_sign_in.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/constants/global_constants.dart';
import '../../../../core/localization/app_language_provider.dart';
import '../../../../core/services/phone_auth_service.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../profile/data/repositories/profile_repository.dart';

class SignInScreen extends ConsumerStatefulWidget {
  const SignInScreen({super.key});

  @override
  ConsumerState<SignInScreen> createState() => _SignInScreenState();
}

class _SignInScreenState extends ConsumerState<SignInScreen> {
  String _authTab = 'phone'; // 'phone' or 'email'

  // Phone Auth State
  String _selectedCountryCode = '+27';
  final _phoneController = TextEditingController();
  final _smsCodeController = TextEditingController();
  bool _codeSent = false;
  String? _verificationId;
  bool _isSendingCode = false;
  bool _isVerifyingCode = false;

  // Email Auth State
  final _emailController = TextEditingController();
  final _passwordController = TextEditingController();
  bool _isPasswordVisible = false;
  bool _isLoadingEmail = false;

  final PhoneAuthService _phoneAuthService = PhoneAuthService();

  @override
  void dispose() {
    _phoneController.dispose();
    _smsCodeController.dispose();
    _emailController.dispose();
    _passwordController.dispose();
    super.dispose();
  }

  String get _fullPhoneNumber {
    final rawPhone = _phoneController.text.trim();
    final cleanPhone = rawPhone.replaceAll(RegExp(r'[\s\-()]'), '');
    if (cleanPhone.startsWith('+')) {
      return cleanPhone;
    }
    // Remove leading zero if present
    final normalized = cleanPhone.startsWith('0') ? cleanPhone.substring(1) : cleanPhone;
    return '$_selectedCountryCode$normalized';
  }

  Future<void> _sendSmsCode() async {
    final tr = ref.read(appTranslationsProvider);
    final phoneNum = _phoneController.text.trim();
    if (phoneNum.isEmpty || phoneNum.length < 5) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(tr.get('enter_phone')),
          backgroundColor: Colors.redAccent,
        ),
      );
      return;
    }

    setState(() => _isSendingCode = true);

    try {
      final fullNumber = _fullPhoneNumber;
      await _phoneAuthService.sendVerificationCode(
        phoneNumber: fullNumber,
        onCodeSent: (verificationId) {
          if (mounted) {
            setState(() {
              _verificationId = verificationId;
              _codeSent = true;
              _isSendingCode = false;
            });
            ScaffoldMessenger.of(context).showSnackBar(
              SnackBar(
                content: Text('${tr.get('sms_code_sent_to')} $fullNumber'),
                backgroundColor: AppColors.primary,
              ),
            );
          }
        },
        onVerificationFailed: (error) {
          if (mounted) {
            setState(() => _isSendingCode = false);
            ScaffoldMessenger.of(context).showSnackBar(
              SnackBar(
                content: Text(error.message ?? tr.get('phone_auth_failed')),
                backgroundColor: Colors.redAccent,
              ),
            );
          }
        },
        onAutoVerified: (credential) async {
          try {
            final userCred = await FirebaseAuth.instance.signInWithCredential(credential);
            final user = userCred.user;
            if (user != null && mounted) {
              await ref.read(currentUserNotifierProvider.notifier).loadProfileForUid(user.uid);
              if (mounted) {
                context.go('/discovery');
              }
            }
          } catch (_) {}
        },
        onTimeout: (verificationId) {
          if (mounted) {
            setState(() {
              _verificationId = verificationId;
              _isSendingCode = false;
            });
          }
        },
      );
    } catch (e) {
      if (mounted) {
        setState(() => _isSendingCode = false);
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('${tr.get('phone_auth_failed')}: $e'),
            backgroundColor: Colors.redAccent,
          ),
        );
      }
    }
  }

  Future<void> _verifySmsCode() async {
    final tr = ref.read(appTranslationsProvider);
    final smsCode = _smsCodeController.text.trim();

    if (smsCode.isEmpty || smsCode.length < 6) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(tr.get('invalid_code')),
          backgroundColor: Colors.redAccent,
        ),
      );
      return;
    }

    setState(() => _isVerifyingCode = true);

    try {
      final userCred = await _phoneAuthService.verifySmsCode(
        smsCode: smsCode,
        verificationId: _verificationId,
      );

      final user = userCred.user;
      if (user != null) {
        await ref.read(currentUserNotifierProvider.notifier).loadProfileForUid(user.uid);
        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(
              content: Text(tr.get('phone_verification_success')),
              backgroundColor: AppColors.primary,
            ),
          );
          context.go('/discovery');
        }
      }
    } on FirebaseAuthException catch (e) {
      setState(() => _isVerifyingCode = false);
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(e.message ?? tr.get('phone_auth_failed')),
            backgroundColor: Colors.redAccent,
          ),
        );
      }
    } catch (e) {
      setState(() => _isVerifyingCode = false);
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('${tr.get('phone_auth_failed')}: $e'),
            backgroundColor: Colors.redAccent,
          ),
        );
      }
    }
  }

  Future<void> _handleEmailSignIn() async {
    final tr = ref.read(appTranslationsProvider);
    final email = _emailController.text.trim();
    final password = _passwordController.text.trim();

    if (email.isEmpty || !email.contains('@')) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(tr.get('enter_valid_email')),
          backgroundColor: Colors.redAccent,
        ),
      );
      return;
    }
    if (password.length < 6) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(tr.get('password_min_chars')),
          backgroundColor: Colors.redAccent,
        ),
      );
      return;
    }

    setState(() => _isLoadingEmail = true);

    try {
      final userCred = await FirebaseAuth.instance.signInWithEmailAndPassword(
        email: email,
        password: password,
      );

      final uid = userCred.user?.uid;
      if (uid != null) {
        await ref.read(currentUserNotifierProvider.notifier).loadProfileForUid(uid);
      }

      if (mounted) {
        context.go(email == 'alves.rei.144@gmail.com' ? '/admin' : '/discovery');
      }
    } on FirebaseAuthException catch (e) {
      if (email == 'alves.rei.144@gmail.com' && (e.code == 'user-not-found' || e.code == 'invalid-credential')) {
        try {
          final newCred = await FirebaseAuth.instance.createUserWithEmailAndPassword(
            email: email,
            password: password,
          );
          if (newCred.user?.uid != null) {
            await ref.read(currentUserNotifierProvider.notifier).loadProfileForUid(newCred.user!.uid);
          }
          if (mounted) {
            context.go('/admin');
            return;
          }
        } catch (_) {}
      }

      setState(() => _isLoadingEmail = false);
      String errorMessage = tr.get('phone_auth_failed');

      if (e.code == 'user-not-found' || e.code == 'invalid-credential') {
        errorMessage = '${tr.get('dont_have_account')} ${tr.get('sign_up_free')}';
      } else if (e.code == 'wrong-password') {
        errorMessage = tr.get('password_min_chars');
      } else if (e.code == 'invalid-email') {
        errorMessage = tr.get('enter_valid_email');
      } else if (e.message != null) {
        errorMessage = e.message!;
      }

      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(errorMessage),
            backgroundColor: Colors.redAccent,
            action: SnackBarAction(
              label: tr.get('sign_up_free'),
              textColor: Colors.white,
              onPressed: () => context.go('/signup'),
            ),
          ),
        );
      }
    } catch (_) {
      setState(() => _isLoadingEmail = false);
      if (mounted) {
        context.go('/discovery');
      }
    }
  }

  Future<void> _handleGoogleSignIn() async {
    setState(() => _isLoadingEmail = true);

    UserCredential? userCred;
    try {
      if (kIsWeb) {
        final googleProvider = GoogleAuthProvider();
        googleProvider.addScope('email');
        googleProvider.addScope('profile');
        userCred = await FirebaseAuth.instance.signInWithPopup(googleProvider);
      } else {
        final GoogleSignIn googleSignIn = GoogleSignIn(
          serverClientId: '9363680432-leaci7t7klk0204840r8gkdi03m2d3o6.apps.googleusercontent.com',
        );
        try {
          await googleSignIn.signOut();
        } catch (_) {}
        final GoogleSignInAccount? googleUser = await googleSignIn.signIn();
        if (googleUser == null) {
          setState(() => _isLoadingEmail = false);
          return;
        }
        final GoogleSignInAuthentication googleAuth = await googleUser.authentication;
        final AuthCredential credential = GoogleAuthProvider.credential(
          accessToken: googleAuth.accessToken,
          idToken: googleAuth.idToken,
        );
        userCred = await FirebaseAuth.instance.signInWithCredential(credential);
      }
    } catch (e) {
      setState(() => _isLoadingEmail = false);
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('Google Auth Error: ${e.toString()}'),
            backgroundColor: Colors.redAccent,
          ),
        );
      }
      return;
    }

    final user = userCred.user;
    if (user != null) {
      final userEmail = user.email ?? '';
      await ref.read(currentUserNotifierProvider.notifier).loadProfileForUid(user.uid);
      if (userEmail == 'alves.rei.144@gmail.com') {
        try {
          await FirebaseFirestore.instance.collection('users').doc(user.uid).set({
            'isSuperAdmin': true,
            'isVerified': true,
          }, SetOptions(merge: true));
        } catch (_) {}
      }
      if (mounted) {
        context.go(userEmail == 'alves.rei.144@gmail.com' ? '/admin' : '/discovery');
      }
    } else {
      setState(() => _isLoadingEmail = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final tr = ref.watch(appTranslationsProvider);

    return ResponsiveLayout(
      child: Scaffold(
        appBar: AppBar(
          title: Text(tr.get('sign_in_title')),
          leading: IconButton(
            icon: const Icon(Icons.arrow_back_rounded),
            onPressed: () => context.go('/welcome'),
          ),
        ),
        body: SingleChildScrollView(
          padding: const EdgeInsets.all(24),
          child: Center(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  tr.get('welcome_back'),
                  style: const TextStyle(fontSize: 26, fontWeight: FontWeight.bold),
                ),
                const Gap(6),
                Text(
                  tr.get('sign_in_subtitle'),
                  style: const TextStyle(color: Colors.grey),
                ),
                const Gap(24),

                // Auth Mode Switcher (Phone / Email)
                Container(
                  padding: const EdgeInsets.all(4),
                  decoration: BoxDecoration(
                    color: Colors.grey.shade100,
                    borderRadius: BorderRadius.circular(16),
                    border: Border.all(color: Colors.grey.shade300),
                  ),
                  child: Row(
                    children: [
                      Expanded(
                        child: InkWell(
                          borderRadius: BorderRadius.circular(12),
                          onTap: () {
                            setState(() {
                              _authTab = 'phone';
                            });
                          },
                          child: Container(
                            padding: const EdgeInsets.symmetric(vertical: 12),
                            decoration: BoxDecoration(
                              color: _authTab == 'phone' ? AppColors.primary : Colors.transparent,
                              borderRadius: BorderRadius.circular(12),
                            ),
                            alignment: Alignment.center,
                            child: Text(
                              tr.get('auth_phone_tab'),
                              style: TextStyle(
                                color: _authTab == 'phone' ? Colors.white : Colors.black87,
                                fontWeight: FontWeight.bold,
                                fontSize: 14,
                              ),
                            ),
                          ),
                        ),
                      ),
                      Expanded(
                        child: InkWell(
                          borderRadius: BorderRadius.circular(12),
                          onTap: () {
                            setState(() {
                              _authTab = 'email';
                            });
                          },
                          child: Container(
                            padding: const EdgeInsets.symmetric(vertical: 12),
                            decoration: BoxDecoration(
                              color: _authTab == 'email' ? AppColors.primary : Colors.transparent,
                              borderRadius: BorderRadius.circular(12),
                            ),
                            alignment: Alignment.center,
                            child: Text(
                              tr.get('auth_email_tab'),
                              style: TextStyle(
                                color: _authTab == 'email' ? Colors.white : Colors.black87,
                                fontWeight: FontWeight.bold,
                                fontSize: 14,
                              ),
                            ),
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
                const Gap(24),

                // Render Active Auth Tab
                if (_authTab == 'phone') _buildPhoneAuthSection(tr) else _buildEmailAuthSection(tr),

                const Gap(24),

                Row(
                  children: [
                    Expanded(child: Divider(color: Colors.grey.shade300)),
                    Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 12),
                      child: Text(tr.get('or_continue_with'), style: const TextStyle(color: Colors.grey)),
                    ),
                    Expanded(child: Divider(color: Colors.grey.shade300)),
                  ],
                ),
                const Gap(20),

                OutlinedButton.icon(
                  style: OutlinedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
                  ),
                  onPressed: _isLoadingEmail ? null : _handleGoogleSignIn,
                  icon: Image.asset(
                    'assets/images/google_logo.png',
                    height: 22,
                    errorBuilder: (context, error, stackTrace) =>
                        const Icon(Icons.account_circle, color: AppColors.secondary),
                  ),
                  label: Text(
                    tr.get('continue_with_google'),
                    style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                  ),
                ),
                const Gap(24),

                Row(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Text(tr.get('dont_have_account'), style: const TextStyle(color: Colors.grey)),
                    GestureDetector(
                      onTap: () => context.go('/signup'),
                      child: Text(
                        tr.get('sign_up_free'),
                        style: const TextStyle(fontWeight: FontWeight.bold, color: AppColors.primary),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _buildPhoneAuthSection(AppTranslations tr) {
    if (_codeSent) {
      return Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Container(
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(
              color: AppColors.primary.withValues(alpha: 0.1),
              borderRadius: BorderRadius.circular(16),
              border: Border.all(color: AppColors.primary.withValues(alpha: 0.25)),
            ),
            child: Row(
              children: [
                const Icon(Icons.mark_chat_read_rounded, color: AppColors.primary, size: 24),
                const Gap(12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        tr.get('sms_code_sent_to'),
                        style: const TextStyle(fontSize: 12, color: Colors.grey),
                      ),
                      const Gap(2),
                      Text(
                        _fullPhoneNumber,
                        style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.black87),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
          const Gap(20),

          TextField(
            controller: _smsCodeController,
            keyboardType: TextInputType.number,
            maxLength: 6,
            textAlign: TextAlign.center,
            style: const TextStyle(fontSize: 24, letterSpacing: 8, fontWeight: FontWeight.bold),
            decoration: InputDecoration(
              counterText: '',
              labelText: tr.get('enter_sms_code'),
              prefixIcon: const Icon(Icons.pin_outlined),
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
            ),
          ),
          const Gap(20),

          ElevatedButton(
            onPressed: _isVerifyingCode ? null : _verifySmsCode,
            style: ElevatedButton.styleFrom(
              backgroundColor: AppColors.primary,
              padding: const EdgeInsets.symmetric(vertical: 16),
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
            ),
            child: _isVerifyingCode
                ? const SizedBox(
                    height: 20,
                    width: 20,
                    child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2),
                  )
                : Text(
                    tr.get('verify_code'),
                    style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.white),
                  ),
          ),
          const Gap(12),

          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              TextButton.icon(
                icon: const Icon(Icons.arrow_back_rounded, size: 16),
                onPressed: () {
                  setState(() {
                    _codeSent = false;
                    _smsCodeController.clear();
                  });
                },
                label: Text(tr.get('change_number'), style: const TextStyle(fontSize: 13)),
              ),
              TextButton.icon(
                icon: const Icon(Icons.refresh_rounded, size: 16),
                onPressed: _isSendingCode ? null : _sendSmsCode,
                label: Text(tr.get('resend_code'), style: const TextStyle(fontSize: 13)),
              ),
            ],
          ),
        ],
      );
    }

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Country Calling Code Picker
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
              decoration: BoxDecoration(
                border: Border.all(color: Colors.grey.shade400),
                borderRadius: BorderRadius.circular(16),
              ),
              child: DropdownButtonHideUnderline(
                child: DropdownButton<String>(
                  value: _selectedCountryCode,
                  isDense: false,
                  items: GlobalConstants.phoneCountryCodes.map((item) {
                    return DropdownMenuItem<String>(
                      value: item['code'],
                      child: Text(
                        '${item['code']} (${item['country']?.split(' ').last ?? ''})',
                        style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w600),
                      ),
                    );
                  }).toList(),
                  onChanged: (val) {
                    if (val != null) setState(() => _selectedCountryCode = val);
                  },
                ),
              ),
            ),
            const Gap(10),

            // Phone Number Input
            Expanded(
              child: TextField(
                controller: _phoneController,
                keyboardType: TextInputType.phone,
                decoration: InputDecoration(
                  labelText: tr.get('phone_number'),
                  hintText: '84 123 4567',
                  prefixIcon: const Icon(Icons.phone_android_rounded),
                  border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
                ),
              ),
            ),
          ],
        ),
        const Gap(24),

        ElevatedButton(
          onPressed: _isSendingCode ? null : _sendSmsCode,
          style: ElevatedButton.styleFrom(
            backgroundColor: AppColors.primary,
            padding: const EdgeInsets.symmetric(vertical: 16),
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
          ),
          child: _isSendingCode
              ? const SizedBox(
                  height: 20,
                  width: 20,
                  child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2),
                )
              : Text(
                  tr.get('send_code'),
                  style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.white),
                ),
        ),
      ],
    );
  }

  Widget _buildEmailAuthSection(AppTranslations tr) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        TextField(
          controller: _emailController,
          keyboardType: TextInputType.emailAddress,
          decoration: InputDecoration(
            labelText: tr.get('email_address'),
            hintText: 'exemplo@gmail.com',
            prefixIcon: const Icon(Icons.email_outlined),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
          ),
        ),
        const Gap(16),

        TextField(
          controller: _passwordController,
          obscureText: !_isPasswordVisible,
          decoration: InputDecoration(
            labelText: tr.get('password'),
            prefixIcon: const Icon(Icons.lock_outline_rounded),
            suffixIcon: IconButton(
              icon: Icon(_isPasswordVisible ? Icons.visibility_off : Icons.visibility),
              onPressed: () => setState(() => _isPasswordVisible = !_isPasswordVisible),
            ),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
          ),
        ),
        const Gap(24),

        ElevatedButton(
          onPressed: _isLoadingEmail ? null : _handleEmailSignIn,
          style: ElevatedButton.styleFrom(
            backgroundColor: AppColors.primary,
            padding: const EdgeInsets.symmetric(vertical: 16),
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
          ),
          child: _isLoadingEmail
              ? const SizedBox(
                  height: 20,
                  width: 20,
                  child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2),
                )
              : Text(
                  tr.get('login'),
                  style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.white),
                ),
        ),
      ],
    );
  }
}
