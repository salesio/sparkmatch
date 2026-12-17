// ignore_for_file: deprecated_member_use, avoid_web_libraries_in_flutter
import 'dart:html' as html;

void saveProfileToLocalStorage(String jsonStr) {
  try {
    html.window.localStorage['sparkmatch_active_profile'] = jsonStr;
  } catch (_) {}
}

String? loadProfileFromLocalStorage() {
  try {
    return html.window.localStorage['sparkmatch_active_profile'];
  } catch (_) {
    return null;
  }
}

void saveDismissedNotificationsToLocalStorage(List<String> ids) {
  try {
    html.window.localStorage['sparkmatch_dismissed_notifs'] = ids.join(',');
  } catch (_) {}
}

List<String> loadDismissedNotificationsFromLocalStorage() {
  try {
    final str = html.window.localStorage['sparkmatch_dismissed_notifs'];
    if (str != null && str.isNotEmpty) {
      return str.split(',').where((id) => id.isNotEmpty).toList();
    }
  } catch (_) {}
  return [];
}
