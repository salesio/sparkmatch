// ignore_for_file: prefer_initializing_formals
import 'dart:async';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../../../core/services/analytics_service.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../domain/models/premium_plan.dart';
import '../services/netshop_service.dart';

enum PaymentMethod { mpesa, emola, mkesh, stripeCard, card }

final netshopServiceProvider = Provider<NetshopService>((ref) {
  return NetshopService();
});

final paymentRepositoryProvider = Provider<PaymentRepository>((ref) {
  final netshopService = ref.watch(netshopServiceProvider);
  final profileNotifier = ref.watch(currentUserNotifierProvider.notifier);
  final analytics = ref.watch(analyticsServiceProvider);
  return PaymentRepository(
    netshopService: netshopService,
    profileNotifier: profileNotifier,
    analytics: analytics,
  );
});

class PaymentResult {
  final bool isSuccess;
  final String transactionId;
  final String message;
  final String? hostedUrl;
  final DateTime? expiresAt;
  final bool isSandbox;

  const PaymentResult({
    required this.isSuccess,
    required this.transactionId,
    required this.message,
    this.hostedUrl,
    this.expiresAt,
    this.isSandbox = false,
  });
}

class PaymentRepository {
  final NetshopService _netshopService;
  final CurrentUserNotifier? profileNotifier;
  final AnalyticsService? _analytics;
  final FirebaseFirestore _firestore;

  PaymentRepository({
    required NetshopService netshopService,
    this.profileNotifier,
    AnalyticsService? analytics,
    FirebaseFirestore? firestore,
  })  : _netshopService = netshopService,
        _analytics = analytics,
        _firestore = firestore ?? FirebaseFirestore.instance;

  /// Inicia uma cobrança através da Cloud Function (segredos no servidor).
  Future<NetshopChargeResponse> initiateNetshopPayment({
    required UserProfile user,
    required PremiumPlan plan,
    required CurrencyCode currency,
    required String method, // 'mpesa', 'emola', 'mkesh', 'card'
    String? phoneNumber,
  }) async {
    await _analytics?.logPurchaseStarted(
        plan.id, currency.name.toUpperCase(), plan.pricing[currency]!.monthlyPrice);
    return await _netshopService.createCharge(
      user: user,
      plan: plan,
      currency: currency,
      method: method,
      phoneNumber: phoneNumber,
    );
  }

  /// Acompanha o pagamento até à confirmação AUTORITATIVA no servidor.
  ///
  /// Production: gateway says paid -> client waits for the webhook-written
  /// `payments/{chargeId}` doc (status == 'paid'), then reads the updated
  /// user doc. The client NEVER writes subscriptionTier/premiumExpiresAt
  /// itself (Firestore rules forbid it for non-admins).
  ///
  /// Sandbox (debug builds only): simulated paid activates locally so the
  /// flow can be demoed — guarded by `!kReleaseMode`.
  Stream<PaymentResult> listenAndActivatePayment({
    required String chargeId,
    required UserProfile user,
    required PremiumPlan plan,
    required CurrencyCode currency,
    required String method,
  }) async* {
    yield const PaymentResult(
      isSuccess: false,
      transactionId: '',
      message: 'Aguardando autorização no telemóvel / confirmação...',
    );

    await for (final charge in _netshopService.pollChargeStatus(chargeId, method: method)) {
      if (charge.status == NetshopPaymentStatus.failed ||
          charge.status == NetshopPaymentStatus.cancelled) {
        yield PaymentResult(
          isSuccess: false,
          transactionId: charge.transactionId ?? charge.id,
          message: charge.failedReason ??
              'O pagamento foi recusado ou cancelado pela operadora.',
        );
        return;
      }
      if (charge.status != NetshopPaymentStatus.paid) continue;

      if (charge.isSandbox) {
        if (kReleaseMode) {
          yield const PaymentResult(
            isSuccess: false,
            transactionId: '',
            message: 'Pagamentos não configurados nesta build.',
          );
          return;
        }
        // Debug/demo sandbox only.
        final now = DateTime.now();
        final currentExpiry = (user.isPaidPro &&
                user.premiumExpiresAt != null &&
                user.premiumExpiresAt!.isAfter(now))
            ? user.premiumExpiresAt!
            : now;
        final newExpiresAt =
            currentExpiry.add(Duration(days: plan.durationMonths * 30));
        final updatedProfile = user.copyWith(
          subscriptionTier: plan.id,
          premiumExpiresAt: newExpiresAt,
        );
        if (profileNotifier != null) {
          await profileNotifier!.updateProfile(updatedProfile);
        }
        await _analytics?.logPurchaseComplete(plan.id,
            currency.name.toUpperCase(), plan.pricing[currency]!.monthlyPrice, true);
        yield PaymentResult(
          isSuccess: true,
          transactionId: charge.transactionId ?? charge.id,
          message:
              'Subscrição ativada com sucesso! Válida até ${newExpiresAt.day}/${newExpiresAt.month}/${newExpiresAt.year}. 🎉',
          expiresAt: newExpiresAt,
          isSandbox: true,
        );
        return;
      }

      // Authoritative confirmation: wait for webhook to mark payment paid.
      final confirmed = await _waitForServerConfirmation(chargeId, user.id);
      if (!confirmed) {
        yield PaymentResult(
          isSuccess: false,
          transactionId: charge.transactionId ?? charge.id,
          message:
              'Pagamento recebido pelo gateway. A confirmar no servidor — fecha e volta a abrir o app em instantes.',
          isSandbox: false,
        );
        return;
      }
      await _analytics?.logPurchaseComplete(plan.id,
          currency.name.toUpperCase(), plan.pricing[currency]!.monthlyPrice, false);
      yield PaymentResult(
        isSuccess: true,
        transactionId: charge.transactionId ?? charge.id,
        message: 'Subscrição SparkMatch Pro ativada com sucesso! 🎉',
        isSandbox: false,
      );
      return;
    }
  }

  Future<bool> _waitForServerConfirmation(String chargeId, String userId) async {
    final deadline = DateTime.now().add(const Duration(seconds: 90));
    while (DateTime.now().isBefore(deadline)) {
      try {
        final snap = await _firestore.collection('payments').doc(chargeId).get();
        final data = snap.data();
        if (snap.exists && data?['status'] == 'paid') {
          // Refresh local profile state from the server-written user doc.
          final userSnap = await _firestore.collection('users').doc(userId).get();
          final userData = userSnap.data();
          if (userData != null && profileNotifier != null) {
            await profileNotifier!
                .updateProfile(UserProfile.fromMap(userData, userSnap.id));
          }
          return true;
        }
      } catch (_) {}
      await Future.delayed(const Duration(seconds: 3));
    }
    return false;
  }
}
