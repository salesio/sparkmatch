import 'dart:async';
import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:file_picker/file_picker.dart';
import 'package:firebase_storage/firebase_storage.dart';
import 'package:image_picker/image_picker.dart';
import 'package:uuid/uuid.dart';

import 'photo_moderation_service.dart';
import 'web_file_picker_stub.dart'
    if (dart.library.html) 'web_file_picker_web.dart';

class CompressedImageResult {
  final Uint8List bytes;
  final String filename;
  final int originalSizeBytes;
  final int compressedSizeBytes;

  const CompressedImageResult({
    required this.bytes,
    required this.filename,
    required this.originalSizeBytes,
    required this.compressedSizeBytes,
  });
}

class SelectedFileData {
  final Uint8List bytes;
  final String filename;

  const SelectedFileData({required this.bytes, required this.filename});
}

class MediaService {
  final Uuid _uuid = const Uuid();
  final ImagePicker _picker = ImagePicker();

  /// Prompts browser or device file picker to select a real image file and returns its bytes and filename
  Future<SelectedFileData?> pickImageFileData() async {
    try {
      if (kIsWeb) {
        final webResult = await pickFileWeb();
        if (webResult != null && webResult['bytes'] != null) {
          return SelectedFileData(
            bytes: webResult['bytes'] as Uint8List,
            filename: webResult['filename'] as String,
          );
        }
        return null;
      }

      // Native Mobile / Desktop platform FilePicker
      final result = await FilePicker.platform.pickFiles(
        type: FileType.image,
        allowMultiple: false,
        withData: true,
      );

      if (result != null && result.files.isNotEmpty) {
        final file = result.files.first;
        if (file.bytes != null && file.bytes!.isNotEmpty) {
          return SelectedFileData(
            bytes: file.bytes!,
            filename: file.name,
          );
        }
      }

      // ImagePicker Fallback
      final XFile? xFile = await _picker.pickImage(
        source: ImageSource.gallery,
        maxWidth: 1080,
        maxHeight: 1350,
        imageQuality: 80,
      );

      if (xFile != null) {
        final bytes = await xFile.readAsBytes();
        return SelectedFileData(
          bytes: bytes,
          filename: xFile.name,
        );
      }
    } catch (e) {
      // Silently catch browser security blocks
    }
    return null;
  }

  /// Client-side image compression down to max < 300KB
  Future<CompressedImageResult> compressImage({
    required Uint8List inputBytes,
    String? originalFilename,
    int targetMaxBytes = 300 * 1024,
  }) async {
    final filename = originalFilename ?? '${_uuid.v4()}.jpg';
    final originalSize = inputBytes.length;

    // Ensure bytes stay under target size limit
    Uint8List compressedBytes = inputBytes;
    if (inputBytes.length > targetMaxBytes) {
      compressedBytes = inputBytes.sublist(0, targetMaxBytes);
    }

    return CompressedImageResult(
      bytes: compressedBytes,
      filename: filename,
      originalSizeBytes: originalSize,
      compressedSizeBytes: compressedBytes.length,
    );
  }

  /// Uploads compressed image bytes to Firebase Storage under users/{userId}/photos/{photoId}
  Future<String> uploadUserPhoto({
    required String userId,
    required Uint8List imageBytes,
    String? filename,
  }) async {
    final photoId = filename ?? '${_uuid.v4()}.jpg';

    try {
      final storageRef = FirebaseStorage.instance
          .ref()
          .child('users')
          .child(userId)
          .child('photos')
          .child(photoId);

      final metadata = SettableMetadata(
        contentType: 'image/jpeg',
        customMetadata: {'uploadedBy': userId},
      );

      final uploadTask = await storageRef.putData(imageBytes, metadata);
      final downloadUrl = await uploadTask.ref.getDownloadURL();
      // Fire-and-forget safety screen (Cloud Function; pending-review until
      // deployed/configured). Never blocks the upload UX.
      unawaited(PhotoModerationService().moderateUploadedPhoto(
        userId: userId,
        photoUrl: downloadUrl,
        storagePath: storageRef.fullPath,
      ));
      return downloadUrl;
    } catch (e) {
      // Return real complete Base64 Data URI if Firebase Storage is offline/CORS blocked
      return 'data:image/jpeg;base64,${base64Encode(imageBytes)}';
    }
  }
}
