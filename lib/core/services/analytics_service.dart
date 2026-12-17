import 'package:firebase_analytics/firebase_analytics.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

/// Central funnel analytics. Safe no-op when Firebase is not initialized
/// (unit tests, widget previews).
class AnalyticsService {
  FirebaseAnalytics? _analytics;

  FirebaseAnalytics? get _instance {
    if (Firebase.apps.isEmpty) return null;
    _analytics ??= FirebaseAnalytics.instance;
    return _analytics;
  }

  Future<void> logEvent(String name, [Map<String, Object?> params = const {}]) async {
    final a = _instance;
    if (a == null) return;
    try {
      // Firebase Analytics param values: String / num only.
      final clean = <String, Object>{};
      params.forEach((k, v) {
        if (v == null) return;
        clean[k] = v is String ? v.substring(0, v.length > 90 ? 90 : v.length) : v;
      });
      await a.logEvent(name: name, parameters: clean.isEmpty ? null : clean);
    } catch (e) {
      debugPrint('Analytics logEvent($name) failed: $e');
    }
  }

  Future<void> setUserProperty(String name, String? value) async {
    final a = _instance;
    if (a == null) return;
    try {
      await a.setUserProperty(name: name, value: value);
    } catch (_) {}
  }

  Future<void> setUserId(String? uid) async {
    final a = _instance;
    if (a == null) return;
    try {
      await a.setUserId(id: uid);
    } catch (_) {}
  }

  // ---- Funnel conveniences -------------------------------------------------
  Future<void> logSignUpComplete(String authMethod) =>
      logEvent('sign_up_complete', {'auth_method': authMethod});

  Future<void> logProfileComplete() => logEvent('profile_complete');

  Future<void> logFirstSwipe(String direction) =>
      logEvent('first_swipe', {'direction': direction});

  Future<void> logFirstMatch({bool isSuperLike = false}) =>
      logEvent('first_match', {'is_superlike': isSuperLike ? 1 : 0});

  Future<void> logFirstMessage() => logEvent('first_message');

  Future<void> logPaywallView(String source) =>
      logEvent('paywall_view', {'source': source});

  Future<void> logPurchaseStarted(String planId, String currency, double amount) =>
      logEvent('purchase_started', {
        'plan_id': planId,
        'currency': currency,
        'amount': amount,
      });

  Future<void> logPurchaseComplete(
          String planId, String currency, double amount, bool isSandbox) =>
      logEvent('purchase_complete', {
        'plan_id': planId,
        'currency': currency,
        'amount': amount,
        'is_sandbox': isSandbox ? 1 : 0,
      });

  Future<void> logAdShown(String format, String placement) =>
      logEvent('ad_shown', {'format': format, 'placement': placement});

  Future<void> logAdNoFill(String format, String placement) =>
      logEvent('ad_no_fill', {'format': format, 'placement': placement});

  Future<void> logFirstMatchTrialGranted() =>
      logEvent('first_match_trial_granted');
}

final analyticsServiceProvider = Provider<AnalyticsService>((ref) {
  return AnalyticsService();
});
