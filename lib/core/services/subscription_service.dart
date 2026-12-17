import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

/// Store-billing readiness layer (Phase 2).
///
/// Play Billing (Android) and Apple IAP (iOS) are mandatory for in-app
/// digital subscriptions in store builds; local rails (M-Pesa/e-Mola via
/// NetShop) remain for web/emerging markets. The intended production
/// wiring is RevenueCat (`purchases_flutter`) so entitlements, trials,
/// renewals and grace periods unify across stores and gateways:
///
///   flutter pub add purchases_flutter
///   --dart-define=REVENUECAT_API_KEY=... (store-specific public key)
///
/// Until a key is supplied this service is a safe no-op and entitlement
/// truth remains the server-written Firestore fields (webhook-activated),
/// so nothing breaks in the current NetShop/web flow. See DEPLOYMENT.md.
class SubscriptionService {
  static const String revenueCatApiKey =
      String.fromEnvironment('REVENUECAT_API_KEY');

  bool get isStoreBillingConfigured => revenueCatApiKey.isNotEmpty;

  Future<void> init() async {
    if (!isStoreBillingConfigured) {
      debugPrint('SubscriptionService: RevenueCat not configured '
          '(store billing stub). Server/webhook entitlements remain authoritative.');
      return;
    }
    // TODO(Phase 2 release): Purchases.configure(PurchasesConfiguration(key))
    // and expose entitlement streams here.
  }

  Future<bool> restorePurchases() async {
    if (!isStoreBillingConfigured) return false;
    // TODO(Phase 2 release): Purchases.restorePurchases() + sync entitlement
    // to Firestore via callable function.
    return false;
  }
}

final subscriptionServiceProvider = Provider<SubscriptionService>((ref) {
  return SubscriptionService();
});
