import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:equatable/equatable.dart';

DateTime? _parseDateTime(dynamic val) {
  if (val == null) return null;
  if (val is String) return DateTime.tryParse(val);
  if (val is Timestamp) return val.toDate();
  if (val is int) return DateTime.fromMillisecondsSinceEpoch(val);
  return null;
}

class UserProfile extends Equatable {
  final String id;
  final String name;
  final int age;
  final String country;
  final String city;
  final double latitude;
  final double longitude;
  final String bio;
  final String intention;
  final List<String> likes;
  final List<String> dislikes;
  final List<String> photoUrls;
  final bool isVerified;
  final List<String> blockedUserIds;
  final DateTime createdAt;
  final DateTime trialEndsAt;
  final DateTime? premiumExpiresAt;
  final String? email;
  final String? phoneNumber;
  final bool isSuperAdmin;
  final String authMethod;
  final String subscriptionTier;

  /// One-time 48h Pro trial granted on the user's first match (see plan).
  /// Null until granted; [firstMatchTrialUsed] prevents re-granting.
  final DateTime? triggeredTrialEndsAt;
  final bool firstMatchTrialUsed;

  // Extended Bumble Profile Fields
  final String? height;
  final String? education;
  final String? drinking;
  final String? smoking;
  final String? gender;
  final String? lookingForGender;
  final String? wantKids;
  final String? hasKids;
  final String? politics;
  final String? religion;
  final String? statusNote;
  final List<String> lookingForGoals;
  final List<String> desiredQualities;

  // Presence & Online Status
  final bool isOnline;
  final DateTime? lastSeenAt;

  // ignore: prefer_const_constructors_in_immutables
  UserProfile({
    required this.id,
    required this.name,
    required this.age,
    required this.country,
    required this.city,
    this.latitude = 0.0,
    this.longitude = 0.0,
    required this.bio,
    required this.intention,
    this.likes = const [],
    this.dislikes = const [],
    required this.photoUrls,
    this.isVerified = false,
    this.blockedUserIds = const [],
    required this.createdAt,
    DateTime? trialEndsAt,
    this.premiumExpiresAt,
    this.email,
    this.phoneNumber,
    this.isSuperAdmin = false,
    this.authMethod = 'E-mail & Senha ✉️',
    this.subscriptionTier = 'free',
    this.triggeredTrialEndsAt,
    this.firstMatchTrialUsed = false,
    this.height,
    this.education,
    this.drinking,
    this.smoking,
    this.gender,
    this.lookingForGender,
    this.wantKids,
    this.hasKids,
    this.politics,
    this.religion,
    this.statusNote,
    this.lookingForGoals = const [],
    this.desiredQualities = const [],
    this.isOnline = false,
    this.lastSeenAt,
  }) : trialEndsAt = trialEndsAt ?? createdAt;

  bool get isPaidPro {
    if (isSuperAdmin) return true;
    if (premiumExpiresAt != null) {
      return DateTime.now().isBefore(premiumExpiresAt!);
    }
    if (subscriptionTier.startsWith('tier_') || subscriptionTier == 'pro' || subscriptionTier == 'premium') {
      return true;
    }
    return false;
  }

  /// Legacy 14-day trial (accounts created before the no-trial policy).
  /// Grandfathered until its stored expiry; new users are `free` by default.
  bool get isTrialActive {
    if (isPaidPro) return false;
    if (subscriptionTier != 'trial') return false;
    return DateTime.now().isBefore(trialEndsAt);
  }

  /// One-time 48h Pro trial granted automatically on the first match.
  bool get isTriggeredTrialActive {
    if (isPaidPro) return false;
    final ends = triggeredTrialEndsAt;
    if (ends == null) return false;
    return DateTime.now().isBefore(ends);
  }

  /// First-24h experience grace for new free users: higher swipe allowance
  /// and no interstitial ads (see DiscoveryController/AdGateService).
  /// Grace is NOT Pro and does not change [badgeTitle].
  bool get isInGracePeriod {
    if (isPaidPro || isTrialActive || isTriggeredTrialActive) return false;
    if (subscriptionTier != 'free') return false;
    final age = DateTime.now().difference(createdAt);
    return age >= Duration.zero && age < const Duration(hours: 24);
  }

  bool get isProActive {
    return isPaidPro || isTrialActive || isTriggeredTrialActive;
  }

  String get badgeTitle {
    if (isSuperAdmin) return 'Super Admin Pro 👑';
    if (isPaidPro) return 'SparkMatch Pro ⭐';
    if (isTriggeredTrialActive || isTrialActive) {
      return 'SparkMatch Trial (${trialDaysRemaining}d) ⏳';
    }
    return 'Conta Gratuita';
  }

  int get trialDaysRemaining {
    final now = DateTime.now();
    var best = 0;
    if (isTrialActive) {
      best = trialEndsAt.difference(now).inDays.clamp(0, 14);
    }
    final triggered = triggeredTrialEndsAt;
    if (triggered != null && now.isBefore(triggered)) {
      final days = triggered.difference(now).inDays.clamp(0, 2);
      if (days > best) best = days;
    }
    return best;
  }

  String get displayEmail {
    if (email != null && email!.trim().isNotEmpty) {
      return email!.trim();
    }
    final sanitized = name
        .toLowerCase()
        .replaceAll('ã', 'a')
        .replaceAll('á', 'a')
        .replaceAll('à', 'a')
        .replaceAll('â', 'a')
        .replaceAll('é', 'e')
        .replaceAll('ê', 'e')
        .replaceAll('í', 'i')
        .replaceAll('ó', 'o')
        .replaceAll('ô', 'o')
        .replaceAll('õ', 'o')
        .replaceAll('ú', 'u')
        .replaceAll('ç', 'c')
        .replaceAll(RegExp(r'[^a-z0-9]'), '.')
        .replaceAll(RegExp(r'\.+'), '.')
        .trim();
    final cleanName = (sanitized.isNotEmpty && sanitized != '.') ? sanitized : 'utilizador';
    return '$cleanName@gmail.com';
  }

  int calculateCompatibilityScore(UserProfile currentUser) {
    int score = 50;

    if (intention == currentUser.intention) {
      score += 20;
    }

    final sharedLikes = likes.toSet().intersection(currentUser.likes.toSet());
    score += sharedLikes.length * 10;

    final dealbreakers = likes.toSet().intersection(currentUser.dislikes.toSet());
    score -= dealbreakers.length * 15;

    return score.clamp(15, 99);
  }

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'name': name,
      'age': age,
      'country': country,
      'city': city,
      'latitude': latitude,
      'longitude': longitude,
      'bio': bio,
      'intention': intention,
      'likes': likes,
      'dislikes': dislikes,
      'photoUrls': photoUrls,
      'isVerified': isVerified || isSuperAdmin,
      'blockedUserIds': blockedUserIds,
      'createdAt': createdAt.toIso8601String(),
      'trialEndsAt': trialEndsAt.toIso8601String(),
      'premiumExpiresAt': premiumExpiresAt?.toIso8601String(),
      'email': displayEmail,
      'phoneNumber': phoneNumber,
      'isSuperAdmin': isSuperAdmin || (email == 'alves.rei.144@gmail.com'),
      'authMethod': authMethod,
      'subscriptionTier': subscriptionTier,
      'triggeredTrialEndsAt': triggeredTrialEndsAt?.toIso8601String(),
      'firstMatchTrialUsed': firstMatchTrialUsed,
      'height': height,
      'education': education,
      'drinking': drinking,
      'smoking': smoking,
      'gender': gender,
      'lookingForGender': lookingForGender,
      'wantKids': wantKids,
      'hasKids': hasKids,
      'politics': politics,
      'religion': religion,
      'statusNote': statusNote,
      'lookingForGoals': lookingForGoals,
      'desiredQualities': desiredQualities,
      'isOnline': isOnline,
      'lastSeenAt': lastSeenAt?.toIso8601String(),
    };
  }

  factory UserProfile.fromMap(Map<String, dynamic> map, String docId) {
    final created = _parseDateTime(map['createdAt']) ?? DateTime.now();

    final userName = map['name'] as String? ?? '';
    final userEmail = map['email'] as String?;
    final userPhone = map['phoneNumber'] as String?;
    final subTier = map['subscriptionTier'] as String? ?? 'free';
    final isAdmin = (map['isSuperAdmin'] as bool? ?? false) ||
        (userEmail == 'alves.rei.144@gmail.com') ||
        (docId == 'alves.rei.144@gmail.com') ||
        userName.toLowerCase().contains('salésio machava') ||
        userName.toLowerCase().contains('salesio machava');

    final trialDateParsed = _parseDateTime(map['trialEndsAt']);
    final premiumExpiryParsed = _parseDateTime(map['premiumExpiresAt']);
    final lastSeenParsed = _parseDateTime(map['lastSeenAt']);

    return UserProfile(
      id: docId,
      name: userName.isNotEmpty ? userName : 'Utilizador',
      age: map['age'] as int? ?? 18,
      country: map['country'] as String? ?? 'Moçambique 🇲🇿',
      city: map['city'] as String? ?? 'Maputo',
      latitude: (map['latitude'] as num?)?.toDouble() ?? 0.0,
      longitude: (map['longitude'] as num?)?.toDouble() ?? 0.0,
      bio: map['bio'] as String? ?? '',
      intention: map['intention'] as String? ?? 'Relacionamento Sério 💍',
      likes: List<String>.from(map['likes'] ?? []),
      dislikes: List<String>.from(map['dislikes'] ?? []),
      photoUrls: List<String>.from(map['photoUrls'] ?? []),
      isVerified: isAdmin ? true : (map['isVerified'] as bool? ?? false),
      blockedUserIds: List<String>.from(map['blockedUserIds'] ?? []),
      createdAt: created,
      trialEndsAt: trialDateParsed ?? created,
      triggeredTrialEndsAt: _parseDateTime(map['triggeredTrialEndsAt']),
      firstMatchTrialUsed: map['firstMatchTrialUsed'] as bool? ?? false,
      premiumExpiresAt: premiumExpiryParsed,
      email: userEmail,
      phoneNumber: userPhone,
      isSuperAdmin: isAdmin,
      authMethod: map['authMethod'] as String? ??
          (userPhone != null && userPhone.isNotEmpty ? 'Telemóvel 📱' : (userEmail != null && userEmail.contains('gmail') ? 'Conta Google 🌐' : 'E-mail & Senha ✉️')),
      subscriptionTier: subTier,
      height: map['height'] as String?,
      education: map['education'] as String?,
      drinking: map['drinking'] as String?,
      smoking: map['smoking'] as String?,
      gender: map['gender'] as String?,
      lookingForGender: map['lookingForGender'] as String?,
      wantKids: map['wantKids'] as String?,
      hasKids: map['hasKids'] as String?,
      politics: map['politics'] as String?,
      religion: map['religion'] as String?,
      statusNote: map['statusNote'] as String?,
      lookingForGoals: List<String>.from(map['lookingForGoals'] ?? []),
      desiredQualities: List<String>.from(map['desiredQualities'] ?? []),
      isOnline: map['isOnline'] as bool? ?? false,
      lastSeenAt: lastSeenParsed,
    );
  }

  UserProfile copyWith({
    String? id,
    String? name,
    int? age,
    String? country,
    String? city,
    double? latitude,
    double? longitude,
    String? bio,
    String? intention,
    List<String>? likes,
    List<String>? dislikes,
    List<String>? photoUrls,
    bool? isVerified,
    List<String>? blockedUserIds,
    DateTime? createdAt,
    DateTime? trialEndsAt,
    DateTime? premiumExpiresAt,
    String? email,
    String? phoneNumber,
    bool? isSuperAdmin,
    String? authMethod,
    String? subscriptionTier,
    DateTime? triggeredTrialEndsAt,
    bool? firstMatchTrialUsed,
    String? height,
    String? education,
    String? drinking,
    String? smoking,
    String? gender,
    String? lookingForGender,
    String? wantKids,
    String? hasKids,
    String? politics,
    String? religion,
    String? statusNote,
    List<String>? lookingForGoals,
    List<String>? desiredQualities,
    bool? isOnline,
    DateTime? lastSeenAt,
  }) {
    return UserProfile(
      id: id ?? this.id,
      name: name ?? this.name,
      age: age ?? this.age,
      country: country ?? this.country,
      city: city ?? this.city,
      latitude: latitude ?? this.latitude,
      longitude: longitude ?? this.longitude,
      bio: bio ?? this.bio,
      intention: intention ?? this.intention,
      likes: likes ?? this.likes,
      dislikes: dislikes ?? this.dislikes,
      photoUrls: photoUrls ?? this.photoUrls,
      isVerified: isVerified ?? this.isVerified,
      blockedUserIds: blockedUserIds ?? this.blockedUserIds,
      createdAt: createdAt ?? this.createdAt,
      trialEndsAt: trialEndsAt ?? this.trialEndsAt,
      premiumExpiresAt: premiumExpiresAt ?? this.premiumExpiresAt,
      email: email ?? this.email,
      phoneNumber: phoneNumber ?? this.phoneNumber,
      isSuperAdmin: isSuperAdmin ?? this.isSuperAdmin,
      authMethod: authMethod ?? this.authMethod,
      subscriptionTier: subscriptionTier ?? this.subscriptionTier,
      triggeredTrialEndsAt: triggeredTrialEndsAt ?? this.triggeredTrialEndsAt,
      firstMatchTrialUsed: firstMatchTrialUsed ?? this.firstMatchTrialUsed,
      height: height ?? this.height,
      education: education ?? this.education,
      drinking: drinking ?? this.drinking,
      smoking: smoking ?? this.smoking,
      gender: gender ?? this.gender,
      lookingForGender: lookingForGender ?? this.lookingForGender,
      wantKids: wantKids ?? this.wantKids,
      hasKids: hasKids ?? this.hasKids,
      politics: politics ?? this.politics,
      religion: religion ?? this.religion,
      statusNote: statusNote ?? this.statusNote,
      lookingForGoals: lookingForGoals ?? this.lookingForGoals,
      desiredQualities: desiredQualities ?? this.desiredQualities,
      isOnline: isOnline ?? this.isOnline,
      lastSeenAt: lastSeenAt ?? this.lastSeenAt,
    );
  }

  @override
  List<Object?> get props => [
        id,
        name,
        age,
        country,
        city,
        latitude,
        longitude,
        bio,
        intention,
        likes,
        dislikes,
        photoUrls,
        isVerified,
        blockedUserIds,
        createdAt,
        trialEndsAt,
        premiumExpiresAt,
        email,
        phoneNumber,
        isSuperAdmin,
        authMethod,
        subscriptionTier,
        triggeredTrialEndsAt,
        firstMatchTrialUsed,
        height,
        education,
        drinking,
        smoking,
        gender,
        lookingForGender,
        wantKids,
        hasKids,
        politics,
        religion,
        statusNote,
        lookingForGoals,
        desiredQualities,
        isOnline,
        lastSeenAt,
      ];

  static bool isFemaleGender(String? raw) {
    if (raw == null || raw.trim().isEmpty) return false;
    final g = raw.toLowerCase().trim();
    if (g.contains('👩') || g.contains('👧') || g.contains('👱‍♀️') || g.contains('👵')) return true;
    final femaleTokens = [
      'women', 'woman', 'mulher', 'mulheres', 'female', 'feminino', 'femme', 'femmes',
      'mujer', 'mujeres', 'abafazi', 'abesifazane', 'umfazi', 'vrou', 'vroue', 'vroulik',
      'vakadzi', 'mukadzi', 'mwanamke', 'wanawake', '女', '女性'
    ];
    for (final token in femaleTokens) {
      if (g.contains(token)) return true;
    }
    return false;
  }

  static bool isMaleGender(String? raw) {
    if (raw == null || raw.trim().isEmpty) return false;
    if (isFemaleGender(raw)) return false;
    final g = raw.toLowerCase().trim();
    if (g.contains('👨') || g.contains('👦') || g.contains('👱‍♂️') || g.contains('👴')) return true;
    final maleTokens = [
      'homem', 'homens', 'male', 'masculino', 'homme', 'hommes', 'hombre', 'hombres',
      'amadoda', 'abesilisa', 'indoda', 'manlik', 'mans', 'varume', 'murume',
      'mwanaume', 'wanaume', '男', '男性'
    ];
    for (final token in maleTokens) {
      if (g.contains(token)) return true;
    }
    final words = g.split(RegExp(r'[^a-zA-Z0-9]+'));
    if (words.contains('man') || words.contains('men') || words.contains('male')) {
      return true;
    }
    if (g.contains('man') || g.contains('men')) {
      return true;
    }
    return false;
  }
}
