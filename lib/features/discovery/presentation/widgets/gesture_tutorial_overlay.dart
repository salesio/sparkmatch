import 'dart:ui' show ImageFilter;
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/localization/app_language_provider.dart';

class GestureTutorialOverlay extends ConsumerStatefulWidget {
  final VoidCallback onDismiss;

  const GestureTutorialOverlay({
    super.key,
    required this.onDismiss,
  });

  @override
  ConsumerState<GestureTutorialOverlay> createState() => _GestureTutorialOverlayState();
}

class _GestureTutorialOverlayState extends ConsumerState<GestureTutorialOverlay> {
  final PageController _pageController = PageController();
  int _currentPage = 0;

  @override
  void dispose() {
    _pageController.dispose();
    super.dispose();
  }

  void _nextPage(int totalSteps) {
    if (_currentPage < totalSteps - 1) {
      _pageController.nextPage(
        duration: const Duration(milliseconds: 350),
        curve: Curves.easeInOut,
      );
    } else {
      widget.onDismiss();
    }
  }

  @override
  Widget build(BuildContext context) {
    final tr = ref.watch(appTranslationsProvider);

    final tutorialSteps = [
      {
        'title': tr.get('swipe_right_title'),
        'subtitle': tr.get('swipe_right_desc'),
        'icon': Icons.favorite_rounded,
        'color': const Color(0xFFE91E63),
        'badge': tr.get('tutorial_badge_like'),
      },
      {
        'title': tr.get('swipe_left_title'),
        'subtitle': tr.get('swipe_left_desc'),
        'icon': Icons.close_rounded,
        'color': const Color(0xFF9E9E9E),
        'badge': tr.get('tutorial_badge_pass'),
      },
      {
        'title': tr.get('swipe_up_title'),
        'subtitle': tr.get('swipe_up_desc'),
        'icon': Icons.arrow_upward_rounded,
        'color': const Color(0xFF0095F6),
        'badge': tr.get('tutorial_badge_view_profile'),
      },
      {
        'title': tr.get('chat_connect_title'),
        'subtitle': tr.get('chat_connect_desc'),
        'icon': Icons.chat_bubble_rounded,
        'color': AppColors.primary,
        'badge': tr.get('tutorial_badge_direct_chat'),
      },
    ];

    return Scaffold(
      backgroundColor: Colors.transparent,
      body: Stack(
        children: [
          // Washed-out blurred backdrop
          Positioned.fill(
            child: BackdropFilter(
              filter: ImageFilter.blur(sigmaX: 6, sigmaY: 6),
              child: Container(
                color: Colors.black.withValues(alpha: 0.78),
              ),
            ),
          ),

          // Main Interactive Tutorial Content
          SafeArea(
            child: Column(
              children: [
                // Top Header Row with Skip Button
                Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 12),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                        decoration: BoxDecoration(
                          color: Colors.white.withValues(alpha: 0.15),
                          borderRadius: BorderRadius.circular(20),
                        ),
                        child: Row(
                          children: [
                            const Icon(Icons.touch_app_rounded, color: AppColors.primary, size: 16),
                            const Gap(6),
                            Text(
                              '${tr.get('gesture_guide')} • ${tr.get('step')} ${_currentPage + 1} / ${tutorialSteps.length}',
                              style: const TextStyle(
                                color: Colors.white,
                                fontSize: 12,
                                fontWeight: FontWeight.bold,
                              ),
                            ),
                          ],
                        ),
                      ),
                      TextButton(
                        onPressed: widget.onDismiss,
                        child: Text(
                          tr.get('skip_btn'),
                          style: const TextStyle(
                            color: Colors.white70,
                            fontSize: 14,
                            fontWeight: FontWeight.w600,
                          ),
                        ),
                      ),
                    ],
                  ),
                ),

                // PageView for Animated Tutorial Steps
                Expanded(
                  child: PageView.builder(
                    controller: _pageController,
                    onPageChanged: (index) => setState(() => _currentPage = index),
                    itemCount: tutorialSteps.length,
                    itemBuilder: (context, index) {
                      final item = tutorialSteps[index];
                      return _buildStepCard(
                        icon: item['icon'] as IconData,
                        color: item['color'] as Color,
                        title: item['title'] as String,
                        subtitle: item['subtitle'] as String,
                        badge: item['badge'] as String,
                      );
                    },
                  ),
                ),

                // Bottom Navigation Control Row
                Padding(
                  padding: const EdgeInsets.fromLTRB(24, 8, 24, 24),
                  child: Column(
                    children: [
                      // Step Indicator Dots
                      Row(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: List.generate(
                          tutorialSteps.length,
                          (idx) => AnimatedContainer(
                            duration: const Duration(milliseconds: 300),
                            margin: const EdgeInsets.symmetric(horizontal: 4),
                            width: idx == _currentPage ? 28 : 8,
                            height: 8,
                            decoration: BoxDecoration(
                              color: idx == _currentPage
                                  ? AppColors.primary
                                  : Colors.white.withValues(alpha: 0.3),
                              borderRadius: BorderRadius.circular(4),
                            ),
                          ),
                        ),
                      ),
                      const Gap(20),

                      // Next / Finish Action Button
                      SizedBox(
                        width: double.infinity,
                        height: 52,
                        child: ElevatedButton(
                          style: ElevatedButton.styleFrom(
                            backgroundColor: AppColors.primary,
                            foregroundColor: Colors.white,
                            shape: RoundedRectangleBorder(
                              borderRadius: BorderRadius.circular(26),
                            ),
                            elevation: 4,
                          ),
                          onPressed: () => _nextPage(tutorialSteps.length),
                          child: Text(
                            _currentPage == tutorialSteps.length - 1
                                ? tr.get('got_it_btn')
                                : tr.get('next_btn'),
                            style: const TextStyle(
                              fontSize: 16,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildStepCard({
    required IconData icon,
    required Color color,
    required String title,
    required String subtitle,
    required String badge,
  }) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12),
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Container(
            width: 240,
            height: 240,
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(
              color: Colors.white.withValues(alpha: 0.08),
              borderRadius: BorderRadius.circular(32),
              border: Border.all(
                color: color.withValues(alpha: 0.5),
                width: 2,
              ),
              boxShadow: [
                BoxShadow(
                  color: color.withValues(alpha: 0.2),
                  blurRadius: 24,
                  spreadRadius: 4,
                ),
              ],
            ),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Container(
                  padding: const EdgeInsets.all(20),
                  decoration: BoxDecoration(
                    color: color.withValues(alpha: 0.2),
                    shape: BoxShape.circle,
                    border: Border.all(color: color, width: 2.5),
                  ),
                  child: Icon(icon, size: 52, color: Colors.white),
                ),
                const Gap(14),
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                  decoration: BoxDecoration(
                    color: color,
                    borderRadius: BorderRadius.circular(16),
                  ),
                  child: Text(
                    badge,
                    style: const TextStyle(
                      color: Colors.white,
                      fontSize: 12,
                      fontWeight: FontWeight.w900,
                      letterSpacing: 1.0,
                    ),
                  ),
                ),
              ],
            ),
          ),
          const Gap(32),
          Text(
            title,
            textAlign: TextAlign.center,
            style: const TextStyle(
              color: Colors.white,
              fontSize: 24,
              fontWeight: FontWeight.w900,
              letterSpacing: -0.5,
            ),
          ),
          const Gap(12),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16),
            child: Text(
              subtitle,
              textAlign: TextAlign.center,
              style: const TextStyle(
                color: Colors.white70,
                fontSize: 15,
                height: 1.45,
                fontWeight: FontWeight.w500,
              ),
            ),
          ),
        ],
      ),
    );
  }
}
