import 'dart:async';
import 'dart:convert';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:google_sign_in/google_sign_in.dart';
import '../../domain/models/user_profile.dart';
import '../../../../core/services/profile_storage_stub.dart'
    if (dart.library.html) '../../../../core/services/profile_storage_web.dart';

final profileRepositoryProvider = Provider<ProfileRepository>((ref) {
  return ProfileRepository();
});

final currentUserNotifierProvider =
    StateNotifierProvider<CurrentUserNotifier, UserProfile>((ref) {
  return CurrentUserNotifier();
});

UserProfile _getInitialProfile() {
  final cachedJson = loadProfileFromLocalStorage();
  if (cachedJson != null && cachedJson.isNotEmpty) {
    try {
      final map = jsonDecode(cachedJson) as Map<String, dynamic>;
      return UserProfile.fromMap(map, map['id'] ?? 'user_current');
    } catch (_) {}
  }

  return UserProfile(
    id: 'user_current',
    name: 'Utilizador SparkMatch',
    age: 24,
    country: 'Moçambique 🇲🇿',
    city: 'Maputo',
    bio: 'Conectando com pessoas incríveis! 🌍✨',
    intention: 'Relacionamento Sério 💍',
    likes: const ['Kizomba 🕺', 'Praia & Pôr do Sol 🌅', 'Gastronomia Local 🍲'],
    dislikes: const ['Falta de Pontualidade ⏰', 'Superficialidade 🙄'],
    photoUrls: const [
      'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=800&auto=format&fit=crop&q=80',
    ],
    isVerified: true,
    createdAt: DateTime.now(),
  );
}

class CurrentUserNotifier extends StateNotifier<UserProfile> {
  final FirebaseFirestore _firestore;
  StreamSubscription<User?>? _authSubscription;
  StreamSubscription<DocumentSnapshot<Map<String, dynamic>>>? _profileDocSubscription;

  CurrentUserNotifier([FirebaseFirestore? firestore])
      : _firestore = firestore ?? FirebaseFirestore.instance,
        super(_getInitialProfile()) {
    _initAuthListener();
  }

  void _initAuthListener() {
    final initialUser = FirebaseAuth.instance.currentUser;
    if (initialUser != null) {
      _subscribeToProfileSnapshots(initialUser.uid);
    }

    _authSubscription = FirebaseAuth.instance.authStateChanges().listen((authUser) {
      if (authUser != null) {
        _subscribeToProfileSnapshots(authUser.uid);
      } else {
        _profileDocSubscription?.cancel();
      }
    });
  }

  void _subscribeToProfileSnapshots(String uid) {
    _profileDocSubscription?.cancel();
    _profileDocSubscription = _firestore
        .collection('users')
        .doc(uid)
        .snapshots()
        .listen((snapshot) {
      if (snapshot.exists && snapshot.data() != null) {
        final remoteProfile = UserProfile.fromMap(snapshot.data()!, snapshot.id);
        state = remoteProfile;
        ProfileRepository.setActiveUser(remoteProfile);
        saveProfileToLocalStorage(jsonEncode(remoteProfile.toMap()));
      } else {
        final authUser = FirebaseAuth.instance.currentUser;
        if (authUser != null) {
          final isSuperAdmin = authUser.email == 'alves.rei.144@gmail.com' || uid == 'super_admin_salesio';
          final fallbackName = (authUser.displayName != null && authUser.displayName!.trim().isNotEmpty)
              ? authUser.displayName!.trim()
              : (authUser.email != null && authUser.email!.contains('@')
                  ? authUser.email!.split('@').first
                  : 'Novo Membro');

          final defaultProfile = UserProfile(
            id: uid,
            name: isSuperAdmin ? 'Salésio Machava' : fallbackName,
            age: isSuperAdmin ? 28 : 25,
            country: 'Moçambique 🇲🇿',
            city: 'Maputo',
            bio: isSuperAdmin
                ? 'Super Admin e Fundador do SparkMatch 👑. Conectando pessoas autênticas pela comunidade CPLP!'
                : 'Olá! Sou novo no SparkMatch 👋',
            intention: 'Relacionamento Sério 💍',
            likes: const ['Kizomba 🕺', 'Praia & Pôr do Sol 🌅', 'Gastronomia Local 🍲'],
            dislikes: const ['Falsidade 🚫'],
            photoUrls: authUser.photoURL != null && authUser.photoURL!.isNotEmpty
                ? [authUser.photoURL!]
                : const [],
            isVerified: isSuperAdmin,
            isSuperAdmin: isSuperAdmin,
            email: authUser.email ?? '',
            authMethod: authUser.providerData.any((p) => p.providerId == 'google.com')
                ? 'Conta Google 🌐'
                : 'E-mail & Senha ✉️',
            createdAt: DateTime.now(),
          );
          _firestore.collection('users').doc(uid).set(defaultProfile.toMap(), SetOptions(merge: true));
          state = defaultProfile;
          ProfileRepository.setActiveUser(defaultProfile);
          saveProfileToLocalStorage(jsonEncode(defaultProfile.toMap()));
        }
      }
    }, onError: (_) {});
  }

  Future<void> loadProfileForUid(String uid) async {
    _subscribeToProfileSnapshots(uid);
  }

  Future<void> updateProfile(UserProfile newProfile) async {
    state = newProfile;
    ProfileRepository.setActiveUser(newProfile);
    saveProfileToLocalStorage(jsonEncode(newProfile.toMap()));

    try {
      await _firestore
          .collection('users')
          .doc(newProfile.id)
          .set(newProfile.toMap(), SetOptions(merge: true));
    } catch (_) {}
  }

  @override
  void dispose() {
    _authSubscription?.cancel();
    _profileDocSubscription?.cancel();
    super.dispose();
  }
}

class ProfileRepository {
  static UserProfile? _activeUser;
  final FirebaseFirestore? _firestore;

  ProfileRepository([FirebaseFirestore? firestore]) : _firestore = firestore;

  static void setActiveUser(UserProfile profile) {
    _activeUser = profile;
  }

  UserProfile get currentUser {
    if (_activeUser != null) return _activeUser!;
    return UserProfile(
      id: 'user_current',
      name: 'Utilizador SparkMatch',
      age: 24,
      country: 'Moçambique 🇲🇿',
      city: 'Maputo',
      bio: 'Conectando com pessoas incríveis! 🌍✨',
      intention: 'Relacionamento Sério 💍',
      likes: const ['Kizomba 🕺', 'Praia & Pôr do Sol 🌅', 'Gastronomia Local 🍲'],
      dislikes: const ['Falta de Pontualidade ⏰', 'Superficialidade 🙄'],
      photoUrls: const [
        'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=800&auto=format&fit=crop&q=80',
      ],
      isVerified: true,
      createdAt: DateTime.now(),
    );
  }

  Future<List<UserProfile>> getDiscoveryCandidates() async {
    if (_firestore == null) return [];
    final snap = await _firestore.collection('users').limit(100).get();
    return snap.docs
        .where((doc) => doc.id != currentUser.id && doc.id != 'user_current')
        .map((doc) => UserProfile.fromMap(doc.data(), doc.id))
        .toList();
  }

  Future<void> updateProfile(UserProfile profile) async {
    _activeUser = profile;
    saveProfileToLocalStorage(jsonEncode(profile.toMap()));

    if (_firestore != null) {
      await _firestore
          .collection('users')
          .doc(profile.id)
          .set(profile.toMap(), SetOptions(merge: true));
    }
  }

  Future<void> deleteAccount() async {
    final firestore = _firestore ?? FirebaseFirestore.instance;
    final auth = FirebaseAuth.instance;
    final authUser = auth.currentUser;
    final uid = authUser?.uid ?? _activeUser?.id;

    if (uid != null && uid.isNotEmpty && uid != 'user_current') {
      try {
        // 1. Delete notifications subcollection
        final notifs = await firestore
            .collection('users')
            .doc(uid)
            .collection('notifications')
            .get();
        for (var doc in notifs.docs) {
          await doc.reference.delete();
        }

        // 2. Delete matches and their messages subcollections
        final matches = await firestore
            .collection('matches')
            .where('userIds', arrayContains: uid)
            .get();
        for (var doc in matches.docs) {
          final msgs = await doc.reference.collection('messages').get();
          for (var m in msgs.docs) {
            await m.reference.delete();
          }
          await doc.reference.delete();
        }

        // 3. Delete swipes
        final swipesFrom = await firestore
            .collection('swipes')
            .where('fromUserId', isEqualTo: uid)
            .get();
        for (var doc in swipesFrom.docs) {
          await doc.reference.delete();
        }
        final swipesTo = await firestore
            .collection('swipes')
            .where('toUserId', isEqualTo: uid)
            .get();
        for (var doc in swipesTo.docs) {
          await doc.reference.delete();
        }

        // 4. Delete user document from Firestore
        await firestore.collection('users').doc(uid).delete();
      } catch (_) {}
    }

    // 5. Delete Firebase Authentication User Account
    if (authUser != null) {
      try {
        await authUser.delete();
      } on FirebaseAuthException catch (e) {
        if (e.code == 'requires-recent-login') {
          try {
            final googleSignIn = GoogleSignIn();
            if (await googleSignIn.isSignedIn()) {
              final googleUser = await googleSignIn.signIn();
              if (googleUser != null) {
                final googleAuth = await googleUser.authentication;
                final cred = GoogleAuthProvider.credential(
                  accessToken: googleAuth.accessToken,
                  idToken: googleAuth.idToken,
                );
                await authUser.reauthenticateWithCredential(cred);
                await authUser.delete();
              }
            }
          } catch (_) {}
        }
      } catch (_) {}
    }

    // 6. Google Sign-In Disconnect & Firebase Sign-Out
    try {
      final googleSignIn = GoogleSignIn();
      if (await googleSignIn.isSignedIn()) {
        await googleSignIn.signOut();
        await googleSignIn.disconnect();
      }
    } catch (_) {}

    try {
      await auth.signOut();
    } catch (_) {}

    // 7. Clear local storage cache
    saveProfileToLocalStorage('');
    _activeUser = null;
  }
}
