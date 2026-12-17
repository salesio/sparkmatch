import 'package:url_launcher/url_launcher.dart';

Future<void> openExternalUrl(String urlString) async {
  final Uri uri = Uri.parse(urlString);
  try {
    final launched = await launchUrl(
      uri,
      mode: LaunchMode.externalApplication,
      webOnlyWindowName: '_blank',
    );
    if (!launched) {
      await launchUrl(uri, mode: LaunchMode.platformDefault, webOnlyWindowName: '_blank');
    }
  } catch (_) {
    try {
      await launchUrl(uri, mode: LaunchMode.platformDefault, webOnlyWindowName: '_blank');
    } catch (_) {}
  }
}
