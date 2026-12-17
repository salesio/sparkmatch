import 'dart:async';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

/// Lightweight presence heartbeat: marks the signed-in user online and
/// refreshes `lastSeenAt` every 2 minutes and on sign-in; marks offline
/// on sign-out. Failures are swallowed (offline-first).
class PresenceService {
  Timer? _timer;
  StreamSubscription<User?>? _authSub;
  String? _uid;

  PresenceService() {
    if (Firebase.apps.isEmpty) return;
    try {
      final auth = FirebaseAuth.instance;
      _authSub = auth.authStateChanges().listen((user) {
        if (user != null) {
          _start(user.uid);
        } else {
          _stop();
        }
      });
    } catch (_) {}
  }

  void _start(String uid) {
    if (_uid == uid) return;
    _uid = uid;
    _timer?.cancel();
    _beat(online: true);
    _timer = Timer.periodic(const Duration(minutes: 2), (_) => _beat(online: true));
  }

  Future<void> _beat({required bool online}) async {
    final uid = _uid;
    if (uid == null) return;
    try {
      await FirebaseFirestore.instance.collection('users').doc(uid).set({
        'isOnline': online,
        'lastSeenAt': FieldValue.serverTimestamp(),
      }, SetOptions(merge: true));
    } catch (_) {}
  }

  Future<void> _stop() async {
    _timer?.cancel();
    _timer = null;
    final uid = _uid;
    _uid = null;
    if (uid == null) return;
    try {
      await FirebaseFirestore.instance.collection('users').doc(uid).set({
        'isOnline': false,
        'lastSeenAt': FieldValue.serverTimestamp(),
      }, SetOptions(merge: true));
    } catch (_) {}
  }

  void dispose() {
    _timer?.cancel();
    _authSub?.cancel();
    _stop();
  }
}

final presenceServiceProvider = Provider<PresenceService>((ref) {
  final service = PresenceService();
  ref.onDispose(service.dispose);
  return service;
});
