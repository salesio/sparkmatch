import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../../core/providers/notification_provider.dart';
import '../../../../core/utils/mock_seeder.dart';
import '../../../../core/services/ad_gate_service.dart';
import '../../../../core/services/analytics_service.dart';
import '../../../../core/localization/app_language_provider.dart';

class ChatDetailScreen extends ConsumerStatefulWidget {
  final String matchId;

  const ChatDetailScreen({
    super.key,
    required this.matchId,
  });

  @override
  ConsumerState<ChatDetailScreen> createState() => _ChatDetailScreenState();
}

class _ChatDetailScreenState extends ConsumerState<ChatDetailScreen> {
  final TextEditingController _messageController = TextEditingController();
  UserProfile? _otherUser;
  bool _isLoading = true;
  bool _hasSentMessageInSession = false;

  @override
  void initState() {
    super.initState();
    _loadOtherUser();
  }

  Future<void> _loadOtherUser() async {
    final String targetId = widget.matchId.replaceFirst('admin_', '').replaceFirst('match_', '');
    final mockList = MockSeeder.seedProfiles();
    final matchingMock = mockList.where((p) => p.id == targetId).firstOrNull;

    if (matchingMock != null && mounted) {
      setState(() {
        _otherUser = matchingMock;
        _isLoading = false;
      });
    }

    try {
      final matchDoc = await FirebaseFirestore.instance.collection('matches').doc(widget.matchId).get();
      if (matchDoc.exists && matchDoc.data() != null) {
        final data = matchDoc.data()!;
        final userIds = List<String>.from(data['userIds'] ?? []);
        final currentUid = FirebaseAuth.instance.currentUser?.uid ?? 'user_current';
        final otherId = userIds.firstWhere(
          (id) => id != currentUid,
          orElse: () => userIds.isNotEmpty ? userIds.last : targetId,
        );

        if (otherId.isNotEmpty) {
          final userDoc = await FirebaseFirestore.instance.collection('users').doc(otherId).get();
          if (userDoc.exists && userDoc.data() != null) {
            if (mounted) {
              setState(() {
                _otherUser = UserProfile.fromMap(userDoc.data()!, userDoc.id);
                _isLoading = false;
              });
            }
            return;
          }
        }

        if (data.containsKey('otherUserName') && (data['otherUserName'] as String).isNotEmpty) {
          if (mounted) {
            setState(() {
              _otherUser = UserProfile(
                id: otherId,
                name: data['otherUserName'],
                age: 24,
                country: 'Moçambique 🇲🇿',
                city: 'Maputo',
                bio: 'Conversa no SparkMatch 💬',
                intention: 'Conexão',
                photoUrls: [
                  if (data['otherUserPhoto'] != null && (data['otherUserPhoto'] as String).isNotEmpty)
                    data['otherUserPhoto']
                  else
                    'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=800&auto=format&fit=crop&q=80'
                ],
                createdAt: DateTime.now(),
              );
              _isLoading = false;
            });
          }
        }
      }
    } catch (_) {
    } finally {
      if (mounted && _otherUser == null) {
        final fallbackMock = mockList.firstWhere((p) => p.id == targetId, orElse: () => mockList.first);
        setState(() {
          _otherUser = fallbackMock;
          _isLoading = false;
        });
      }
    }
  }

  @override
  void dispose() {
    _messageController.dispose();
    super.dispose();
  }

  Future<void> _sendMessage() async {
    final text = _messageController.text.trim();
    if (text.isEmpty) return;

    final currentUser = ref.read(currentUserNotifierProvider);
    final canProceed = await ref.read(adGateServiceProvider).checkMessageAdGate(
          context,
          isProActive: currentUser.isProActive,
        );
    if (!canProceed) return;

    final currentUid = FirebaseAuth.instance.currentUser?.uid ?? 'super_admin_salesio';
    final messageData = {
      'matchId': widget.matchId,
      'senderId': currentUid,
      'text': text,
      'timestamp': FieldValue.serverTimestamp(),
      'createdAt': DateTime.now().toIso8601String(),
    };

    _messageController.clear();
    if (!_hasSentMessageInSession) {
      _hasSentMessageInSession = true;
      ref.read(analyticsServiceProvider).logFirstMessage();
    }

    try {
      await FirebaseFirestore.instance
          .collection('chats')
          .doc(widget.matchId)
          .collection('messages')
          .add(messageData);

      await FirebaseFirestore.instance
          .collection('matches')
          .doc(widget.matchId)
          .set({
        'lastMessage': text,
        'lastMessageAt': FieldValue.serverTimestamp(),
        'updatedAt': FieldValue.serverTimestamp(),
        'userIds': [currentUid, _otherUser?.id ?? 'user_partner'],
        'otherUserName': _otherUser?.name ?? 'Utilizador',
        'otherUserPhoto': _otherUser?.photoUrls.isNotEmpty == true ? _otherUser!.photoUrls.first : '',
        'hasUnread': true,
      }, SetOptions(merge: true));

      if (_otherUser != null && _otherUser!.id.isNotEmpty) {
        final currentUser = ref.read(currentUserNotifierProvider);
        ref.read(notificationServiceProvider).sendNotificationToUser(
              userId: _otherUser!.id,
              title: '💬 Nova Mensagem de ${currentUser.name}',
              body: text,
              type: 'chat',
              avatarUrl: currentUser.photoUrls.isNotEmpty ? currentUser.photoUrls.first : null,
              data: {
                'matchId': widget.matchId,
                'senderId': currentUid,
                'type': 'chat',
              },
            );
      }
    } catch (_) {}
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final tr = ref.watch(appTranslationsProvider);

    if (_isLoading || _otherUser == null) {
      return Scaffold(
        appBar: AppBar(
          leading: IconButton(
            icon: const Icon(Icons.arrow_back_rounded),
            onPressed: () {
              if (context.canPop()) {
                context.pop();
              } else {
                context.go('/matches');
              }
            },
          ),
          title: Text(tr.get('searching_profiles')),
        ),
        body: const Center(
          child: CircularProgressIndicator(color: AppColors.primary),
        ),
      );
    }

    final matchUser = _otherUser!;

    return ResponsiveLayout(
      child: Scaffold(
        appBar: AppBar(
          leading: IconButton(
            icon: const Icon(Icons.arrow_back_rounded),
            onPressed: () {
              if (context.canPop()) {
                context.pop();
              } else {
                context.go('/matches');
              }
            },
          ),
          titleSpacing: 4,
          title: Row(
            children: [
              SafeImage(
                url: matchUser.photoUrls.isNotEmpty ? matchUser.photoUrls.first : null,
                width: 36,
                height: 36,
                borderRadius: BorderRadius.circular(18),
                fallbackName: matchUser.name,
              ),
              const Gap(10),
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    matchUser.name,
                    style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold),
                  ),
                  StreamBuilder<DocumentSnapshot<Map<String, dynamic>>>(
                    stream: FirebaseFirestore.instance.collection('users').doc(matchUser.id).snapshots(),
                    builder: (context, userSnap) {
                      final isUserOnline = userSnap.hasData && userSnap.data!.exists
                          ? (userSnap.data!.data()?['isOnline'] as bool? ?? matchUser.isOnline)
                          : matchUser.isOnline;

                      return Row(
                        children: [
                          Container(
                            width: 8,
                            height: 8,
                            decoration: BoxDecoration(
                              color: isUserOnline ? Colors.greenAccent : Colors.grey,
                              shape: BoxShape.circle,
                            ),
                          ),
                          const Gap(4),
                          Text(
                            isUserOnline ? tr.get('online_now') : tr.get('offline'),
                            style: const TextStyle(fontSize: 11, color: Colors.grey),
                          ),
                        ],
                      );
                    },
                  ),
                ],
              ),
            ],
          ),
        ),
        body: Column(
          children: [
            Expanded(
              child: StreamBuilder<QuerySnapshot<Map<String, dynamic>>>(
                stream: FirebaseFirestore.instance
                    .collection('chats')
                    .doc(widget.matchId)
                    .collection('messages')
                    .snapshots(),
                builder: (context, snapshot) {
                  if (snapshot.connectionState == ConnectionState.waiting && !snapshot.hasData) {
                    return const Center(child: CircularProgressIndicator(color: AppColors.primary));
                  }

                  final rawDocs = snapshot.data?.docs ?? [];
                  final docs = List<QueryDocumentSnapshot<Map<String, dynamic>>>.from(rawDocs);
                  docs.sort((a, b) {
                    final aStr = a.data()['createdAt']?.toString() ?? '';
                    final bStr = b.data()['createdAt']?.toString() ?? '';
                    return aStr.compareTo(bStr);
                  });

                  final currentUid = FirebaseAuth.instance.currentUser?.uid ?? 'super_admin_salesio';

                  // Mark incoming unread messages as read
                  for (var doc in docs) {
                    final data = doc.data();
                    final senderId = data['senderId'] as String? ?? '';
                    if (senderId != currentUid && (data['isRead'] != true || data['status'] != 'read')) {
                      doc.reference.update({'isRead': true, 'status': 'read'}).catchError((_) {});
                    }
                  }

                  if (docs.isEmpty) {
                    return Center(
                      child: Padding(
                        padding: const EdgeInsets.symmetric(horizontal: 24),
                        child: Column(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            SafeImage(
                              url: matchUser.photoUrls.isNotEmpty ? matchUser.photoUrls.first : null,
                              width: 72,
                              height: 72,
                              borderRadius: BorderRadius.circular(36),
                              fallbackName: matchUser.name,
                            ),
                            const Gap(12),
                            Text(
                              '${tr.get('chat')} • ${matchUser.name} 💬',
                              textAlign: TextAlign.center,
                              style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                            ),
                            const Gap(6),
                            Text(
                              tr.get('tagline'),
                              textAlign: TextAlign.center,
                              style: const TextStyle(color: Colors.grey, fontSize: 13, height: 1.4),
                            ),
                          ],
                        ),
                      ),
                    );
                  }

                  return ListView.builder(
                    padding: const EdgeInsets.all(16),
                    itemCount: docs.length,
                    itemBuilder: (context, index) {
                      final data = docs[index].data();
                      final senderId = data['senderId'] as String? ?? '';
                      final text = data['text'] as String? ?? '';
                      final isRead = data['isRead'] as bool? ?? false;
                      final status = data['status'] as String? ?? (isRead ? 'read' : 'sent');

                      final isMe = senderId == currentUid ||
                          senderId == 'alves.rei.144@gmail.com' ||
                          senderId == 'user_current' ||
                          senderId == 'super_admin_salesio';

                      return Align(
                        alignment: isMe ? Alignment.centerRight : Alignment.centerLeft,
                        child: Container(
                          margin: const EdgeInsets.only(bottom: 12),
                          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                          constraints: BoxConstraints(maxWidth: MediaQuery.of(context).size.width * 0.75),
                          decoration: BoxDecoration(
                            color: isMe
                                ? AppColors.primary
                                : (isDark ? Colors.grey.shade800 : Colors.grey.shade200),
                            borderRadius: BorderRadius.only(
                              topLeft: const Radius.circular(18),
                              topRight: const Radius.circular(18),
                              bottomLeft: isMe ? const Radius.circular(18) : const Radius.circular(4),
                              bottomRight: isMe ? const Radius.circular(4) : const Radius.circular(18),
                            ),
                          ),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.end,
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              Text(
                                text,
                                style: TextStyle(
                                  color: isMe ? Colors.white : (isDark ? Colors.white : Colors.black87),
                                  fontSize: 14,
                                ),
                              ),
                              if (isMe) ...[
                                const Gap(4),
                                Row(
                                  mainAxisSize: MainAxisSize.min,
                                  children: [
                                    if (status == 'sent')
                                      const Icon(Icons.check, size: 14, color: Colors.white70)
                                    else if (status == 'delivered')
                                      const Icon(Icons.done_all, size: 14, color: Colors.white70)
                                    else
                                      const Icon(Icons.done_all, size: 14, color: Color(0xFF00E5FF)),
                                  ],
                                ),
                              ],
                            ],
                          ),
                        ),
                      );
                    },
                  );
                },
              ),
            ),
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: isDark ? AppColors.darkSurface : Colors.white,
                border: Border(
                  top: BorderSide(color: isDark ? Colors.white10 : Colors.grey.shade200),
                ),
              ),
              child: Row(
                children: [
                  Expanded(
                    child: TextField(
                      controller: _messageController,
                      decoration: InputDecoration(
                        hintText: tr.get('type_message'),
                        filled: true,
                        fillColor: isDark ? Colors.white10 : Colors.grey.shade100,
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(24),
                          borderSide: BorderSide.none,
                        ),
                        contentPadding: const EdgeInsets.symmetric(horizontal: 20, vertical: 10),
                      ),
                      onSubmitted: (_) => _sendMessage(),
                    ),
                  ),
                  const Gap(8),
                  IconButton.filled(
                    onPressed: _sendMessage,
                    icon: const Icon(Icons.send_rounded, color: Colors.white),
                    style: IconButton.styleFrom(backgroundColor: AppColors.primary),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
