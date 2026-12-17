// ignore_for_file: prefer_initializing_formals
import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:google_mobile_ads/google_mobile_ads.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../theme/app_colors.dart';
import 'analytics_service.dart';
import 'remote_config_service.dart';

final adGateServiceProvider = Provider<AdGateService>((ref) => AdGateService(
      remoteConfig: ref.watch(remoteConfigServiceProvider),
      analytics: ref.watch(analyticsServiceProvider),
    ));

/// AdGateService manages Google AdMob integration & Free vs Pro monetization.
/// In Pro mode (isProActive == true), all checkpoints return true immediately without showing ads.
/// In Free mode, checkpoints enforce real Google AdMob interstitial/rewarded ads every 5 swipes, upon sending messages, or viewing full profiles.
class AdGateService {
  // Official Google AdMob Test Ad Unit IDs for Android.
  // Production IDs are supplied via Remote Config at release time ONLY
  // (see RemoteConfigService) — never activate real IDs during testing.
  static const String testInterstitialAdUnitId = 'ca-app-pub-3940256099942544/1033173712';
  static const String testRewardedAdUnitId = 'ca-app-pub-3940256099942544/5224354917';
  static const String testBannerAdUnitId = 'ca-app-pub-3940256099942544/6300978111';

  final RemoteConfigService? _remoteConfig;
  final AnalyticsService? _analytics;

  String get _interstitialUnitId => _remoteConfig?.interstitialAdUnitId ?? testInterstitialAdUnitId;
  String get _rewardedUnitId => _remoteConfig?.rewardedAdUnitId ?? testRewardedAdUnitId;
  String get bannerAdUnitId => _remoteConfig?.bannerAdUnitId ?? testBannerAdUnitId;

  int _freeSwipeCounter = 0;
  int get swipesPerAd => _remoteConfig?.swipesPerAd ?? 10;

  InterstitialAd? _interstitialAd;
  RewardedAd? _rewardedAd;
  bool _isInterstitialLoading = false;
  bool _isRewardedLoading = false;

  AdGateService({RemoteConfigService? remoteConfig, AnalyticsService? analytics})
      : _remoteConfig = remoteConfig,
        _analytics = analytics {
    if (!kIsWeb && (_remoteConfig?.adsEnabled ?? true)) {
      _loadInterstitialAd();
      _loadRewardedAd();
    }
  }

  String _todayKey(String prefix) {
    final now = DateTime.now();
    return '${prefix}_${now.year.toString().padLeft(4, '0')}-${now.month.toString().padLeft(2, '0')}-${now.day.toString().padLeft(2, '0')}';
  }

  Future<int> _counter(String key) async {
    try {
      final prefs = await SharedPreferences.getInstance();
      return prefs.getInt(key) ?? 0;
    } catch (_) {
      return 0;
    }
  }

  Future<void> _increment(String key) async {
    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setInt(key, (prefs.getInt(key) ?? 0) + 1);
    } catch (_) {}
  }

  int get currentSwipeCount => _freeSwipeCounter;

  void _loadInterstitialAd() {
    if (kIsWeb || _isInterstitialLoading || _interstitialAd != null) return;
    _isInterstitialLoading = true;

    InterstitialAd.load(
      adUnitId: _interstitialUnitId,
      request: const AdRequest(),
      adLoadCallback: InterstitialAdLoadCallback(
        onAdLoaded: (ad) {
          _interstitialAd = ad;
          _isInterstitialLoading = false;
          ad.fullScreenContentCallback = FullScreenContentCallback(
            onAdDismissedFullScreenContent: (ad) {
              ad.dispose();
              _interstitialAd = null;
              _loadInterstitialAd(); // Preload next ad
            },
            onAdFailedToShowFullScreenContent: (ad, error) {
              ad.dispose();
              _interstitialAd = null;
              _loadInterstitialAd();
            },
          );
        },
        onAdFailedToLoad: (error) {
          _isInterstitialLoading = false;
          _interstitialAd = null;
        },
      ),
    );
  }

  void _loadRewardedAd() {
    if (kIsWeb || _isRewardedLoading || _rewardedAd != null) return;
    _isRewardedLoading = true;

    RewardedAd.load(
      adUnitId: _rewardedUnitId,
      request: const AdRequest(),
      rewardedAdLoadCallback: RewardedAdLoadCallback(
        onAdLoaded: (ad) {
          _rewardedAd = ad;
          _isRewardedLoading = false;
          ad.fullScreenContentCallback = FullScreenContentCallback(
            onAdDismissedFullScreenContent: (ad) {
              ad.dispose();
              _rewardedAd = null;
              _loadRewardedAd(); // Preload next ad
            },
            onAdFailedToShowFullScreenContent: (ad, error) {
              ad.dispose();
              _rewardedAd = null;
              _loadRewardedAd();
            },
          );
        },
        onAdFailedToLoad: (error) {
          _isRewardedLoading = false;
          _rewardedAd = null;
        },
      ),
    );
  }

  /// Checkpoint: Triggered every time a user swipes a profile in Discovery.
  /// Every [swipesPerAd] swipes in free mode (Remote Config, default 10),
  /// triggers an interstitial — subject to the daily interstitial cap.
  /// Grace-period users (first 24h, see UserProfile.isInGracePeriod) are
  /// never interstitial-gated.
  Future<bool> checkSwipeAdGate(BuildContext context,
      {required bool isProActive, bool isGracePeriod = false}) async {
    if (isProActive || isGracePeriod) {
      return true;
    }
    if (!(_remoteConfig?.adsEnabled ?? true)) return true;

    _freeSwipeCounter++;
    if (_freeSwipeCounter >= swipesPerAd) {
      _freeSwipeCounter = 0;
      return await _showInterstitialOrFallback(
        context,
        title: 'Anúncio Google AdMob 🎬',
        subtitle: 'Para continuar a navegar gratuitamente no SparkMatch:',
        featureName: 'Navegação Gratuita (A cada 5 perfis)',
      );
    }
    return true;
  }

  /// Checkpoint: Triggered when a free user attempts to send a message.
  /// The first [RemoteConfigService.freeMessagesPerDay] messages each day
  /// (default 3) are free; further messages require a rewarded ad.
  Future<bool> checkMessageAdGate(BuildContext context, {required bool isProActive}) async {
    if (isProActive) {
      return true; // Pro users enjoy unlimited ad-free messaging
    }
    if (!(_remoteConfig?.adsEnabled ?? true)) return true;

    final key = _todayKey('free_messages');
    final used = await _counter(key);
    if (used < (_remoteConfig?.freeMessagesPerDay ?? 3)) {
      await _increment(key);
      return true;
    }

    if (!context.mounted) return false;
    return await _showRewardedOrFallback(
      context,
      title: 'Desbloquear Mensagem 💬',
      subtitle: 'No modo gratuito, assiste a um pequeno anúncio para enviar mensagens ou assina o SparkMatch Pro!',
      featureName: 'Envio de Mensagens',
    );
  }

  /// Checkpoint: Triggered when a free user views detailed profiles / albums.
  Future<bool> checkProfileViewAdGate(BuildContext context,
      {required bool isProActive, bool isGracePeriod = false}) async {
    if (isProActive || isGracePeriod) {
      return true; // Pro users view unlimited profiles
    }
    if (!(_remoteConfig?.adsEnabled ?? true)) return true;

    return await _showInterstitialOrFallback(
      context,
      title: 'Visualizar Perfil Completo 👀',
      subtitle: 'Desbloqueia os detalhes e galeria completa do utilizador.',
      featureName: 'Acesso a Perfis',
    );
  }

  Future<bool> _showInterstitialOrFallback(
    BuildContext context, {
    required String title,
    required String subtitle,
    required String featureName,
  }) async {
    // Daily interstitial cap (Remote Config) — beyond it, degrade silently.
    final capKey = _todayKey('interstitials_shown');
    final shownToday = await _counter(capKey);
    if (shownToday >= (_remoteConfig?.interstitialDailyCap ?? 12)) {
      return true;
    }
    await _increment(capKey);

    if (!kIsWeb && _interstitialAd != null) {
      await _analytics?.logAdShown('interstitial', featureName);
      await _interstitialAd!.show();
      return true;
    }

    // No-fill / web / emulator: log it, then show the placeholder dialog.
    // TODO(Phase 2): web has no AdMob SDK — wire Google Ad Manager web tags
    // or treat web as an acquisition funnel instead of granting free passage.
    await _analytics?.logAdNoFill('interstitial', featureName);
    if (!context.mounted) return true;
    return await _showAdPlaceholderDialog(
      context,
      title: title,
      subtitle: subtitle,
      featureName: featureName,
    );
  }

  Future<bool> _showRewardedOrFallback(
    BuildContext context, {
    required String title,
    required String subtitle,
    required String featureName,
  }) async {
    if (!kIsWeb && _rewardedAd != null) {
      bool userRewarded = false;
      await _rewardedAd!.show(
        onUserEarnedReward: (ad, reward) {
          userRewarded = true;
        },
      );
      if (userRewarded) {
        await _analytics?.logAdShown('rewarded', featureName);
      } else {
        await _analytics?.logAdNoFill('rewarded', featureName);
      }
      return userRewarded;
    }

    // No-fill / web fallback (see interstitial TODO re: web monetization).
    await _analytics?.logAdNoFill('rewarded', featureName);
    if (!context.mounted) return false;
    return await _showAdPlaceholderDialog(
      context,
      title: title,
      subtitle: subtitle,
      featureName: featureName,
    );
  }

  /// Interactive dialog simulating Google AdMob interstitial/rewarded ad
  Future<bool> _showAdPlaceholderDialog(
    BuildContext context, {
    required String title,
    required String subtitle,
    required String featureName,
  }) async {
    bool proceed = false;

    await showDialog<void>(
      context: context,
      barrierDismissible: false,
      builder: (ctx) {
        return AlertDialog(
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
          title: Row(
            children: [
              const Icon(Icons.smart_display_rounded, color: AppColors.primary, size: 26),
              const Gap(10),
              Expanded(
                child: Text(
                  title,
                  style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 17),
                ),
              ),
            ],
          ),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                subtitle,
                style: const TextStyle(fontSize: 13, height: 1.4),
              ),
              const Gap(16),
              Container(
                padding: const EdgeInsets.all(14),
                decoration: BoxDecoration(
                  color: AppColors.primary.withValues(alpha: 0.1),
                  borderRadius: BorderRadius.circular(16),
                  border: Border.all(color: AppColors.primary.withValues(alpha: 0.3)),
                ),
                child: Row(
                  children: [
                    const Icon(Icons.monetization_on_rounded, color: Colors.amber, size: 22),
                    const Gap(10),
                    Expanded(
                      child: Text(
                        'Google AdMob SDK Ativo ⚡\n($featureName)',
                        style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 12),
                      ),
                    ),
                  ],
                ),
              ),
              const Gap(12),
              const Text(
                '💡 Dica: Os assinantes SparkMatch Pro nunca veem anúncios e têm visibilidade prioritária.',
                style: TextStyle(fontSize: 11, color: Colors.grey, fontStyle: FontStyle.italic),
              ),
            ],
          ),
          actions: [
            TextButton(
              onPressed: () {
                proceed = true;
                Navigator.pop(ctx);
              },
              child: const Text('Continuar Grátis ⚡', style: TextStyle(fontWeight: FontWeight.bold)),
            ),
          ],
        );
      },
    );

    return proceed;
  }
}
