import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/widgets/pulsing_logo_loading.dart';
import '../../../../core/widgets/safe_image.dart';
import '../controllers/discovery_controller.dart';
import '../../domain/models/swipe_card_model.dart';
import '../widgets/profile_card.dart';
import '../widgets/profile_detail_bottom_sheet.dart';
import '../widgets/swipe_action_buttons.dart';
import '../widgets/gesture_tutorial_overlay.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../../match/presentation/widgets/match_overlay.dart';
import '../../../notifications/data/repositories/notification_repository.dart';
import '../../../../core/services/ad_gate_service.dart';
import '../../../../core/localization/app_language_provider.dart';
import '../widgets/discovery_filter_sheet.dart';

class DiscoveryScreen extends ConsumerStatefulWidget {
  const DiscoveryScreen({super.key});

  @override
  ConsumerState<DiscoveryScreen> createState() => _DiscoveryScreenState();
}

class _DiscoveryScreenState extends ConsumerState<DiscoveryScreen> {
  Offset _dragOffset = Offset.zero;
  bool _isDragging = false;
  bool _showGestureTutorial = false;
  final FocusNode _keyboardFocusNode = FocusNode();

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (mounted) {
        _keyboardFocusNode.requestFocus();
      }
    });
  }

  @override
  void dispose() {
    _keyboardFocusNode.dispose();
    super.dispose();
  }

  void _handleKeyEvent(KeyEvent event) {
    if (event is! KeyDownEvent) return;

    final controller = ref.read(discoveryControllerProvider.notifier);
    final discoveryState = ref.read(discoveryControllerProvider);

    if (event.logicalKey == LogicalKeyboardKey.arrowRight) {
      controller.swipeRight();
    } else if (event.logicalKey == LogicalKeyboardKey.arrowLeft) {
      controller.swipeLeft();
    } else if (event.logicalKey == LogicalKeyboardKey.arrowUp) {
      controller.superLike();
    } else if (event.logicalKey == LogicalKeyboardKey.space ||
        event.logicalKey == LogicalKeyboardKey.keyZ) {
      if (discoveryState.lastSwipedCard != null) {
        controller.undoSwipe();
      }
    }
  }

  void _onPanUpdate(DragUpdateDetails details) {
    setState(() {
      _dragOffset += details.delta;
      _isDragging = true;
    });
  }

  Future<void> _gatedSwipe(Future<void> Function() action) async {
    final currentUser = ref.read(currentUserNotifierProvider);
    final canProceed =
        await ref.read(adGateServiceProvider).checkSwipeAdGate(
              context,
              isProActive: currentUser.isProActive,
              isGracePeriod: currentUser.isInGracePeriod,
            );
    if (!mounted || !canProceed) return;
    await action();
  }

  Future<void> _openProfileDetails(UserProfile profile) async {
    final currentUser = ref.read(currentUserNotifierProvider);
    final canProceed =
        await ref.read(adGateServiceProvider).checkProfileViewAdGate(
              context,
              isProActive: currentUser.isProActive,
              isGracePeriod: currentUser.isInGracePeriod,
            );
    if (!mounted || !canProceed) return;
    ProfileDetailBottomSheet.show(context, profile);
  }

  void _onPanEnd(DragEndDetails details, double screenWidth) {
    final controller = ref.read(discoveryControllerProvider.notifier);
    final threshold = screenWidth * 0.25;

    if (_dragOffset.dx > threshold) {
      _gatedSwipe(controller.swipeRight);
    } else if (_dragOffset.dx < -threshold) {
      _gatedSwipe(controller.swipeLeft);
    }

    setState(() {
      _dragOffset = Offset.zero;
      _isDragging = false;
    });
  }

  void _showLimitReachedDialog(BuildContext context, DiscoveryController controller) {
    showDialog(
      context: context,
      barrierDismissible: false,
      builder: (context) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
        title: const Row(
          children: [
            Icon(Icons.workspace_premium_rounded, color: AppColors.primary, size: 28),
            Gap(10),
            Text('Limite Diário Atingido'),
          ],
        ),
        content: Text(
          'Atingiste o limite diário de ${ref.read(discoveryControllerProvider).freeSwipeDailyLimit} swipes gratuitos. Ativa o SparkMatch Pro para swipes ilimitados via M-Pesa, e-Mola ou cartão!',
        ),
        actions: [
          TextButton(
            onPressed: () {
              controller.dismissLimitDialog();
              Navigator.pop(context);
            },
            child: const Text('Mais Tarde'),
          ),
          ElevatedButton(
            onPressed: () {
              controller.dismissLimitDialog();
              Navigator.pop(context);
              context.push('/premium');
            },
            child: const Text('Ver Planos Pro'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final discoveryState = ref.watch(discoveryControllerProvider);
    final controller = ref.read(discoveryControllerProvider.notifier);
    final currentUser = ref.watch(currentUserNotifierProvider);
    final userPrefs = ref.watch(userPreferencesProvider);
    final screenWidth = MediaQuery.of(context).size.width;
    final isDesktopWeb = screenWidth > 800;

    final unreadNotifs = ref.watch(unreadNotificationsCountProvider).value ?? 0;
    final unreadMatches = ref.watch(unreadMatchesCountProvider).value ?? 0;
    final tr = ref.watch(appTranslationsProvider);

    ref.listen<DiscoveryState>(discoveryControllerProvider, (previous, next) {
      if (next.showSwipeLimitReachedDialog && !(previous?.showSwipeLimitReachedDialog ?? false)) {
        _showLimitReachedDialog(context, controller);
      }
    });

    final scaffoldContent = Scaffold(
      appBar: AppBar(
        automaticallyImplyLeading: false,
        centerTitle: true,
        titleSpacing: 0,
        toolbarHeight: 62,
        leadingWidth: isDesktopWeb ? 0 : (currentUser.isSuperAdmin ? 84 : 48),
        leading: isDesktopWeb
            ? null
            : Row(
                mainAxisSize: MainAxisSize.min,
                children: [
                  IconButton(
                    visualDensity: VisualDensity.compact,
                    icon: const Icon(Icons.settings_rounded, size: 24),
                    tooltip: tr.get('settings_title'),
                    onPressed: () => context.push('/settings'),
                  ),
                  if (currentUser.isSuperAdmin)
                    IconButton(
                      visualDensity: VisualDensity.compact,
                      padding: EdgeInsets.zero,
                      constraints: const BoxConstraints(),
                      icon: const Icon(Icons.admin_panel_settings_rounded, color: AppColors.secondary, size: 22),
                      tooltip: '${tr.get('admin_panel')} 👑',
                      onPressed: () => context.push('/admin'),
                    ),
                ],
              ),
        title: ConstrainedBox(
          constraints: const BoxConstraints(maxHeight: 52, maxWidth: 280),
          child: Image.asset(
            'assets/images/app_logo_horizontal.png',
            height: 48,
            fit: BoxFit.contain,
          ),
        ),
        actions: [
          // Filter Button (Country, Age, Hobbies, Global Mode)
          IconButton(
            visualDensity: VisualDensity.compact,
            padding: const EdgeInsets.symmetric(horizontal: 6),
            tooltip: tr.get('filters_title'),
            icon: Stack(
              clipBehavior: Clip.none,
              children: [
                const Icon(Icons.tune_rounded, color: AppColors.primary, size: 24),
                if (!userPrefs.isGlobalMode || userPrefs.verifiedOnly || userPrefs.selectedHobbies.isNotEmpty)
                  Positioned(
                    right: -1,
                    top: -1,
                    child: Container(
                      width: 8,
                      height: 8,
                      decoration: const BoxDecoration(
                        color: AppColors.secondary,
                        shape: BoxShape.circle,
                      ),
                    ),
                  ),
              ],
            ),
            onPressed: () => DiscoveryFilterSheet.show(context),
          ),
          // Live Notification Center Bell with Unread Badge
          IconButton(
            visualDensity: VisualDensity.compact,
            padding: const EdgeInsets.symmetric(horizontal: 6),
            tooltip: tr.get('notifications'),
            icon: Stack(
              clipBehavior: Clip.none,
              children: [
                const Icon(Icons.notifications_outlined, color: AppColors.primary, size: 24),
                if (unreadNotifs > 0)
                  Positioned(
                    right: -2,
                    top: -2,
                    child: Container(
                      padding: const EdgeInsets.all(3),
                      constraints: const BoxConstraints(minWidth: 14, minHeight: 14),
                      decoration: const BoxDecoration(
                        color: AppColors.primary,
                        shape: BoxShape.circle,
                      ),
                      child: Center(
                        child: Text(
                          unreadNotifs > 9 ? '9+' : '$unreadNotifs',
                          style: const TextStyle(
                            color: Colors.white,
                            fontSize: 8,
                            fontWeight: FontWeight.bold,
                          ),
                        ),
                      ),
                    ),
                  ),
              ],
            ),
            onPressed: () => context.push('/notifications'),
          ),
          if (!isDesktopWeb) ...[
            const Gap(4),
            IconButton(
              visualDensity: VisualDensity.compact,
              padding: const EdgeInsets.symmetric(horizontal: 6),
              tooltip: tr.get('messages'),
              onPressed: () => context.push('/matches'),
              icon: Stack(
                clipBehavior: Clip.none,
                children: [
                  const Icon(Icons.chat_bubble_outline_rounded, size: 24),
                  if (unreadMatches > 0)
                    Positioned(
                      right: -2,
                      top: -2,
                      child: Container(
                        padding: const EdgeInsets.all(3),
                        constraints: const BoxConstraints(minWidth: 14, minHeight: 14),
                        decoration: const BoxDecoration(
                          color: AppColors.primary,
                          shape: BoxShape.circle,
                        ),
                        child: Center(
                          child: Text(
                            '$unreadMatches',
                            style: const TextStyle(color: Colors.white, fontSize: 8, fontWeight: FontWeight.bold),
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ),
            const Gap(6),
            IconButton(
              visualDensity: VisualDensity.compact,
              padding: const EdgeInsets.only(left: 4, right: 12),
              tooltip: tr.get('profile'),
              onPressed: () => context.push('/profile'),
              icon: ClipRRect(
                borderRadius: BorderRadius.circular(14),
                child: SafeImage(
                  url: currentUser.photoUrls.isNotEmpty ? currentUser.photoUrls.first : null,
                  width: 28,
                  height: 28,
                  fallbackName: currentUser.name,
                ),
              ),
            ),
          ],
        ],
      ),
      body: Stack(
        children: [
          Column(
                children: [
                  // Top Trial Banner Status
                  GestureDetector(
                    onTap: () => context.push('/premium'),
                    child: Container(
                      width: double.infinity,
                      margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 4),
                      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
                      decoration: BoxDecoration(
                        color: currentUser.isPaidPro || currentUser.isSuperAdmin
                            ? AppColors.accent.withValues(alpha: 0.12)
                            : ((currentUser.isTrialActive || currentUser.isTriggeredTrialActive)
                                ? AppColors.secondary.withValues(alpha: 0.12)
                                : AppColors.passRed.withValues(alpha: 0.12)),
                        borderRadius: BorderRadius.circular(16),
                        border: Border.all(
                          color: currentUser.isPaidPro || currentUser.isSuperAdmin
                              ? AppColors.accent.withValues(alpha: 0.4)
                              : ((currentUser.isTrialActive || currentUser.isTriggeredTrialActive)
                                  ? AppColors.secondary.withValues(alpha: 0.4)
                                  : AppColors.passRed.withValues(alpha: 0.4)),
                        ),
                      ),
                      child: Row(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          Icon(
                            currentUser.isPaidPro || currentUser.isSuperAdmin
                                ? Icons.stars_rounded
                                : ((currentUser.isTrialActive || currentUser.isTriggeredTrialActive) ? Icons.hourglass_top_rounded : Icons.timer_outlined),
                            size: 18,
                            color: currentUser.isPaidPro || currentUser.isSuperAdmin
                                ? AppColors.accent
                                : ((currentUser.isTrialActive || currentUser.isTriggeredTrialActive) ? AppColors.secondary : AppColors.passRed),
                          ),
                          const Gap(8),
                          Flexible(
                            child: Text(
                              currentUser.isSuperAdmin
                                  ? tr.get('super_admin_banner')
                                  : (currentUser.isPaidPro
                                      ? tr.get('pro_active_banner')
                                      : ((currentUser.isTrialActive || currentUser.isTriggeredTrialActive)
                                          ? tr.get('trial_mode_banner').replaceAll('{days}', '${currentUser.trialDaysRemaining}')
                                          : (currentUser.isInGracePeriod
                                              ? tr.get('grace_mode_banner')
                                              : tr.get('free_mode_banner')))),
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(
                                fontSize: 12,
                                fontWeight: FontWeight.bold,
                                color: currentUser.isPaidPro || currentUser.isSuperAdmin
                                    ? AppColors.accent
                                    : ((currentUser.isTrialActive || currentUser.isTriggeredTrialActive) ? AppColors.secondary : AppColors.passRed),
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),

                  // Bumble Discovery Mode Category Filter Pills
                  SingleChildScrollView(
                    scrollDirection: Axis.horizontal,
                    padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 6),
                    child: Row(
                      children: [
                        _buildCategoryFilterChip(
                          context: context,
                          label: tr.get('cat_recommended'),
                          categoryKey: 'all',
                          isSelected: discoveryState.selectedCategory == 'all',
                          onSelect: () => controller.selectCategory('all'),
                        ),
                        const Gap(8),
                        _buildCategoryFilterChip(
                          context: context,
                          label: tr.get('cat_goals'),
                          categoryKey: 'goals',
                          isSelected: discoveryState.selectedCategory == 'goals',
                          onSelect: () => controller.selectCategory('goals'),
                        ),
                        const Gap(8),
                        _buildCategoryFilterChip(
                          context: context,
                          label: tr.get('cat_interests'),
                          categoryKey: 'interests',
                          isSelected: discoveryState.selectedCategory == 'interests',
                          onSelect: () => controller.selectCategory('interests'),
                        ),
                        const Gap(8),
                        _buildCategoryFilterChip(
                          context: context,
                          label: tr.get('cat_community'),
                          categoryKey: 'community',
                          isSelected: discoveryState.selectedCategory == 'community',
                          onSelect: () => controller.selectCategory('community'),
                        ),
                      ],
                    ),
                  ),

                  // Main Stage Area (Centered card deck layout)
                  Expanded(
                    child: Padding(
                      padding: EdgeInsets.symmetric(
                        horizontal: isDesktopWeb ? 24 : 16,
                        vertical: 4,
                      ),
                      child: () {
                        if (discoveryState.isLoading) {
                          return PulsingLogoLoading(
                            logoSize: 90,
                            message: tr.get('searching_profiles'),
                          );
                        }
                        final activeCards = discoveryState.getFilteredCards(currentUser, prefs: userPrefs);
                        if (activeCards.isEmpty) {
                          return _buildEmptyDeckState(controller, tr);
                        }

                        if (discoveryState.selectedCategory != 'all') {
                          return _buildGridCategoryView(context, activeCards, tr);
                        }

                        return Center(
                          child: Container(
                            constraints: BoxConstraints(
                              maxWidth: isDesktopWeb ? 500 : double.infinity,
                            ),
                            child: Column(
                              children: [
                                Expanded(
                                  child: Stack(
                                    children: [
                                      if (activeCards.length > 1)
                                        Positioned.fill(
                                          child: Transform.scale(
                                            scale: 0.94,
                                            child: Transform.translate(
                                              offset: const Offset(0, 16),
                                              child: Opacity(
                                                opacity: 0.75,
                                                child: ProfileCard(cardModel: activeCards[1]),
                                              ),
                                            ),
                                          ),
                                        ),
                                      Positioned.fill(
                                        child: GestureDetector(
                                          onPanUpdate: _onPanUpdate,
                                          onPanEnd: (details) => _onPanEnd(details, screenWidth),
                                          child: AnimatedContainer(
                                            duration: _isDragging
                                                ? Duration.zero
                                                : const Duration(milliseconds: 250),
                                            curve: Curves.easeOut,
                                            transform: Matrix4.translationValues(
                                                _dragOffset.dx, _dragOffset.dy, 0)
                                              ..rotateZ(_dragOffset.dx / screenWidth * 0.2),
                                            child: ProfileCard(cardModel: activeCards.first),
                                          ),
                                        ),
                                      ),
                                    ],
                                  ),
                                ),
                                const Gap(8),

                                if (isDesktopWeb) ...[
                                  // Desktop Keyboard Hotkey Legend
                                  Row(
                                    mainAxisAlignment: MainAxisAlignment.center,
                                    children: [
                                      const Icon(Icons.keyboard_outlined, size: 14, color: Colors.grey),
                                      const Gap(6),
                                      Text(
                                        tr.get('keys_legend'),
                                        style: const TextStyle(fontSize: 11, color: Colors.grey, fontWeight: FontWeight.w600),
                                      ),
                                    ],
                                  ),
                                  const Gap(8),
                                ],

                                // Swiping Gestures Action Buttons
                                SwipeActionButtons(
                                  canUndo: discoveryState.lastSwipedCard != null,
                                  onUndo: controller.undoSwipe,
                                  onPass: () => _gatedSwipe(controller.swipeLeft),
                                  onSuperLike: () => _gatedSwipe(controller.superLike),
                                  onLike: () => _gatedSwipe(controller.swipeRight),
                                ),
                              ],
                            ),
                          ),
                        );
                      }(),
                    ),
                  ),
                ],
              ),

              // Animated Double-Opt-In "Deu Match!" Overlay
              if (discoveryState.activeMatchOverlay != null)
                MatchOverlay(
                  match: discoveryState.activeMatchOverlay!,
                  currentUser: currentUser,
                  onDismiss: controller.dismissMatchOverlay,
                ),

              // Interactive Gesture Tutorial Overlay for New Users
              if (_showGestureTutorial)
                GestureTutorialOverlay(
                  onDismiss: () {
                    setState(() {
                      _showGestureTutorial = false;
                    });
                  },
                ),
            ],
          ),
        );

    final responsiveBody = ResponsiveLayout(child: scaffoldContent);

    if (isDesktopWeb) {
      return KeyboardListener(
        focusNode: _keyboardFocusNode,
        onKeyEvent: _handleKeyEvent,
        child: responsiveBody,
      );
    }

    return responsiveBody;
  }

  Widget _buildCategoryFilterChip({
    required BuildContext context,
    required String label,
    required String categoryKey,
    required bool isSelected,
    required VoidCallback onSelect,
  }) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;

    return FilterChip(
      label: Text(
        label,
        style: TextStyle(
          color: isSelected ? Colors.white : (isDark ? Colors.white70 : Colors.black87),
          fontWeight: isSelected ? FontWeight.bold : FontWeight.w500,
          fontSize: 12,
        ),
      ),
      selected: isSelected,
      selectedColor: AppColors.primary,
      backgroundColor: isDark ? AppColors.darkSurface : Colors.grey.shade100,
      showCheckmark: false,
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(20),
        side: BorderSide(
          color: isSelected
              ? AppColors.primary
              : (isDark ? Colors.white12 : Colors.grey.shade300),
        ),
      ),
      onSelected: (_) => onSelect(),
    );
  }

  Widget _buildEmptyDeckState(DiscoveryController controller, AppTranslations tr) {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Container(
            padding: const EdgeInsets.all(24),
            decoration: BoxDecoration(
              color: AppColors.primary.withValues(alpha: 0.1),
              shape: BoxShape.circle,
            ),
            child: const Icon(Icons.explore_off_rounded, size: 64, color: AppColors.primary),
          ),
          const Gap(16),
          Text(
            tr.get('no_profiles_found'),
            textAlign: TextAlign.center,
            style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),
          const Gap(8),
          Text(
            tr.get('try_global_mode'),
            textAlign: TextAlign.center,
            style: const TextStyle(color: AppColors.textSecondary),
          ),
          const Gap(24),
          ElevatedButton.icon(
            onPressed: controller.loadDeck,
            style: ElevatedButton.styleFrom(
              backgroundColor: AppColors.primary,
              padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12),
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
            ),
            icon: const Icon(Icons.refresh_rounded, color: Colors.white),
            label: Text(tr.get('refresh_discovery'), style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
          ),
        ],
      ),
    );
  }

  Widget _buildGridCategoryView(BuildContext context, List<SwipeCardModel> activeCards, AppTranslations tr) {
    return GridView.builder(
      padding: const EdgeInsets.only(top: 8, bottom: 20),
      gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
        crossAxisCount: 2,
        childAspectRatio: 0.68,
        crossAxisSpacing: 12,
        mainAxisSpacing: 12,
      ),
      itemCount: activeCards.length,
      itemBuilder: (context, index) {
        final cardModel = activeCards[index];
        final profile = cardModel.profile;
        final mainPhoto = profile.photoUrls.isNotEmpty ? profile.photoUrls.first : null;

        return GestureDetector(
          onTap: () => _openProfileDetails(profile),
          child: Container(
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(20),
              boxShadow: [
                BoxShadow(
                  color: Colors.black.withValues(alpha: 0.08),
                  blurRadius: 10,
                  offset: const Offset(0, 4),
                ),
              ],
            ),
            child: ClipRRect(
              borderRadius: BorderRadius.circular(20),
              child: Stack(
                children: [
                  // Background Profile Image
                  Positioned.fill(
                    child: SafeImage(
                      url: mainPhoto,
                      fit: BoxFit.cover,
                      fallbackName: profile.name,
                    ),
                  ),

                  // Dark Gradient overlay at bottom
                  Positioned.fill(
                    child: Container(
                      decoration: BoxDecoration(
                        gradient: LinearGradient(
                          begin: Alignment.topCenter,
                          end: Alignment.bottomCenter,
                          colors: [
                            Colors.transparent,
                            Colors.black.withValues(alpha: 0.2),
                            Colors.black.withValues(alpha: 0.85),
                          ],
                          stops: const [0.5, 0.75, 1.0],
                        ),
                      ),
                    ),
                  ),

                  // Top Badge (Intention or Compatibility)
                  Positioned(
                    top: 10,
                    left: 10,
                    child: Container(
                      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                      decoration: BoxDecoration(
                        color: Colors.black.withValues(alpha: 0.55),
                        borderRadius: BorderRadius.circular(12),
                        border: Border.all(color: Colors.white24),
                      ),
                      child: Row(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          const Icon(Icons.bolt_rounded, color: AppColors.accent, size: 12),
                          const Gap(3),
                          Text(
                            '${cardModel.compatibilityScore}% Match',
                            style: const TextStyle(color: Colors.white, fontSize: 10, fontWeight: FontWeight.bold),
                          ),
                        ],
                      ),
                    ),
                  ),

                  // Bottom Content
                  Positioned(
                    bottom: 12,
                    left: 12,
                    right: 12,
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Row(
                          children: [
                            Expanded(
                              child: Text(
                                '${profile.name}, ${profile.age}',
                                maxLines: 1,
                                overflow: TextOverflow.ellipsis,
                                style: const TextStyle(
                                  color: Colors.white,
                                  fontSize: 15,
                                  fontWeight: FontWeight.bold,
                                  shadows: [Shadow(color: Colors.black45, blurRadius: 4)],
                                ),
                              ),
                            ),
                            if (profile.isVerified)
                              const Icon(Icons.verified_rounded, color: AppColors.secondary, size: 16),
                          ],
                        ),
                        const Gap(2),
                        Text(
                          '${profile.city}, ${tr.localizeCountry(profile.country)}',
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(
                            color: Colors.white.withValues(alpha: 0.85),
                            fontSize: 11,
                          ),
                        ),
                        const Gap(6),
                        if (profile.intention.isNotEmpty)
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                            decoration: BoxDecoration(
                              color: AppColors.primary.withValues(alpha: 0.85),
                              borderRadius: BorderRadius.circular(10),
                            ),
                            child: Text(
                              tr.localizeIntention(profile.intention),
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: const TextStyle(color: Colors.white, fontSize: 10, fontWeight: FontWeight.w600),
                            ),
                          ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
          ),
        );
      },
    );
  }
}
