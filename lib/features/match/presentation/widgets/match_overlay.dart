import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../domain/models/match_model.dart';
import '../../../profile/domain/models/user_profile.dart';

class MatchOverlay extends StatelessWidget {
  final MatchModel match;
  final UserProfile currentUser;
  final VoidCallback onDismiss;

  const MatchOverlay({
    super.key,
    required this.match,
    required this.currentUser,
    required this.onDismiss,
  });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.transparent,
      body: Container(
        width: double.infinity,
        height: double.infinity,
        decoration: BoxDecoration(
          gradient: LinearGradient(
            colors: [
              AppColors.primary.withValues(alpha: 0.95),
              AppColors.secondary.withValues(alpha: 0.95),
              const Color(0xFF1E1E2D).withValues(alpha: 0.98),
            ],
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
          ),
        ),
        child: SafeArea(
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 24),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                const Spacer(),

                // App Logo Badge
                Image.asset(
                  'assets/images/app_logo.png',
                  height: 100,
                  fit: BoxFit.contain,
                ).animate().scale(duration: 400.ms, curve: Curves.elasticOut),

                const Gap(12),

                // "Deu Match!" Title Header
                ShaderMask(
                  shaderCallback: (bounds) => const LinearGradient(
                    colors: [Colors.white, Color(0xFFFFD1DC)],
                  ).createShader(bounds),
                  child: const Text(
                    'Deu Match!',
                    style: TextStyle(
                      fontSize: 46,
                      fontWeight: FontWeight.w900,
                      color: Colors.white,
                      letterSpacing: -1,
                    ),
                  ),
                )
                    .animate()
                    .scale(duration: 500.ms, curve: Curves.elasticOut)
                    .fadeIn(duration: 400.ms),

                const Gap(8),
                Text(
                  'Tu e a pessoa ${match.otherUser.name} gostaram um do outro.',
                  textAlign: TextAlign.center,
                  style: const TextStyle(fontSize: 16, color: Colors.white70),
                ).animate().fadeIn(delay: 200.ms),
                const Gap(40),

                // Overlapping Avatars Container
                SizedBox(
                  height: 120,
                  width: 220,
                  child: Stack(
                    alignment: Alignment.center,
                    children: [
                      // Current User Avatar
                      Positioned(
                        left: 20,
                        child: Container(
                          width: 110,
                          height: 110,
                          decoration: BoxDecoration(
                            shape: BoxShape.circle,
                            border: Border.all(color: AppColors.primary, width: 4),
                            boxShadow: [
                              BoxShadow(
                                color: Colors.black.withValues(alpha: 0.3),
                                blurRadius: 16,
                              ),
                            ],
                          ),
                          child: SafeImage(
                            url: currentUser.photoUrls.isNotEmpty ? currentUser.photoUrls.first : null,
                            width: 102,
                            height: 102,
                            borderRadius: BorderRadius.circular(51),
                            fallbackName: currentUser.name,
                          ),
                        ),
                      ).animate().slideX(begin: -0.5, duration: 600.ms, curve: Curves.easeOutBack),

                      // Match User Avatar
                      Positioned(
                        right: 20,
                        child: Container(
                          width: 110,
                          height: 110,
                          decoration: BoxDecoration(
                            shape: BoxShape.circle,
                            border: Border.all(color: AppColors.accent, width: 4),
                            boxShadow: [
                              BoxShadow(
                                color: Colors.black.withValues(alpha: 0.3),
                                blurRadius: 16,
                              ),
                            ],
                          ),
                          child: SafeImage(
                            url: match.otherUser.photoUrls.isNotEmpty ? match.otherUser.photoUrls.first : null,
                            width: 102,
                            height: 102,
                            borderRadius: BorderRadius.circular(51),
                            fallbackName: match.otherUser.name,
                          ),
                        ),
                      ).animate().slideX(begin: 0.5, duration: 600.ms, curve: Curves.easeOutBack),

                      // Heart Icon Badge in Center
                      Container(
                        padding: const EdgeInsets.all(12),
                        decoration: const BoxDecoration(
                          color: AppColors.primary,
                          shape: BoxShape.circle,
                          boxShadow: [
                            BoxShadow(color: Colors.black26, blurRadius: 10),
                          ],
                        ),
                        child: const Icon(Icons.favorite, color: Colors.white, size: 28),
                      ).animate().scale(delay: 400.ms, duration: 400.ms, curve: Curves.elasticOut),
                    ],
                  ),
                ),

                const Spacer(),

                // Action Buttons
                SizedBox(
                  width: double.infinity,
                  height: 56,
                  child: ElevatedButton.icon(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: Colors.white,
                      foregroundColor: AppColors.primary,
                      elevation: 6,
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(30),
                      ),
                    ),
                    onPressed: () {
                      onDismiss();
                      context.push('/chat/${match.id}');
                    },
                    icon: const Icon(Icons.chat_bubble_rounded, color: AppColors.primary),
                    label: const Text(
                      'Enviar Mensagem',
                      style: TextStyle(
                        fontSize: 17,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ),
                ).animate().fadeIn(delay: 600.ms).slideY(begin: 0.2),

                const Gap(14),

                SizedBox(
                  width: double.infinity,
                  height: 56,
                  child: OutlinedButton(
                    style: OutlinedButton.styleFrom(
                      side: const BorderSide(color: Colors.white, width: 2),
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(30),
                      ),
                    ),
                    onPressed: onDismiss,
                    child: const Text(
                      'Continuar a Explorar',
                      style: TextStyle(
                        fontSize: 16,
                        color: Colors.white,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                  ),
                ).animate().fadeIn(delay: 700.ms).slideY(begin: 0.2),

                const Gap(32),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
