import 'dart:convert';
import 'dart:typed_data';
import 'package:flutter/material.dart';
import '../theme/app_colors.dart';

class SafeImage extends StatelessWidget {
  final String? url;
  final double? width;
  final double? height;
  final BoxFit fit;
  final BorderRadius? borderRadius;
  final String? fallbackName;

  static final Map<String, Uint8List> _decodedBytesCache = {};

  const SafeImage({
    super.key,
    required this.url,
    this.width,
    this.height,
    this.fit = BoxFit.cover,
    this.borderRadius,
    this.fallbackName,
  });

  @override
  Widget build(BuildContext context) {
    final imageWidget = _buildRawImage(context);
    if (borderRadius != null) {
      return ClipRRect(
        borderRadius: borderRadius!,
        child: imageWidget,
      );
    }
    return imageWidget;
  }

  Uint8List? _getOrDecodeBase64(String trimmedUrl) {
    if (_decodedBytesCache.containsKey(trimmedUrl)) {
      return _decodedBytesCache[trimmedUrl];
    }
    try {
      final commaIndex = trimmedUrl.indexOf(',');
      final base64Str = commaIndex != -1 ? trimmedUrl.substring(commaIndex + 1) : trimmedUrl;
      final bytes = base64Decode(base64Str);
      // Keep cache size bounded to 50 items to conserve memory
      if (_decodedBytesCache.length > 50) {
        _decodedBytesCache.remove(_decodedBytesCache.keys.first);
      }
      _decodedBytesCache[trimmedUrl] = bytes;
      return bytes;
    } catch (_) {
      return null;
    }
  }

  Widget _buildRawImage(BuildContext context) {
    final isDark = Theme.of(context).brightness == Brightness.dark;
    final fallback = _buildFallback(context, isDark);

    if (url == null || url!.trim().isEmpty) {
      return fallback;
    }

    final trimmedUrl = url!.trim();

    // 1. Base64 Data URI (e.g. data:image/jpeg;base64,...) or raw Base64
    if (trimmedUrl.startsWith('data:image/') || trimmedUrl.startsWith('data:;base64,')) {
      final bytes = _getOrDecodeBase64(trimmedUrl);
      if (bytes != null) {
        return Image.memory(
          bytes,
          width: width,
          height: height,
          fit: fit,
          gaplessPlayback: true,
          cacheWidth: 600,
          errorBuilder: (context, error, stackTrace) => fallback,
        );
      }
      return fallback;
    }

    // 2. HTTP / HTTPS Network URL
    if (trimmedUrl.startsWith('http://') || trimmedUrl.startsWith('https://')) {
      return Image.network(
        trimmedUrl,
        width: width,
        height: height,
        fit: fit,
        gaplessPlayback: true,
        cacheWidth: 600,
        loadingBuilder: (context, child, loadingProgress) {
          if (loadingProgress == null) return child;
          return Container(
            width: width,
            height: height,
            color: isDark ? const Color(0xFF2A2A2A) : Colors.grey.shade200,
            child: const Center(
              child: SizedBox(
                width: 20,
                height: 20,
                child: CircularProgressIndicator(strokeWidth: 2, color: AppColors.primary),
              ),
            ),
          );
        },
        errorBuilder: (context, error, stackTrace) => fallback,
      );
    }

    return fallback;
  }

  Widget _buildFallback(BuildContext context, bool isDark) {
    final initial = (fallbackName != null && fallbackName!.trim().isNotEmpty)
        ? fallbackName!.trim()[0].toUpperCase()
        : null;

    return Container(
      width: width,
      height: height,
      decoration: BoxDecoration(
        gradient: LinearGradient(
          colors: isDark
              ? [const Color(0xFF3A1C28), const Color(0xFF24141E)]
              : [const Color(0xFFFDE8EC), const Color(0xFFF3D2D9)],
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
        ),
      ),
      child: Center(
        child: initial != null
            ? Text(
                initial,
                style: TextStyle(
                  fontSize: (height != null ? (height! * 0.4) : 28).clamp(16.0, 48.0).toDouble(),
                  fontWeight: FontWeight.bold,
                  color: AppColors.primary,
                ),
              )
            : Icon(
                Icons.person_rounded,
                size: (height != null ? (height! * 0.4) : 32).clamp(20.0, 56.0).toDouble(),
                color: AppColors.primary.withValues(alpha: 0.6),
              ),
      ),
    );
  }
}
