import 'dart:async';
import 'dart:typed_data';
// ignore: avoid_web_libraries_in_flutter, deprecated_member_use
import 'dart:html' as html;

Future<Map<String, dynamic>?> pickFileWeb() async {
  final completer = Completer<Map<String, dynamic>?>();
  
  // ignore: deprecated_member_use
  final uploadInput = html.FileUploadInputElement();
  uploadInput.accept = 'image/*';

  uploadInput.onChange.listen((e) {
    final files = uploadInput.files;
    if (files != null && files.isNotEmpty) {
      final file = files[0];
      // ignore: deprecated_member_use
      final reader = html.FileReader();
      reader.readAsArrayBuffer(file);
      reader.onLoadEnd.listen((e) {
        if (!completer.isCompleted) {
          if (reader.result != null) {
            final bytes = reader.result as Uint8List;
            completer.complete({'bytes': bytes, 'filename': file.name});
          } else {
            completer.complete(null);
          }
        }
      });
    } else {
      if (!completer.isCompleted) completer.complete(null);
    }
  });

  // Synchronously click immediately in the user gesture frame
  uploadInput.click();

  return completer.future;
}

void pickWebFileSynchronously(void Function(Uint8List bytes, String filename) onFilePicked) {
  // ignore: deprecated_member_use
  final uploadInput = html.FileUploadInputElement();
  uploadInput.accept = 'image/*';

  uploadInput.onChange.listen((e) {
    final files = uploadInput.files;
    if (files != null && files.isNotEmpty) {
      final file = files[0];
      // ignore: deprecated_member_use
      final reader = html.FileReader();
      reader.readAsArrayBuffer(file);
      reader.onLoadEnd.listen((e) {
        if (reader.result != null) {
          final bytes = reader.result as Uint8List;
          onFilePicked(bytes, file.name);
        }
      });
    }
  });

  // 100% synchronous click on line 1 of event handler!
  uploadInput.click();
}
