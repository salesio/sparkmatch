// ignore_for_file: prefer_initializing_formals
import 'dart:async';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../../../core/providers/notification_provider.dart';
import '../../../../core/services/analytics_service.dart';
import '../../../../core/services/notification_service.dart';
import '../../../../core/services/remote_config_service.dart';
import '../../domain/models/swipe_card_model.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../../match/domain/models/match_model.dart';
import '../../data/repositories/discovery_repository_impl.dart';

class UserSearchPreferences {
  final bool isGlobalMode;
  final String? targetCountry;
  final String? targetCity;
  final double distanceKm;
  final int minAge;
  final int maxAge;
  final String? lookingForGender;
  final Set<String> selectedHobbies;
  final String? selectedIntention;
  final bool verifiedOnly;
  final bool onlineOnly;

  const UserSearchPreferences({
    this.isGlobalMode = true,
    this.targetCountry,
    this.targetCity,
    this.distanceKm = 100.0,
    this.minAge = 18,
    this.maxAge = 65,
    this.lookingForGender,
    this.selectedHobbies = const {},
    this.selectedIntention,
    this.verifiedOnly = false,
    this.onlineOnly = false,
  });

  UserSearchPreferences copyWith({
    bool? isGlobalMode,
    String? targetCountry,
    String? targetCity,
    double? distanceKm,
    int? minAge,
    int? maxAge,
    String? lookingForGender,
    Set<String>? selectedHobbies,
    String? selectedIntention,
    bool? verifiedOnly,
    bool? onlineOnly,
  }) {
    return UserSearchPreferences(
      isGlobalMode: isGlobalMode ?? this.isGlobalMode,
      targetCountry: targetCountry ?? this.targetCountry,
      targetCity: targetCity ?? this.targetCity,
      distanceKm: distanceKm ?? this.distanceKm,
      minAge: minAge ?? this.minAge,
      maxAge: maxAge ?? this.maxAge,
      lookingForGender: lookingForGender ?? this.lookingForGender,
      selectedHobbies: selectedHobbies ?? this.selectedHobbies,
      selectedIntention: selectedIntention ?? this.selectedIntention,
      verifiedOnly: verifiedOnly ?? this.verifiedOnly,
      onlineOnly: onlineOnly ?? this.onlineOnly,
    );
  }
}

final userPreferencesProvider = StateProvider<UserSearchPreferences>((ref) {
  return const UserSearchPreferences(
    isGlobalMode: true,
    distanceKm: 100.0,
    minAge: 18,
    maxAge: 65,
  );
});

final discoveryRepositoryProvider = Provider<DiscoveryRepository>((ref) {
  return DiscoveryRepositoryImpl();
});

final discoveryControllerProvider =
    StateNotifierProvider<DiscoveryController, DiscoveryState>((ref) {
  final repo = ref.watch(discoveryRepositoryProvider);
  final profileRepo = ref.watch(profileRepositoryProvider);
  final notificationService = ref.watch(notificationServiceProvider);
  final analytics = ref.watch(analyticsServiceProvider);
  final remoteConfig = ref.watch(remoteConfigServiceProvider);
  return DiscoveryController(repo, profileRepo,
      notificationService: notificationService,
      analytics: analytics,
      remoteConfig: remoteConfig);
});

class DiscoveryState {
  final List<SwipeCardModel> cards;
  final SwipeCardModel? lastSwipedCard;
  final MatchModel? activeMatchOverlay;
  final List<String> blockedUserIds;
  final int swipesTodayCount;
  final int freeSwipeDailyLimit;
  final bool isPremiumSubscriber;
  final bool showSwipeLimitReachedDialog;
  final bool isLoading;
  final String selectedCategory;

  const DiscoveryState({
    this.cards = const [],
    this.lastSwipedCard,
    this.activeMatchOverlay,
    this.blockedUserIds = const [],
    this.swipesTodayCount = 0,
    this.freeSwipeDailyLimit = 15,
    this.isPremiumSubscriber = false,
    this.showSwipeLimitReachedDialog = false,
    this.isLoading = false,
    this.selectedCategory = 'all',
  });

  List<SwipeCardModel> getFilteredCards(UserProfile currentUser, {UserSearchPreferences? prefs}) {
    if (cards.isEmpty) return const [];

    var filtered = cards;

    // 1. Age Filter
    if (prefs != null) {
      filtered = filtered.where((c) => c.profile.age >= prefs.minAge && c.profile.age <= prefs.maxAge).toList();
    }

    // 2. Location / Country / City Filter
    if (prefs != null && !prefs.isGlobalMode) {
      if (prefs.targetCountry != null &&
          prefs.targetCountry!.isNotEmpty &&
          !prefs.targetCountry!.contains('Worldwide') &&
          !prefs.targetCountry!.contains('Global')) {
        filtered = filtered.where((c) {
          final candCountry = c.profile.country.toLowerCase();
          final target = prefs.targetCountry!.toLowerCase();
          return candCountry.contains(target) || target.contains(candCountry);
        }).toList();
      }

      if (prefs.targetCity != null &&
          prefs.targetCity!.isNotEmpty &&
          !prefs.targetCity!.contains('Any')) {
        filtered = filtered.where((c) {
          final candCity = c.profile.city.toLowerCase();
          final targetCity = prefs.targetCity!.toLowerCase();
          return candCity.contains(targetCity) || targetCity.contains(candCity);
        }).toList();
      }
    }

    // 3. Gender / Looking For Filter
    final rawLookingFor = prefs?.lookingForGender ??
        currentUser.lookingForGender ??
        (UserProfile.isMaleGender(currentUser.gender)
            ? 'Women'
            : (UserProfile.isFemaleGender(currentUser.gender) ? 'Men' : 'Everyone'));

    final isLookingForFemale = UserProfile.isFemaleGender(rawLookingFor);
    final isLookingForMale = UserProfile.isMaleGender(rawLookingFor);

    if (isLookingForFemale) {
      filtered = filtered.where((c) => UserProfile.isFemaleGender(c.profile.gender)).toList();
    } else if (isLookingForMale) {
      filtered = filtered.where((c) => UserProfile.isMaleGender(c.profile.gender)).toList();
    }

    // 4. Verified Only Filter
    if (prefs != null && prefs.verifiedOnly) {
      filtered = filtered.where((c) => c.profile.isVerified).toList();
    }

    // 5. Online Only Filter
    if (prefs != null && prefs.onlineOnly) {
      filtered = filtered.where((c) => c.profile.isOnline).toList();
    }

    // 6. Selected Intention Filter
    if (prefs != null && prefs.selectedIntention != null && prefs.selectedIntention!.isNotEmpty) {
      filtered = filtered.where((c) => c.profile.intention == prefs.selectedIntention).toList();
    }

    // 7. Selected Hobbies / Passions Filter
    if (prefs != null && prefs.selectedHobbies.isNotEmpty) {
      filtered = filtered.where((c) {
        final intersection = c.profile.likes.toSet().intersection(prefs.selectedHobbies);
        return intersection.isNotEmpty;
      }).toList();
    }

    // Category Tabs Filter
    if (selectedCategory == 'goals') {
      final categoryFiltered = filtered.where((c) => c.profile.intention == currentUser.intention).toList();
      return categoryFiltered.isNotEmpty ? categoryFiltered : filtered;
    } else if (selectedCategory == 'interests') {
      final categoryFiltered = filtered.where((c) {
        final shared = c.profile.likes.toSet().intersection(currentUser.likes.toSet());
        return shared.isNotEmpty;
      }).toList();
      return categoryFiltered.isNotEmpty ? categoryFiltered : filtered;
    } else if (selectedCategory == 'community') {
      final categoryFiltered = filtered.where((c) => c.profile.country == currentUser.country).toList();
      return categoryFiltered.isNotEmpty ? categoryFiltered : filtered;
    }

    return filtered;
  }

  DiscoveryState copyWith({
    List<SwipeCardModel>? cards,
    SwipeCardModel? lastSwipedCard,
    MatchModel? activeMatchOverlay,
    bool clearMatchOverlay = false,
    List<String>? blockedUserIds,
    int? swipesTodayCount,
    int? freeSwipeDailyLimit,
    bool? isPremiumSubscriber,
    bool? showSwipeLimitReachedDialog,
    bool? isLoading,
    String? selectedCategory,
  }) {
    return DiscoveryState(
      cards: cards ?? this.cards,
      lastSwipedCard: lastSwipedCard ?? this.lastSwipedCard,
      activeMatchOverlay: clearMatchOverlay ? null : (activeMatchOverlay ?? this.activeMatchOverlay),
      blockedUserIds: blockedUserIds ?? this.blockedUserIds,
      swipesTodayCount: swipesTodayCount ?? this.swipesTodayCount,
      freeSwipeDailyLimit: freeSwipeDailyLimit ?? this.freeSwipeDailyLimit,
      isPremiumSubscriber: isPremiumSubscriber ?? this.isPremiumSubscriber,
      showSwipeLimitReachedDialog: showSwipeLimitReachedDialog ?? this.showSwipeLimitReachedDialog,
      isLoading: isLoading ?? this.isLoading,
      selectedCategory: selectedCategory ?? this.selectedCategory,
    );
  }
}

class DiscoveryController extends StateNotifier<DiscoveryState> {
  final DiscoveryRepository _discoveryRepository;
  final ProfileRepository _profileRepository;
  final NotificationService? _notificationService;
  final AnalyticsService? _analytics;
  final RemoteConfigService? _remoteConfig;

  DiscoveryController(
    this._discoveryRepository,
    this._profileRepository, {
    NotificationService? notificationService,
    AnalyticsService? analytics,
    RemoteConfigService? remoteConfig,
  })  : _notificationService = notificationService,
        _analytics = analytics,
        _remoteConfig = remoteConfig,
        super(const DiscoveryState(isLoading: true)) {
    loadDeck();
  }

  int _effectiveFreeLimit(UserProfile user) {
    if (user.isProActive) return 1 << 30;
    final rc = _remoteConfig;
    if (user.isInGracePeriod) return rc?.graceSwipesDaily ?? 25;
    return rc?.freeSwipesDaily ?? 15;
  }

  Future<void> _maybeGrantFirstMatchTrial(UserProfile currentUser) async {
    if (currentUser.firstMatchTrialUsed || currentUser.isPaidPro) return;
    final hours = _remoteConfig?.triggeredTrialHours ?? 48;
    final updated = currentUser.copyWith(
      firstMatchTrialUsed: true,
      triggeredTrialEndsAt: DateTime.now().add(Duration(hours: hours)),
    );
    try {
      await _profileRepository.updateProfile(updated);
    } catch (_) {}
    await _analytics?.logFirstMatchTrialGranted();
  }

  Future<void> _logSwipeOnce(String direction) async {
    if (state.swipesTodayCount == 0) {
      await _analytics?.logFirstSwipe(direction);
    }
  }

  Future<void> loadDeck() async {
    state = state.copyWith(isLoading: true);

    final currentUser = _profileRepository.currentUser;
    final cards = await _discoveryRepository.fetchEligibleCards(
      currentUser: currentUser,
      blockedUserIds: state.blockedUserIds,
    );

    state = state.copyWith(
      cards: cards,
      isPremiumSubscriber: currentUser.isProActive,
      freeSwipeDailyLimit: _effectiveFreeLimit(currentUser),
      isLoading: false,
    );
  }

  bool _checkSwipeLimitGating() {
    final currentUser = _profileRepository.currentUser;
    if (state.isPremiumSubscriber || currentUser.isProActive) return true;

    if (state.swipesTodayCount >= _effectiveFreeLimit(currentUser)) {
      state = state.copyWith(showSwipeLimitReachedDialog: true);
      return false;
    }
    return true;
  }

  void unlockPremiumSubscription() {
    state = state.copyWith(
      isPremiumSubscriber: true,
      showSwipeLimitReachedDialog: false,
    );
  }

  void dismissLimitDialog() {
    state = state.copyWith(showSwipeLimitReachedDialog: false);
  }

  Future<void> swipeRight() async {
    if (state.cards.isEmpty) return;
    if (!_checkSwipeLimitGating()) return;
    await _logSwipeOnce('right');

    final topCard = state.cards.first;
    final remainingCards = List<SwipeCardModel>.from(state.cards)..removeAt(0);

    final currentUser = _profileRepository.currentUser;
    final match = await _discoveryRepository.submitSwipe(
      currentUser: currentUser,
      card: topCard,
      direction: SwipeDirection.right,
    );

    state = state.copyWith(
      cards: remainingCards,
      lastSwipedCard: topCard.copyWith(swipeDirection: SwipeDirection.right),
      activeMatchOverlay: match,
      swipesTodayCount: state.swipesTodayCount + 1,
    );

    if (match != null) {
      await _analytics?.logFirstMatch();
      await _maybeGrantFirstMatchTrial(currentUser);
      _notificationService?.triggerNewMatchNotification(
        matchUserName: topCard.profile.name,
        matchId: match.id,
        avatarUrl: topCard.profile.photoUrls.isNotEmpty ? topCard.profile.photoUrls.first : null,
        targetUserId: topCard.profile.id,
        gender: topCard.profile.gender,
      );
    } else {
      _maybeTriggerEngagementNotification(topCard);
    }
  }

  Future<void> swipeLeft() async {
    if (state.cards.isEmpty) return;
    if (!_checkSwipeLimitGating()) return;
    await _logSwipeOnce('left');

    final topCard = state.cards.first;
    final remainingCards = List<SwipeCardModel>.from(state.cards)..removeAt(0);

    final currentUser = _profileRepository.currentUser;
    await _discoveryRepository.submitSwipe(
      currentUser: currentUser,
      card: topCard,
      direction: SwipeDirection.left,
    );

    state = state.copyWith(
      cards: remainingCards,
      lastSwipedCard: topCard.copyWith(swipeDirection: SwipeDirection.left),
      swipesTodayCount: state.swipesTodayCount + 1,
    );
    _maybeTriggerEngagementNotification(topCard);
  }

  void _maybeTriggerEngagementNotification(SwipeCardModel card) {
    if (_notificationService == null) return;
    if (state.swipesTodayCount % 3 == 0) {
      _notificationService.triggerIndirectInterestNotification(
        userName: card.profile.name,
        location: card.profile.city.isNotEmpty ? card.profile.city : card.profile.country,
        avatarUrl: card.profile.photoUrls.isNotEmpty ? card.profile.photoUrls.first : null,
        targetUserId: card.profile.id,
        gender: card.profile.gender,
      );
    }
  }

  Future<void> superLike() async {
    if (state.cards.isEmpty) return;
    if (!_checkSwipeLimitGating()) return;
    await _logSwipeOnce('superlike');

    final topCard = state.cards.first;
    final remainingCards = List<SwipeCardModel>.from(state.cards)..removeAt(0);

    final currentUser = _profileRepository.currentUser;
    final match = await _discoveryRepository.submitSwipe(
      currentUser: currentUser,
      card: topCard,
      direction: SwipeDirection.up,
    );

    state = state.copyWith(
      cards: remainingCards,
      lastSwipedCard: topCard.copyWith(swipeDirection: SwipeDirection.up),
      activeMatchOverlay: match,
    );

    if (match != null) {
      await _analytics?.logFirstMatch(isSuperLike: true);
      await _maybeGrantFirstMatchTrial(currentUser);
      _notificationService?.triggerNewMatchNotification(
        matchUserName: topCard.profile.name,
        matchId: match.id,
        avatarUrl: topCard.profile.photoUrls.isNotEmpty ? topCard.profile.photoUrls.first : null,
        targetUserId: topCard.profile.id,
        gender: topCard.profile.gender,
      );
    }
  }

  void blockUser(String userId) {
    final updatedBlocked = [...state.blockedUserIds, userId];
    final updatedCards = state.cards.where((c) => c.profile.id != userId).toList();
    state = state.copyWith(
      blockedUserIds: updatedBlocked,
      cards: updatedCards,
    );
  }

  void undoSwipe() {
    if (state.lastSwipedCard == null) return;
    final restoredCards = [state.lastSwipedCard!, ...state.cards];
    state = state.copyWith(
      cards: restoredCards,
      lastSwipedCard: null,
    );
  }

  void dismissMatchOverlay() {
    state = state.copyWith(clearMatchOverlay: true);
  }

  void selectCategory(String category) {
    state = state.copyWith(selectedCategory: category);
  }

}
