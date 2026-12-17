import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_remote_config/firebase_remote_config.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

/// Remote Config defaults for monetization tuning.
///
/// IMPORTANT (AdMob): the bundled defaults intentionally point at Google's
/// *test* ad unit IDs. Production IDs must only be flipped via Remote Config
/// at release time — never hardcode real IDs in the client while testing,
/// or Google can flag the account for invalid traffic.
class RemoteConfigService {
  FirebaseRemoteConfig? _rc;

  static const _defaults = <String, dynamic>{
    'free_swipes_daily': 15,
    'grace_swipes_daily': 25,
    'swipes_per_ad': 10,
    'interstitial_daily_cap': 12,
    'free_messages_per_day': 3,
    'triggered_trial_hours': 48,
    'grace_hours': 24,
    'ads_enabled': true,
    // Google official TEST units — replace via Remote Config at release.
    'admob_interstitial_id': 'ca-app-pub-3940256099942544/1033173712',
    'admob_rewarded_id': 'ca-app-pub-3940256099942544/5224354917',
    'admob_banner_id': 'ca-app-pub-3940256099942544/6300978111',
  };

  FirebaseRemoteConfig? get _instance {
    if (Firebase.apps.isEmpty) return null;
    _rc ??= FirebaseRemoteConfig.instance;
    return _rc;
  }

  Future<void> init() async {
    final rc = _instance;
    if (rc == null) return;
    try {
      await rc.setDefaults(_defaults);
      await rc.setConfigSettings(RemoteConfigSettings(
        fetchTimeout: const Duration(seconds: 10),
        minimumFetchInterval: const Duration(hours: 1),
      ));
      await rc.fetchAndActivate();
    } catch (e) {
      debugPrint('RemoteConfig init failed, using defaults: $e');
    }
  }

  T _get<T>(String key, T fallback) {
    final rc = _instance;
    if (rc == null) return fallback;
    try {
      final v = rc.getValue(key);
      if (v.source == ValueSource.valueStatic) return fallback;
      if (T == int) return v.asInt() as T;
      if (T == bool) return v.asBool() as T;
      if (T == String) return v.asString() as T;
      if (T == double) return v.asDouble() as T;
      return fallback;
    } catch (_) {
      return fallback;
    }
  }

  int get freeSwipesDaily => _get('free_swipes_daily', 15);
  int get graceSwipesDaily => _get('grace_swipes_daily', 25);
  int get swipesPerAd => _get('swipes_per_ad', 10);
  int get interstitialDailyCap => _get('interstitial_daily_cap', 12);
  int get freeMessagesPerDay => _get('free_messages_per_day', 3);
  int get triggeredTrialHours => _get('triggered_trial_hours', 48);
  int get graceHours => _get('grace_hours', 24);
  bool get adsEnabled => _get('ads_enabled', true);
  String get interstitialAdUnitId =>
      _get('admob_interstitial_id', 'ca-app-pub-3940256099942544/1033173712');
  String get rewardedAdUnitId =>
      _get('admob_rewarded_id', 'ca-app-pub-3940256099942544/5224354917');
  String get bannerAdUnitId =>
      _get('admob_banner_id', 'ca-app-pub-3940256099942544/6300978111');
}

final remoteConfigServiceProvider = Provider<RemoteConfigService>((ref) {
  return RemoteConfigService();
});
