import 'package:cloud_firestore/cloud_firestore.dart';
import '../../domain/models/message_model.dart';

abstract class ChatRepository {
  Stream<List<MessageModel>> getMessagesStream(String matchId);
  Future<void> sendMessage({
    required String matchId,
    required String senderId,
    required String text,
  });
}

class ChatRepositoryImpl implements ChatRepository {
  final FirebaseFirestore? _firestore;

  ChatRepositoryImpl([FirebaseFirestore? firestore]) : _firestore = firestore;

  @override
  Stream<List<MessageModel>> getMessagesStream(String matchId) {
    if (_firestore != null) {
      try {
        return _firestore
            .collection('chats')
            .doc(matchId)
            .collection('messages')
            .orderBy('timestamp', descending: false)
            .snapshots()
            .map((snapshot) {
          return snapshot.docs
              .map((doc) => MessageModel.fromMap(doc.data(), doc.id))
              .toList();
        });
      } catch (e) {
        // Fallback to initial mock messages
      }
    }

    return Stream.value([
      MessageModel(
        id: 'msg_1',
        matchId: matchId,
        senderId: 'other_user',
        text: 'Oi! SparkMatch? 😊',
        timestamp: DateTime.now().subtract(const Duration(minutes: 15)),
        isRead: true,
      ),
      MessageModel(
        id: 'msg_2',
        matchId: matchId,
        senderId: 'user_current',
        text: 'Olá! Tudo bem? Prazer em conectar-me contigo! 💃',
        timestamp: DateTime.now().subtract(const Duration(minutes: 10)),
        isRead: true,
      ),
    ]);
  }

  @override
  Future<void> sendMessage({
    required String matchId,
    required String senderId,
    required String text,
  }) async {
    final messageData = {
      'matchId': matchId,
      'senderId': senderId,
      'text': text,
      'timestamp': FieldValue.serverTimestamp(),
      'isRead': false,
    };

    if (_firestore != null) {
      try {
        await _firestore
            .collection('chats')
            .doc(matchId)
            .collection('messages')
            .add(messageData);

        await _firestore.collection('matches').doc(matchId).set({
          'lastMessage': text,
          'lastMessageAt': FieldValue.serverTimestamp(),
          'hasUnread': true,
        }, SetOptions(merge: true));
      } catch (e) {
        // Handled silently
      }
    }
  }
}
