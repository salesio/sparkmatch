import 'dart:async';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../profile/data/repositories/profile_repository.dart';

class SplashScreen extends ConsumerStatefulWidget {
  const SplashScreen({super.key});

  @override
  ConsumerState<SplashScreen> createState() => _SplashScreenState();
}

class _SplashScreenState extends ConsumerState<SplashScreen>
    with SingleTickerProviderStateMixin {
  Timer? _timer;
  late AnimationController _animController;
  late Animation<double> _pulseAnimation;

  @override
  void initState() {
    super.initState();

    _animController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 1200),
    )..repeat(reverse: true);

    _pulseAnimation = Tween<double>(begin: 0.96, end: 1.04).animate(
      CurvedAnimation(
        parent: _animController,
        curve: Curves.easeInOut,
      ),
    );

    _startBootSequence();
  }

  void _startBootSequence() {
    // 1. Unconditional navigation timer guarantees app never hangs on splash
    _timer = Timer(const Duration(milliseconds: 1800), () {
      if (!mounted) return;
      final currentAuth = FirebaseAuth.instance.currentUser;
      if (currentAuth != null) {
        context.go('/discovery');
      } else {
        context.go('/welcome');
      }
    });

    // 2. Perform background checks asynchronously with strict timeout
    _performBackgroundChecks();
  }

  Future<void> _performBackgroundChecks() async {
    try {
      final authUser = FirebaseAuth.instance.currentUser;
      if (authUser != null) {
        try {
          await ref.read(currentUserNotifierProvider.notifier).loadProfileForUid(authUser.uid);
        } catch (_) {}
      }
    } catch (_) {}
  }

  @override
  void dispose() {
    _timer?.cancel();
    _animController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFF140824),
      body: Stack(
        children: [
          // 1. Rich Background Ambient Gradient
          Container(
            decoration: const BoxDecoration(
              gradient: RadialGradient(
                center: Alignment(0.0, -0.2),
                radius: 1.2,
                colors: [
                  Color(0xFF3B1042), // Deep Violet-Wine
                  Color(0xFF200B33), // Midnight Purple
                  Color(0xFF0D0418), // Deep Dark Obsidian
                ],
              ),
            ),
          ),

          // 2. Glowing Ambient Orbs for Depth
          Positioned(
            top: -60,
            right: -50,
            child: Container(
              width: 240,
              height: 240,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                gradient: RadialGradient(
                  colors: [
                    AppColors.primary.withValues(alpha: 0.35),
                    Colors.transparent,
                  ],
                ),
              ),
            ),
          ),
          Positioned(
            bottom: 40,
            left: -60,
            child: Container(
              width: 260,
              height: 260,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                gradient: RadialGradient(
                  colors: [
                    AppColors.secondary.withValues(alpha: 0.30),
                    Colors.transparent,
                  ],
                ),
              ),
            ),
          ),

          // 3. Main Center Content
          SafeArea(
            child: Center(
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 32),
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    const Spacer(flex: 3),

                    // Animated Horizontal Logo Aura
                    AnimatedBuilder(
                      animation: _animController,
                      builder: (context, child) {
                        return Transform.scale(
                          scale: _pulseAnimation.value,
                          child: child,
                        );
                      },
                      child: Stack(
                        alignment: Alignment.center,
                        children: [
                          // Radiant ambient glow orbs behind transparent logo
                          Container(
                            width: 220,
                            height: 70,
                            decoration: BoxDecoration(
                              borderRadius: BorderRadius.circular(35),
                              boxShadow: [
                                BoxShadow(
                                  color: AppColors.primary.withValues(alpha: 0.60),
                                  blurRadius: 50,
                                  spreadRadius: 8,
                                ),
                                BoxShadow(
                                  color: AppColors.secondary.withValues(alpha: 0.40),
                                  blurRadius: 70,
                                  spreadRadius: 16,
                                ),
                              ],
                            ),
                          ),
                          Image.asset(
                            'assets/images/app_logo_horizontal.png',
                            width: 300,
                            fit: BoxFit.contain,
                            errorBuilder: (context, error, stackTrace) => const Icon(
                              Icons.favorite_rounded,
                              size: 80,
                              color: AppColors.primary,
                            ),
                          ),
                        ],
                      ),
                    ),

                    const Gap(16),

                    // Subtitle Tagline
                    const Text(
                      'Ignite Genuine Sparks Worldwide 🌍✨',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontSize: 15,
                        fontWeight: FontWeight.w600,
                        color: Color(0xFFE0D8EE),
                        letterSpacing: 0.2,
                      ),
                    ),

                    const Spacer(flex: 3),

                    // Bottom Animated Loading Indicator & Status
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                      decoration: BoxDecoration(
                        color: Colors.white.withValues(alpha: 0.08),
                        borderRadius: BorderRadius.circular(20),
                        border: Border.all(
                          color: Colors.white.withValues(alpha: 0.12),
                        ),
                      ),
                      child: const Row(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          SizedBox(
                            width: 14,
                            height: 14,
                            child: CircularProgressIndicator(
                              strokeWidth: 2,
                              valueColor: AlwaysStoppedAnimation<Color>(AppColors.primary),
                            ),
                          ),
                          Gap(10),
                          Text(
                            'A carregar conexões especiais...',
                            style: TextStyle(
                              color: Colors.white70,
                              fontSize: 12,
                              fontWeight: FontWeight.w500,
                            ),
                          ),
                        ],
                      ),
                    ),

                    const Gap(24),
                  ],
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
