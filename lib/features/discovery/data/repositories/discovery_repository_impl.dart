import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../domain/models/swipe_card_model.dart';
import '../../../match/domain/models/match_model.dart';

abstract class DiscoveryRepository {
  Future<List<SwipeCardModel>> fetchEligibleCards({
    required UserProfile currentUser,
    List<String> blockedUserIds = const [],
    int pageSize = 30,
    int minAge = 18,
    int maxAge = 65,
  });

  Future<MatchModel?> submitSwipe({
    required UserProfile currentUser,
    required SwipeCardModel card,
    required SwipeDirection direction,
  });
}

class DiscoveryRepositoryImpl implements DiscoveryRepository {
  final FirebaseFirestore? _firestore;

  DiscoveryRepositoryImpl([FirebaseFirestore? firestore])
      : _firestore = firestore;

  FirebaseFirestore get _db => _firestore ?? FirebaseFirestore.instance;

  bool _isLocalMode(UserProfile u) {
    final c = u.country.trim();
    return c.isNotEmpty &&
        !c.toLowerCase().contains('worldwide') &&
        !c.toLowerCase().contains('global');
  }

  Future<Set<String>> _previouslySwipedIds(String userId) async {
    if (userId.isEmpty || userId == 'user_current') return const {};
    try {
      final snap = await _db
          .collection('swipes')
          .where('fromUserId', isEqualTo: userId)
          .limit(500)
          .get();
      return snap.docs
          .map((d) => d.data()['toUserId']?.toString() ?? '')
          .where((id) => id.isNotEmpty)
          .toSet();
    } catch (_) {
      return const {};
    }
  }

  @override
  Future<List<SwipeCardModel>> fetchEligibleCards({
    required UserProfile currentUser,
    List<String> blockedUserIds = const [],
    int pageSize = 30,
    int minAge = 18,
    int maxAge = 65,
  }) async {
    final exclude = <String>{
      currentUser.id,
      'user_current',
      ...blockedUserIds,
    };
    try {
      final authUid = FirebaseAuth.instance.currentUser?.uid;
      if (authUid != null) exclude.add(authUid);
    } catch (_) {}
    exclude.addAll(await _previouslySwipedIds(currentUser.id));

    final rawLookingFor = currentUser.lookingForGender ??
        (UserProfile.isMaleGender(currentUser.gender)
            ? 'Women 👩'
            : (UserProfile.isFemaleGender(currentUser.gender)
                ? 'Men 👨'
                : 'Everyone'));

    bool eligible(UserProfile p) {
      if (exclude.contains(p.id)) return false;
      if (p.age < minAge || p.age > maxAge) return false;
      if (p.photoUrls.isEmpty) return false;
      if (UserProfile.isFemaleGender(rawLookingFor) &&
          !UserProfile.isFemaleGender(p.gender)) {
        return false;
      }
      if (UserProfile.isMaleGender(rawLookingFor) &&
          !UserProfile.isMaleGender(p.gender)) {
        return false;
      }
      return true;
    }

    Future<List<UserProfile>> fetch({String? country, required int limit}) async {
      Query<Map<String, dynamic>> q = _db.collection('users');
      if (country != null && country.isNotEmpty) {
        q = q.where('country', isEqualTo: country);
      }
      q = q.limit(limit);
      final snap = await q.get();
      return snap.docs
          .map((d) => UserProfile.fromMap(d.data(), d.id))
          .where(eligible)
          .toList();
    }

    try {
      // Primary: same-country deck (server-side equality, single-field index).
      // Fallback: global fill so thin/local markets never show an empty deck.
      var candidates = <UserProfile>[];
      if (_isLocalMode(currentUser)) {
        candidates = await fetch(country: currentUser.country, limit: pageSize * 4);
      }
      if (candidates.length < pageSize) {
        final global = await fetch(limit: pageSize * 4);
        final seen = candidates.map((p) => p.id).toSet();
        candidates = [
          ...candidates,
          ...global.where((p) => !seen.contains(p.id)),
        ];
      }
      return candidates
          .take(pageSize)
          .map((p) => SwipeCardModel(
                profile: p,
                compatibilityScore: p.calculateCompatibilityScore(currentUser),
              ))
          .toList();
    } catch (_) {
      return [];
    }
  }

  @override
  Future<MatchModel?> submitSwipe({
    required UserProfile currentUser,
    required SwipeCardModel card,
    required SwipeDirection direction,
  }) async {
    final db = _db;
    try {
      final targetUserId = card.profile.id;
      final swipeDocId = '${currentUser.id}_$targetUserId';
      final type = switch (direction) {
        SwipeDirection.left => 'pass',
        SwipeDirection.up => 'superlike',
        SwipeDirection.right => 'like',
        SwipeDirection.none => 'pass',
      };
      await db.collection('swipes').doc(swipeDocId).set({
        'fromUserId': currentUser.id,
        'toUserId': targetUserId,
        'type': type,
        'createdAt': FieldValue.serverTimestamp(),
      });

      // Passes never match; superlikes only match on mutual like (the
      // superlike itself is surfaced via notification type, not a match).
      if (direction == SwipeDirection.left) return null;

      final reverseSwipeDoc = await db
          .collection('swipes')
          .doc('${targetUserId}_${currentUser.id}')
          .get();

      final reverseData = reverseSwipeDoc.data();
      final reverseType = reverseData?['type']?.toString();
      final mutual = reverseSwipeDoc.exists &&
          (reverseType == 'like' || reverseType == 'superlike');
      if (!mutual) return null;

      final sortedIds = [currentUser.id, targetUserId]..sort();
      final matchDocId = 'match_${sortedIds[0]}_${sortedIds[1]}';
      final matchDoc = db.collection('matches').doc(matchDocId);
      await matchDoc.set({
        'userIds': sortedIds,
        'matchedAt': FieldValue.serverTimestamp(),
      }, SetOptions(merge: true));
      return MatchModel(
        id: matchDoc.id,
        userIds: sortedIds,
        otherUser: card.profile,
        matchedAt: DateTime.now(),
      );
    } catch (_) {
      return null;
    }
  }
}
