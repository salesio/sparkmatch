import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../domain/models/swipe_card_model.dart';
import '../../../../core/localization/app_language_provider.dart';

class DesktopProfileDetailsPanel extends ConsumerWidget {
  final SwipeCardModel cardModel;

  const DesktopProfileDetailsPanel({
    super.key,
    required this.cardModel,
  });

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final tr = ref.watch(appTranslationsProvider);
    final profile = cardModel.profile;

    return Container(
      decoration: BoxDecoration(
        color: isDark ? AppColors.darkSurface : Colors.white,
        borderRadius: BorderRadius.circular(24),
        border: Border.all(
          color: isDark ? Colors.white10 : Colors.grey.shade200,
        ),
      ),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(24),
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // Top Compatibility Score & Flag Header Row
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
                    decoration: BoxDecoration(
                      gradient: AppColors.primaryGradient,
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        const Icon(Icons.bolt_rounded, color: Colors.white, size: 18),
                        const Gap(6),
                        Text(
                          '${cardModel.compatibilityScore}% Match',
                          style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 13),
                        ),
                      ],
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                    decoration: BoxDecoration(
                      color: isDark ? Colors.white10 : Colors.grey.shade100,
                      borderRadius: BorderRadius.circular(16),
                    ),
                    child: Text(
                      '${cardModel.distanceKm.toStringAsFixed(1)} km',
                      style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 12),
                    ),
                  ),
                ],
              ),
              const Gap(20),

              // Name, Age & Verified Badge
              Row(
                children: [
                  Text(
                    '${profile.name}, ${profile.age}',
                    style: theme.textTheme.headlineMedium?.copyWith(
                      fontWeight: FontWeight.bold,
                      letterSpacing: -0.5,
                    ),
                  ),
                  const Gap(8),
                  if (profile.isVerified)
                    const Icon(Icons.verified_rounded, color: Colors.blue, size: 26),
                ],
              ),
              const Gap(6),

              // Location & Country
              Row(
                children: [
                  const Icon(Icons.location_on_rounded, size: 18, color: AppColors.primary),
                  const Gap(6),
                  Text(
                    '${profile.city}, ${tr.localizeCountry(profile.country)}',
                    style: theme.textTheme.titleMedium?.copyWith(
                      color: AppColors.textSecondary,
                    ),
                  ),
                ],
              ),
              const Gap(20),

              // Intention Chip
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
                decoration: BoxDecoration(
                  color: AppColors.secondary.withValues(alpha: 0.15),
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: AppColors.secondary.withValues(alpha: 0.4)),
                ),
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    const Icon(Icons.favorite_rounded, color: AppColors.secondary, size: 16),
                    const Gap(8),
                    Text(
                      tr.localizeIntention(profile.intention),
                      style: const TextStyle(
                        color: AppColors.secondary,
                        fontWeight: FontWeight.bold,
                        fontSize: 13,
                      ),
                    ),
                  ],
                ),
              ),
              const Gap(24),

              // Bio Section Card
              Text(
                tr.get('about_me'),
                style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold),
              ),
              const Gap(10),
              Container(
                width: double.infinity,
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(
                  color: isDark ? const Color(0xFF1E1E2C) : const Color(0xFFF8F9FC),
                  borderRadius: BorderRadius.circular(18),
                  border: Border.all(
                    color: isDark ? Colors.white10 : Colors.grey.shade200,
                  ),
                ),
                child: Text(
                  profile.bio.isNotEmpty ? tr.localizeBio(profile.bio) : '${profile.city}, ${tr.localizeCountry(profile.country)}',
                  style: theme.textTheme.bodyMedium?.copyWith(height: 1.5),
                ),
              ),
              const Gap(24),

              // Lifestyle Tags Section (Likes & Dislikes)
              if (profile.likes.isNotEmpty) ...[
                Text(
                  '${tr.get('interests_hobbies')} ✨',
                  style: theme.textTheme.titleSmall?.copyWith(fontWeight: FontWeight.bold, color: AppColors.accent),
                ),
                const Gap(8),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: profile.likes.map((like) {
                    return Container(
                      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                      decoration: BoxDecoration(
                        color: AppColors.accent.withValues(alpha: 0.12),
                        borderRadius: BorderRadius.circular(16),
                        border: Border.all(color: AppColors.accent.withValues(alpha: 0.3)),
                      ),
                      child: Text(
                        tr.localizeTag(like),
                        style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: AppColors.accent),
                      ),
                    );
                  }).toList(),
                ),
                const Gap(20),
              ],

              if (profile.dislikes.isNotEmpty) ...[
                Text(
                  '${tr.get('not_for_me')} 🚫',
                  style: theme.textTheme.titleSmall?.copyWith(fontWeight: FontWeight.bold, color: AppColors.passRed),
                ),
                const Gap(8),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: profile.dislikes.map((dislike) {
                    return Container(
                      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                      decoration: BoxDecoration(
                        color: AppColors.passRed.withValues(alpha: 0.12),
                        borderRadius: BorderRadius.circular(16),
                        border: Border.all(color: AppColors.passRed.withValues(alpha: 0.3)),
                      ),
                      child: Text(
                        tr.localizeTag(dislike),
                        style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: AppColors.passRed),
                      ),
                    );
                  }).toList(),
                ),
                const Gap(24),
              ],

              // High-Res Photos Gallery Grid
              Text(
                '${tr.get('photos_title')} (${profile.photoUrls.length}) 📸',
                style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold),
              ),
              const Gap(12),
              GridView.builder(
                shrinkWrap: true,
                physics: const NeverScrollableScrollPhysics(),
                gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                  crossAxisCount: 2,
                  crossAxisSpacing: 12,
                  mainAxisSpacing: 12,
                  childAspectRatio: 0.85,
                ),
                itemCount: profile.photoUrls.length,
                itemBuilder: (context, index) {
                  return ClipRRect(
                    borderRadius: BorderRadius.circular(16),
                    child: SafeImage(
                      url: profile.photoUrls[index],
                      fit: BoxFit.cover,
                      fallbackName: profile.name,
                    ),
                  );
                },
              ),
            ],
          ),
        ),
      ),
    );
  }
}
