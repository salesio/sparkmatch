import 'package:cloud_functions/cloud_functions.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

enum PhotoModerationStatus { approved, pendingReview, rejected, unknown }

class PhotoModerationResult {
  final PhotoModerationStatus status;
  final String reason;
  const PhotoModerationResult(this.status, {this.reason = ''});
}

/// Photo safety hook (Phase 1).
///
/// Calls the `moderatePhoto` Cloud Function (see functions/index.js), which
/// validates the stored object and — when GOOGLE_VISION_API_KEY is set —
/// runs SafeSearch detection. Until the function is deployed / configured,
/// every uploaded photo lands in `pendingReview` (fail-safe: never
/// auto-approved client-side). External/seeded URLs are not moderated here.
class PhotoModerationService {
  Future<PhotoModerationResult> moderateUploadedPhoto({
    required String userId,
    required String photoUrl,
    required String storagePath,
  }) async {
    if (Firebase.apps.isEmpty) {
      return const PhotoModerationResult(PhotoModerationStatus.unknown,
          reason: 'firebase-not-initialized');
    }
    try {
      final callable = FirebaseFunctions.instance.httpsCallable('moderatePhoto');
      final res = await callable.call<Map<String, dynamic>>({
        'userId': userId,
        'photoUrl': photoUrl,
        'storagePath': storagePath,
      });
      final status = res.data['status']?.toString() ?? 'pending_review';
      return switch (status) {
        'approved' => const PhotoModerationResult(PhotoModerationStatus.approved),
        'rejected' => PhotoModerationResult(PhotoModerationStatus.rejected,
            reason: res.data['reason']?.toString() ?? ''),
        _ => const PhotoModerationResult(PhotoModerationStatus.pendingReview),
      };
    } catch (e) {
      debugPrint('Photo moderation unavailable (pending review): $e');
      return const PhotoModerationResult(PhotoModerationStatus.pendingReview,
          reason: 'function-unavailable');
    }
  }
}

final photoModerationServiceProvider = Provider<PhotoModerationService>((ref) {
  return PhotoModerationService();
});
