import 'dart:async';
import 'package:app_links/app_links.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'analytics_service.dart';

/// First-touch campaign attribution for paid/organic acquisition
/// (Google Ads, Meta, TikTok, WhatsApp/Facebook community links).
///
/// Captures UTM/referrer params from the initial deep link, persists them
/// as first-touch, mirrors them to Analytics user properties, and logs a
/// single `install_attribution` event. Later links never overwrite the
/// first touch — that is the point of first-touch attribution.
class AttributionService {
  final AnalyticsService _analytics;
  final AppLinks _appLinks;

  StreamSubscription<Uri>? _linkSub;
  bool _initialized = false;

  AttributionService(this._analytics, [AppLinks? appLinks])
      : _appLinks = appLinks ?? AppLinks();

  Future<void> init() async {
    if (_initialized) return;
    _initialized = true;
    try {
      final prefs = await SharedPreferences.getInstance();
      if (prefs.getBool('attr_captured') ?? false) {
        await _applyStored(prefs);
        return;
      }
      final initial = await _appLinks.getInitialLink();
      final captured = initial != null && await _capture(prefs, initial);
      if (!captured) {
        // Warm-start / web: listen for the first link and keep it, then stop.
        _linkSub = _appLinks.uriLinkStream.listen((uri) async {
          final ok = await _capture(prefs, uri);
          if (ok) await _linkSub?.cancel();
        }, onError: (_) {});
      }
    } catch (e) {
      debugPrint('Attribution init failed: $e');
    }
  }

  Future<bool> _capture(SharedPreferences prefs, Uri uri) async {
    final q = uri.queryParameters;
    final source = q['utm_source'] ?? q['source'] ?? q['referrer'];
    if (source == null || source.isEmpty) return false;

    final medium = q['utm_medium'] ?? q['medium'] ?? '';
    final campaign = q['utm_campaign'] ?? q['campaign'] ?? '';
    final content = q['utm_content'] ?? q['content'] ?? '';

    await prefs.setBool('attr_captured', true);
    await prefs.setString('attr_source', source);
    await prefs.setString('attr_medium', medium);
    await prefs.setString('attr_campaign', campaign);
    await prefs.setString('attr_content', content);
    await prefs.setString('attr_link', uri.toString().substring(
        0, uri.toString().length > 200 ? 200 : uri.toString().length));

    await _analytics.setUserProperty('acquisition_source', source);
    if (medium.isNotEmpty) {
      await _analytics.setUserProperty('acquisition_medium', medium);
    }
    if (campaign.isNotEmpty) {
      await _analytics.setUserProperty('acquisition_campaign', campaign);
    }
    await _analytics.logEvent('install_attribution', {
      'source': source,
      'medium': medium,
      'campaign': campaign,
      'content': content,
    });
    return true;
  }

  Future<void> _applyStored(SharedPreferences prefs) async {
    await _analytics.setUserProperty(
        'acquisition_source', prefs.getString('attr_source'));
    await _analytics.setUserProperty(
        'acquisition_medium', prefs.getString('attr_medium'));
    await _analytics.setUserProperty(
        'acquisition_campaign', prefs.getString('attr_campaign'));
  }

  /// Current first-touch values (for admin/debug surfaces).
  Future<Map<String, String>> current() async {
    final prefs = await SharedPreferences.getInstance();
    return {
      'source': prefs.getString('attr_source') ?? '',
      'medium': prefs.getString('attr_medium') ?? '',
      'campaign': prefs.getString('attr_campaign') ?? '',
      'content': prefs.getString('attr_content') ?? '',
    };
  }

  void dispose() {
    _linkSub?.cancel();
  }
}

final attributionServiceProvider = Provider<AttributionService>((ref) {
  final service = AttributionService(ref.watch(analyticsServiceProvider));
  ref.onDispose(service.dispose);
  return service;
});
