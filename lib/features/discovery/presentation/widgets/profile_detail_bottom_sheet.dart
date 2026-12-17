import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../../../core/localization/app_language_provider.dart';

class ProfileDetailBottomSheet extends ConsumerWidget {
  final UserProfile profile;
  final VoidCallback? onLike;
  final VoidCallback? onPass;

  const ProfileDetailBottomSheet({
    super.key,
    required this.profile,
    this.onLike,
    this.onPass,
  });

  static void show(BuildContext context, UserProfile profile, {VoidCallback? onLike, VoidCallback? onPass}) {
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (ctx) => ProfileDetailBottomSheet(
        profile: profile,
        onLike: onLike,
        onPass: onPass,
      ),
    );
  }

  Future<void> _startDirectChat(BuildContext context) async {
    final current = FirebaseAuth.instance.currentUser;
    final currentUid = current?.uid ?? 'user_current';
    final targetUid = profile.id;

    final firestore = FirebaseFirestore.instance;
    String matchId = '';

    try {
      final query = await firestore
          .collection('matches')
          .where('userIds', arrayContains: currentUid)
          .get();

      for (var doc in query.docs) {
        final userIds = List<String>.from(doc.data()['userIds'] ?? []);
        if (userIds.contains(targetUid)) {
          matchId = doc.id;
          break;
        }
      }

      if (matchId.isEmpty) {
        final newDoc = firestore.collection('matches').doc();
        matchId = newDoc.id;
        await newDoc.set({
          'userIds': [currentUid, targetUid],
          'otherUserName': profile.name,
          'otherUserPhoto': profile.photoUrls.isNotEmpty ? profile.photoUrls.first : '',
          'matchedAt': FieldValue.serverTimestamp(),
          'lastMessage': 'Conversa iniciada',
          'lastMessageAt': FieldValue.serverTimestamp(),
          'hasUnread': false,
        });
      }

      if (context.mounted) {
        Navigator.pop(context);
        context.push('/chat/$matchId');
      }
    } catch (_) {
      if (context.mounted) {
        Navigator.pop(context);
        context.push('/chat/match_${profile.id}');
      }
    }
  }

  void _showFullScreenPhoto(BuildContext context, String url) {
    showDialog(
      context: context,
      builder: (ctx) => Dialog.fullscreen(
        backgroundColor: Colors.black,
        child: Stack(
          children: [
            InteractiveViewer(
              minScale: 0.8,
              maxScale: 4.0,
              child: Center(
                child: SafeImage(
                  url: url,
                  fit: BoxFit.contain,
                  fallbackName: profile.name,
                ),
              ),
            ),
            Positioned(
              top: 40,
              right: 20,
              child: IconButton(
                onPressed: () => Navigator.pop(ctx),
                icon: Container(
                  padding: const EdgeInsets.all(8),
                  decoration: const BoxDecoration(
                    color: Colors.black54,
                    shape: BoxShape.circle,
                  ),
                  child: const Icon(Icons.close_rounded, color: Colors.white, size: 24),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildPhotoCard(BuildContext context, String url, bool isDark) {
    return GestureDetector(
      onTap: () => _showFullScreenPhoto(context, url),
      child: Container(
        width: double.infinity,
        height: 380,
        margin: const EdgeInsets.only(bottom: 16),
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(24),
          boxShadow: [
            BoxShadow(
              color: Colors.black.withValues(alpha: 0.12),
              blurRadius: 12,
              offset: const Offset(0, 4),
            ),
          ],
        ),
        child: ClipRRect(
          borderRadius: BorderRadius.circular(24),
          child: Stack(
            fit: StackFit.expand,
            children: [
              SafeImage(
                url: url,
                fit: BoxFit.cover,
                fallbackName: profile.name,
              ),
              Positioned(
                bottom: 12,
                right: 12,
                child: Container(
                  padding: const EdgeInsets.all(6),
                  decoration: BoxDecoration(
                    color: Colors.black.withValues(alpha: 0.4),
                    shape: BoxShape.circle,
                  ),
                  child: const Icon(Icons.fullscreen_rounded, color: Colors.white, size: 18),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final tr = ref.watch(appTranslationsProvider);

    final containerBg = isDark ? const Color(0xFF1E1E1E) : Colors.white;
    final cardBg = isDark ? const Color(0xFF2A2A2A) : const Color(0xFFF7F7F7);
    final textColor = isDark ? Colors.white : Colors.black87;
    final subtitleColor = isDark ? Colors.white70 : Colors.black54;

    return DraggableScrollableSheet(
      initialChildSize: 0.88,
      minChildSize: 0.5,
      maxChildSize: 0.95,
      builder: (context, scrollController) {
        return Container(
          decoration: BoxDecoration(
            color: containerBg,
            borderRadius: const BorderRadius.vertical(top: Radius.circular(28)),
            boxShadow: [
              BoxShadow(
                color: Colors.black.withValues(alpha: 0.25),
                blurRadius: 20,
                offset: const Offset(0, -5),
              ),
            ],
          ),
          child: Column(
            children: [
              // Drag Handle Bar & Close Button
              Padding(
                padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    const SizedBox(width: 36),
                    Container(
                      width: 44,
                      height: 5,
                      decoration: BoxDecoration(
                        color: Colors.grey.withValues(alpha: 0.4),
                        borderRadius: BorderRadius.circular(3),
                      ),
                    ),
                    IconButton(
                      onPressed: () => Navigator.pop(context),
                      icon: Container(
                        padding: const EdgeInsets.all(6),
                        decoration: BoxDecoration(
                          color: isDark ? Colors.white12 : Colors.grey.shade200,
                          shape: BoxShape.circle,
                        ),
                        child: Icon(Icons.close_rounded, color: textColor, size: 20),
                      ),
                    ),
                  ],
                ),
              ),

              // Main Scrollable Content
              Expanded(
                child: ListView(
                  controller: scrollController,
                  padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 8),
                  children: [
                    // HERO PHOTO (Photo 0)
                    if (profile.photoUrls.isNotEmpty)
                      _buildPhotoCard(context, profile.photoUrls[0], isDark)
                    else
                      Container(
                        width: double.infinity,
                        height: 220,
                        margin: const EdgeInsets.only(bottom: 16),
                        decoration: BoxDecoration(
                          color: cardBg,
                          borderRadius: BorderRadius.circular(24),
                        ),
                        child: const Center(
                          child: Icon(Icons.person_rounded, size: 80, color: Colors.grey),
                        ),
                      ),

                    // Name, Age & Location Header Card
                    Container(
                      padding: const EdgeInsets.all(16),
                      margin: const EdgeInsets.only(bottom: 16),
                      decoration: BoxDecoration(
                        color: cardBg,
                        borderRadius: BorderRadius.circular(20),
                        border: Border.all(color: Colors.grey.withValues(alpha: 0.12)),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            children: [
                              Text(
                                '${profile.name}, ${profile.age}',
                                style: TextStyle(
                                  fontSize: 24,
                                  fontWeight: FontWeight.w900,
                                  color: textColor,
                                ),
                              ),
                              if (profile.isVerified) ...[
                                const Gap(6),
                                const Icon(Icons.verified_rounded, color: Color(0xFF0095F6), size: 22),
                              ],
                            ],
                          ),
                          const Gap(4),
                          Row(
                            children: [
                              const Icon(Icons.location_on_rounded, color: AppColors.primary, size: 16),
                              const Gap(4),
                              Text(
                                '${profile.city}, ${tr.localizeCountry(profile.country)}',
                                style: TextStyle(fontSize: 14, color: subtitleColor, fontWeight: FontWeight.w600),
                              ),
                            ],
                          ),
                          if (profile.intention.isNotEmpty) ...[
                            const Gap(10),
                            Container(
                              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 5),
                              decoration: BoxDecoration(
                                color: AppColors.secondary.withValues(alpha: 0.15),
                                borderRadius: BorderRadius.circular(16),
                              ),
                              child: Row(
                                mainAxisSize: MainAxisSize.min,
                                children: [
                                  const Icon(Icons.favorite_rounded, color: AppColors.secondary, size: 14),
                                  const Gap(6),
                                  Text(
                                    tr.localizeIntention(profile.intention),
                                    style: const TextStyle(
                                      color: AppColors.secondary,
                                      fontSize: 12,
                                      fontWeight: FontWeight.w700,
                                    ),
                                  ),
                                ],
                              ),
                            ),
                          ],
                        ],
                      ),
                    ),

                    // SECTION 1: My Bio
                    _buildSectionCard(
                      context: context,
                      cardBg: cardBg,
                      textColor: textColor,
                      subtitleColor: subtitleColor,
                      children: [
                        Text(
                          tr.get('my_bio'),
                          style: TextStyle(
                            fontSize: 18,
                            fontWeight: FontWeight.w800,
                            color: textColor,
                          ),
                        ),
                        const Gap(8),
                        Text(
                          profile.bio.isNotEmpty
                              ? tr.localizeBio(profile.bio)
                              : '${profile.city}, ${tr.localizeCountry(profile.country)}.',
                          style: TextStyle(
                            fontSize: 15,
                            color: textColor,
                            height: 1.4,
                          ),
                        ),
                        if (profile.statusNote != null && profile.statusNote!.isNotEmpty) ...[
                          const Gap(12),
                          const Divider(height: 1),
                          const Gap(12),
                          Row(
                            children: [
                              const Icon(Icons.chat_bubble_outline_rounded, size: 18, color: AppColors.primary),
                              const Gap(8),
                              Expanded(
                                child: Text(
                                  tr.localizeBio(profile.statusNote!),
                                  style: TextStyle(
                                    fontSize: 14,
                                    fontWeight: FontWeight.w600,
                                    color: textColor,
                                  ),
                                ),
                              ),
                            ],
                          ),
                        ],
                      ],
                    ),
                    const Gap(16),

                    // PHOTO 1 (If available)
                    if (profile.photoUrls.length > 1)
                      _buildPhotoCard(context, profile.photoUrls[1], isDark),

                    // SECTION 2: About Me (Bumble Pill Chips)
                    _buildSectionCard(
                      context: context,
                      cardBg: cardBg,
                      textColor: textColor,
                      subtitleColor: subtitleColor,
                      children: [
                        Text(
                          tr.get('about_me'),
                          style: TextStyle(
                            fontSize: 18,
                            fontWeight: FontWeight.w800,
                            color: textColor,
                          ),
                        ),
                        const Gap(12),
                        Wrap(
                          spacing: 8,
                          runSpacing: 10,
                          children: [
                            if (profile.height != null && profile.height!.isNotEmpty)
                              _buildBumbleChip(Icons.straighten_rounded, profile.height!, isDark),
                            if (profile.education != null && profile.education!.isNotEmpty)
                              _buildBumbleChip(Icons.school_outlined, tr.localizeTag(profile.education!), isDark),
                            if (profile.drinking != null && profile.drinking!.isNotEmpty)
                              _buildBumbleChip(Icons.local_bar_outlined, tr.localizeTag(profile.drinking!), isDark),
                            if (profile.smoking != null && profile.smoking!.isNotEmpty)
                              _buildBumbleChip(Icons.smoke_free_rounded, tr.localizeTag(profile.smoking!), isDark),
                            if (profile.gender != null && profile.gender!.isNotEmpty)
                              _buildBumbleChip(Icons.person_outline_rounded, tr.localizeTag(profile.gender!), isDark),
                            if (profile.wantKids != null && profile.wantKids!.isNotEmpty)
                              _buildBumbleChip(Icons.child_friendly_outlined, tr.localizeTag(profile.wantKids!), isDark),
                            if (profile.hasKids != null && profile.hasKids!.isNotEmpty)
                              _buildBumbleChip(Icons.baby_changing_station_rounded, tr.localizeTag(profile.hasKids!), isDark),
                            if (profile.politics != null && profile.politics!.isNotEmpty)
                              _buildBumbleChip(Icons.account_balance_outlined, tr.localizeTag(profile.politics!), isDark),
                            if (profile.religion != null && profile.religion!.isNotEmpty)
                              _buildBumbleChip(Icons.sentiment_satisfied_alt_rounded, tr.localizeTag(profile.religion!), isDark),
                          ],
                        ),
                      ],
                    ),
                    const Gap(16),

                    // PHOTO 2 (If available)
                    if (profile.photoUrls.length > 2)
                      _buildPhotoCard(context, profile.photoUrls[2], isDark),

                    // SECTION 3: I'm Looking For
                    _buildSectionCard(
                      context: context,
                      cardBg: cardBg,
                      textColor: textColor,
                      subtitleColor: subtitleColor,
                      children: [
                        Text(
                          tr.get('looking_for'),
                          style: TextStyle(
                            fontSize: 18,
                            fontWeight: FontWeight.w800,
                            color: textColor,
                          ),
                        ),
                        const Gap(12),
                        Wrap(
                          spacing: 8,
                          runSpacing: 10,
                          children: [
                            if (profile.lookingForGoals.isNotEmpty)
                              ...profile.lookingForGoals.map(
                                (goal) => _buildBumbleChip(Icons.search_rounded, tr.localizeIntention(goal), isDark),
                              )
                            else
                              _buildBumbleChip(Icons.search_rounded, tr.localizeIntention(profile.intention), isDark),
                            ...profile.desiredQualities.map(
                              (quality) => _buildBumbleChip(null, tr.localizeTag(quality), isDark),
                            ),
                          ],
                        ),
                      ],
                    ),
                    const Gap(16),

                    // PHOTO 3 (If available)
                    if (profile.photoUrls.length > 3)
                      _buildPhotoCard(context, profile.photoUrls[3], isDark),

                    // SECTION 4: My Interests
                    _buildSectionCard(
                      context: context,
                      cardBg: cardBg,
                      textColor: textColor,
                      subtitleColor: subtitleColor,
                      children: [
                        Text(
                          tr.get('interests_hobbies'),
                          style: TextStyle(
                            fontSize: 18,
                            fontWeight: FontWeight.w800,
                            color: textColor,
                          ),
                        ),
                        const Gap(12),
                        Wrap(
                          spacing: 8,
                          runSpacing: 10,
                          children: profile.likes.map((like) {
                            return _buildBumbleChip(null, tr.localizeTag(like), isDark);
                          }).toList(),
                        ),
                      ],
                    ),
                    const Gap(16),

                    // REMAINING PHOTOS (If any, e.g., photo 4, 5...)
                    if (profile.photoUrls.length > 4)
                      for (int i = 4; i < profile.photoUrls.length; i++)
                        _buildPhotoCard(context, profile.photoUrls[i], isDark),

                    const Gap(24),
                  ],
                ),
              ),

              // Bottom Sticky Action Bar ("Not for me" & "Direct Chat / Like")
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 14),
                decoration: BoxDecoration(
                  color: containerBg,
                  boxShadow: [
                    BoxShadow(
                      color: Colors.black.withValues(alpha: 0.08),
                      blurRadius: 10,
                      offset: const Offset(0, -4),
                    ),
                  ],
                ),
                child: Row(
                  children: [
                    Expanded(
                      child: OutlinedButton(
                        style: OutlinedButton.styleFrom(
                          padding: const EdgeInsets.symmetric(vertical: 14),
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
                          side: BorderSide(color: isDark ? Colors.white24 : Colors.grey.shade400, width: 1.5),
                        ),
                        onPressed: () {
                          Navigator.pop(context);
                          if (onPass != null) onPass!();
                        },
                        child: Text(
                          tr.get('not_for_me'),
                          style: TextStyle(
                            fontSize: 15,
                            fontWeight: FontWeight.bold,
                            color: textColor,
                          ),
                        ),
                      ),
                    ),
                    const Gap(12),
                    Expanded(
                      child: ElevatedButton.icon(
                        style: ElevatedButton.styleFrom(
                          backgroundColor: AppColors.primary,
                          padding: const EdgeInsets.symmetric(vertical: 14),
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
                        ),
                        onPressed: () => _startDirectChat(context),
                        icon: const Icon(Icons.chat_bubble_rounded, size: 18, color: Colors.white),
                        label: Text(
                          '${tr.get('start_chat')} 💬',
                          style: const TextStyle(
                            fontSize: 15,
                            fontWeight: FontWeight.bold,
                            color: Colors.white,
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        );
      },
    );
  }

  Widget _buildSectionCard({
    required BuildContext context,
    required Color cardBg,
    required Color textColor,
    required Color subtitleColor,
    required List<Widget> children,
  }) {
    return Container(
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        color: cardBg,
        borderRadius: BorderRadius.circular(20),
        border: Border.all(color: Colors.grey.withValues(alpha: 0.12)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: children,
      ),
    );
  }

  Widget _buildBumbleChip(IconData? icon, String text, bool isDark) {
    final chipBg = isDark ? const Color(0xFF383838) : const Color(0xFFEFEFEF);
    final chipTextColor = isDark ? Colors.white : Colors.black87;

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
      decoration: BoxDecoration(
        color: chipBg,
        borderRadius: BorderRadius.circular(20),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (icon != null) ...[
            Icon(icon, size: 16, color: chipTextColor),
            const Gap(6),
          ],
          Text(
            text,
            style: TextStyle(
              fontSize: 13,
              fontWeight: FontWeight.w600,
              color: chipTextColor,
            ),
          ),
        ],
      ),
    );
  }
}

