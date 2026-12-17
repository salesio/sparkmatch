import 'package:equatable/equatable.dart';
import '../../../profile/domain/models/user_profile.dart';

class MatchModel extends Equatable {
  final String id;
  final List<String> userIds;
  final UserProfile otherUser;
  final DateTime matchedAt;
  final String? lastMessage;
  final DateTime? lastMessageAt;
  final bool hasUnread;

  const MatchModel({
    required this.id,
    required this.userIds,
    required this.otherUser,
    required this.matchedAt,
    this.lastMessage,
    this.lastMessageAt,
    this.hasUnread = false,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'userIds': userIds,
      'matchedAt': matchedAt.toIso8601String(),
      'lastMessage': lastMessage,
      'lastMessageAt': lastMessageAt?.toIso8601String(),
      'hasUnread': hasUnread,
    };
  }

  factory MatchModel.fromMap(Map<String, dynamic> map, String docId, UserProfile otherUser) {
    return MatchModel(
      id: docId,
      userIds: List<String>.from(map['userIds'] ?? []),
      otherUser: otherUser,
      matchedAt: map['matchedAt'] != null
          ? DateTime.tryParse(map['matchedAt'] as String) ?? DateTime.now()
          : DateTime.now(),
      lastMessage: map['lastMessage'] as String?,
      lastMessageAt: map['lastMessageAt'] != null
          ? DateTime.tryParse(map['lastMessageAt'] as String)
          : null,
      hasUnread: map['hasUnread'] as bool? ?? false,
    );
  }

  MatchModel copyWith({
    String? id,
    List<String>? userIds,
    UserProfile? otherUser,
    DateTime? matchedAt,
    String? lastMessage,
    DateTime? lastMessageAt,
    bool? hasUnread,
  }) {
    return MatchModel(
      id: id ?? this.id,
      userIds: userIds ?? this.userIds,
      otherUser: otherUser ?? this.otherUser,
      matchedAt: matchedAt ?? this.matchedAt,
      lastMessage: lastMessage ?? this.lastMessage,
      lastMessageAt: lastMessageAt ?? this.lastMessageAt,
      hasUnread: hasUnread ?? this.hasUnread,
    );
  }

  @override
  List<Object?> get props => [
        id,
        userIds,
        otherUser,
        matchedAt,
        lastMessage,
        lastMessageAt,
        hasUnread,
      ];
}
