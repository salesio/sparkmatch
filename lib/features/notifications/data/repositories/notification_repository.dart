import 'dart:async';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../domain/models/app_notification_model.dart';

final notificationRepositoryProvider = Provider<NotificationRepository>((ref) {
  return NotificationRepository();
});

final unreadNotificationsCountProvider = StreamProvider.autoDispose<int>((ref) {
  final currentUserId = FirebaseAuth.instance.currentUser?.uid ?? 'super_admin_salesio';
  final repo = ref.watch(notificationRepositoryProvider);
  return repo.watchUnreadCount(currentUserId);
});

final unreadMatchesCountProvider = StreamProvider.autoDispose<int>((ref) {
  final currentUid = FirebaseAuth.instance.currentUser?.uid;
  if (currentUid == null || currentUid.isEmpty) {
    return Stream.value(0);
  }

  return FirebaseFirestore.instance
      .collection('matches')
      .where('userIds', arrayContains: currentUid)
      .snapshots()
      .map((snapshot) {
    int count = 0;
    for (var doc in snapshot.docs) {
      final hasUnread = doc.data()['hasUnread'] as bool? ?? false;
      if (hasUnread) {
        count++;
      }
    }
    return count;
  });
});

class NotificationRepository {
  final FirebaseFirestore _firestore;

  NotificationRepository({FirebaseFirestore? firestore})
      : _firestore = firestore ?? FirebaseFirestore.instance;

  CollectionReference<Map<String, dynamic>> _getUserNotificationsRef(String userId) {
    return _firestore.collection('users').doc(userId).collection('notifications');
  }

  Stream<List<AppNotificationModel>> watchUserNotifications(String userId) {
    if (userId.isEmpty) return Stream.value([]);

    return _getUserNotificationsRef(userId)
        .orderBy('createdAt', descending: true)
        .snapshots()
        .map((snapshot) {
      return snapshot.docs.map((doc) => AppNotificationModel.fromFirestore(doc)).toList();
    });
  }

  Stream<int> watchUnreadCount(String userId) {
    if (userId.isEmpty) return Stream.value(0);

    return _getUserNotificationsRef(userId)
        .where('isRead', isEqualTo: false)
        .snapshots()
        .map((snapshot) => snapshot.docs.length);
  }

  Future<String> createNotification({
    required String userId,
    required String title,
    required String body,
    required String type,
    String? avatarUrl,
    Map<String, dynamic>? data,
  }) async {
    if (userId.isEmpty) return '';

    final docRef = _getUserNotificationsRef(userId).doc();
    await docRef.set({
      'id': docRef.id,
      'userId': userId,
      'title': title,
      'body': body,
      'type': type,
      'isRead': false,
      'createdAt': FieldValue.serverTimestamp(),
      'avatarUrl': avatarUrl,
      'data': data,
    });

    return docRef.id;
  }

  Future<void> markAsRead(String userId, String notificationId) async {
    if (userId.isEmpty || notificationId.isEmpty) return;

    try {
      await _getUserNotificationsRef(userId).doc(notificationId).update({
        'isRead': true,
      });
    } catch (_) {}
  }

  Future<void> markAllAsRead(String userId) async {
    if (userId.isEmpty) return;

    try {
      final snap = await _getUserNotificationsRef(userId)
          .where('isRead', isEqualTo: false)
          .get();

      final batch = _firestore.batch();
      for (var doc in snap.docs) {
        batch.update(doc.reference, {'isRead': true});
      }
      await batch.commit();
    } catch (_) {}
  }

  Future<void> deleteNotification(String userId, String notificationId) async {
    if (userId.isEmpty || notificationId.isEmpty) return;

    try {
      await _getUserNotificationsRef(userId).doc(notificationId).delete();
    } catch (_) {}
  }

  Future<void> clearAllNotifications(String userId) async {
    if (userId.isEmpty) return;

    try {
      final snap = await _getUserNotificationsRef(userId).get();
      final batch = _firestore.batch();
      for (var doc in snap.docs) {
        batch.delete(doc.reference);
      }
      await batch.commit();
    } catch (_) {}
  }
}
