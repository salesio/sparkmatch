import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../../../core/localization/app_language_provider.dart';

import '../../../../core/services/ad_gate_service.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../domain/models/swipe_card_model.dart';
import '../../../safety/presentation/widgets/report_block_dialog.dart';
import 'profile_detail_bottom_sheet.dart';

class ProfileCard extends ConsumerStatefulWidget {
  final SwipeCardModel cardModel;

  const ProfileCard({
    super.key,
    required this.cardModel,
  });

  @override
  ConsumerState<ProfileCard> createState() => _ProfileCardState();
}

class _ProfileCardState extends ConsumerState<ProfileCard> {
  int _currentImageIndex = 0;

  UserProfile get profile => widget.cardModel.profile;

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
        context.push('/chat/$matchId');
      }
    } catch (_) {
      if (context.mounted) {
        context.push('/chat/match_${profile.id}');
      }
    }
  }

  Future<void> _openProfileDetails(BuildContext context) async {
    final currentUser = ref.read(currentUserNotifierProvider);
    final canProceed =
        await ref.read(adGateServiceProvider).checkProfileViewAdGate(
              context,
              isProActive: currentUser.isProActive,
              isGracePeriod: currentUser.isInGracePeriod,
            );
    if (!mounted || !context.mounted || !canProceed) return;
    ProfileDetailBottomSheet.show(context, profile);
  }

  @override
  Widget build(BuildContext context) {
    final tr = ref.watch(appTranslationsProvider);
    return Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(28),
        boxShadow: [
          BoxShadow(
            color: AppColors.primary.withValues(alpha: 0.15),
            blurRadius: 20,
            spreadRadius: 2,
            offset: const Offset(0, 8),
          ),
        ],
      ),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(28),
        child: Stack(
          children: [
            // Photo Image with gesture tap to cycle photos
            Positioned.fill(
              child: GestureDetector(
                onTapUp: (details) {
                  final width = context.size?.width ?? 300;
                  if (details.localPosition.dx < width / 2) {
                    // Previous image
                    if (_currentImageIndex > 0) {
                      setState(() => _currentImageIndex--);
                    }
                  } else {
                    // Next image
                    if (_currentImageIndex < profile.photoUrls.length - 1) {
                      setState(() => _currentImageIndex++);
                    }
                  }
                },
                child: SafeImage(
                  url: profile.photoUrls.isNotEmpty && _currentImageIndex < profile.photoUrls.length
                      ? profile.photoUrls[_currentImageIndex]
                      : null,
                  fit: BoxFit.cover,
                  fallbackName: profile.name,
                ),
              ),
            ),

            // Top Image Progress Bars
            if (profile.photoUrls.length > 1)
              Positioned(
                top: 12,
                left: 16,
                right: 16,
                child: Row(
                  children: List.generate(
                    profile.photoUrls.length,
                    (index) => Expanded(
                      child: Container(
                        height: 4,
                        margin: const EdgeInsets.symmetric(horizontal: 2),
                        decoration: BoxDecoration(
                          color: index == _currentImageIndex
                              ? Colors.white
                              : Colors.white.withValues(alpha: 0.4),
                          borderRadius: BorderRadius.circular(2),
                        ),
                      ),
                    ),
                  ),
                ),
              ),

            // Top Left Compatibility Score Badge
            Positioned(
              top: 24,
              left: 16,
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                decoration: BoxDecoration(
                  gradient: AppColors.primaryGradient,
                  borderRadius: BorderRadius.circular(20),
                  boxShadow: [
                    BoxShadow(
                      color: Colors.black.withValues(alpha: 0.3),
                      blurRadius: 8,
                      offset: const Offset(0, 3),
                    ),
                  ],
                ),
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    const Icon(Icons.bolt, size: 16, color: Colors.white),
                    const Gap(4),
                    Text(
                      '${widget.cardModel.compatibilityScore}% Match',
                      style: const TextStyle(
                        color: Colors.white,
                        fontSize: 13,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ],
                ),
              ),
            ),

            // Top Right Report / Safety Action Button
            Positioned(
              top: 24,
              right: 16,
              child: IconButton(
                onPressed: () {
                  showModalBottomSheet(
                    context: context,
                    isScrollControlled: true,
                    backgroundColor: Colors.transparent,
                    builder: (context) => ReportBlockDialog(userToReport: profile),
                  );
                },
                icon: Container(
                  padding: const EdgeInsets.all(8),
                  decoration: BoxDecoration(
                    color: Colors.black.withValues(alpha: 0.4),
                    shape: BoxShape.circle,
                  ),
                  child: const Icon(Icons.more_vert, color: Colors.white, size: 20),
                ),
              ),
            ),

            // Card Gradient Overlay for text readability
            Positioned.fill(
              child: IgnorePointer(
                child: Container(
                  decoration: const BoxDecoration(
                    gradient: AppColors.cardGradient,
                  ),
                ),
              ),
            ),

            // Card Bottom Details Content
            Positioned(
              left: 16,
              right: 16,
              bottom: 14,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisSize: MainAxisSize.min,
                children: [
                  // Compact Sleek Intention Tag & Direct Chat Pill Row
                  Row(
                    children: [
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 3.5),
                        decoration: BoxDecoration(
                          color: Colors.black.withValues(alpha: 0.35),
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(
                            color: Colors.white.withValues(alpha: 0.25),
                            width: 1,
                          ),
                        ),
                        child: Text(
                          tr.localizeIntention(profile.intention),
                          style: const TextStyle(
                            color: Colors.white,
                            fontSize: 10.5,
                            fontWeight: FontWeight.w600,
                            letterSpacing: 0.2,
                          ),
                        ),
                      ),
                      const Spacer(),
                      Material(
                        color: Colors.transparent,
                        child: InkWell(
                          onTap: () => _startDirectChat(context),
                          borderRadius: BorderRadius.circular(12),
                          child: Container(
                            padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 4),
                            decoration: BoxDecoration(
                              gradient: AppColors.primaryGradient,
                              borderRadius: BorderRadius.circular(12),
                              boxShadow: [
                                BoxShadow(
                                  color: AppColors.primary.withValues(alpha: 0.35),
                                  blurRadius: 6,
                                  offset: const Offset(0, 2),
                                ),
                              ],
                            ),
                            child: Row(
                              mainAxisSize: MainAxisSize.min,
                              children: [
                                const Icon(Icons.chat_bubble_rounded, size: 11, color: Colors.white),
                                const Gap(4),
                                Text(
                                  tr.get('start_chat'),
                                  style: const TextStyle(
                                    fontSize: 10.5,
                                    fontWeight: FontWeight.bold,
                                    color: Colors.white,
                                    letterSpacing: 0.3,
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ),
                      ),
                    ],
                  ),
                  const Gap(4),

                  // Name, Age, Verification Icon & Info Arrow Button
                  Row(
                    children: [
                      Expanded(
                        child: GestureDetector(
                          onTap: () => _openProfileDetails(context),
                          child: Row(
                            children: [
                              Flexible(
                                child: Text(
                                  '${profile.name}, ${profile.age}',
                                  style: const TextStyle(
                                    color: Colors.white,
                                    fontSize: 24,
                                    fontWeight: FontWeight.w900,
                                    letterSpacing: -0.4,
                                    shadows: [
                                      Shadow(
                                        color: Colors.black45,
                                        blurRadius: 6,
                                        offset: Offset(0, 2),
                                      ),
                                    ],
                                  ),
                                  overflow: TextOverflow.ellipsis,
                                ),
                              ),
                              if (profile.isVerified) ...[
                                const Gap(5),
                                Container(
                                  padding: const EdgeInsets.all(2),
                                  decoration: const BoxDecoration(
                                    color: Colors.white,
                                    shape: BoxShape.circle,
                                  ),
                                  child: const Icon(
                                    Icons.verified_rounded,
                                    color: Color(0xFF0095F6),
                                    size: 18,
                                  ),
                                ),
                              ],
                            ],
                          ),
                        ),
                      ),
                      GestureDetector(
                        onTap: () => _openProfileDetails(context),
                        child: Container(
                          padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
                          decoration: BoxDecoration(
                            color: Colors.black.withValues(alpha: 0.35),
                            borderRadius: BorderRadius.circular(16),
                            border: Border.all(
                              color: Colors.white.withValues(alpha: 0.35),
                              width: 1,
                            ),
                          ),
                          child: Row(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              const Icon(
                                Icons.visibility_rounded,
                                color: Colors.white,
                                size: 14,
                              ),
                              const Gap(4),
                              Text(
                                tr.get('view_profile'),
                                style: const TextStyle(
                                  color: Colors.white,
                                  fontSize: 11,
                                  fontWeight: FontWeight.bold,
                                  letterSpacing: 0.2,
                                ),
                              ),
                            ],
                          ),
                        ),
                      ),
                    ],
                  ),
                  const Gap(2),

                  // Country & City Location
                  Row(
                    children: [
                      const Icon(Icons.location_on_rounded, color: AppColors.primary, size: 14),
                      const Gap(3),
                      Expanded(
                        child: Text(
                          '${profile.city}, ${tr.localizeCountry(profile.country)} • ${widget.cardModel.distanceKm} km',
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(
                            color: Colors.white.withValues(alpha: 0.9),
                            fontSize: 12,
                            fontWeight: FontWeight.w600,
                            shadows: const [
                              Shadow(color: Colors.black38, blurRadius: 4),
                            ],
                          ),
                        ),
                      ),
                    ],
                  ),

                  // Single-line Horizontal Common Interests Pills
                  if (profile.likes.isNotEmpty) ...[
                    const Gap(5),
                    SingleChildScrollView(
                      scrollDirection: Axis.horizontal,
                      physics: const BouncingScrollPhysics(),
                      child: Row(
                        children: [
                          Container(
                            padding: const EdgeInsets.all(3.5),
                            margin: const EdgeInsets.only(right: 5),
                            decoration: BoxDecoration(
                              color: AppColors.accent.withValues(alpha: 0.25),
                              shape: BoxShape.circle,
                            ),
                            child: const Icon(Icons.auto_awesome_rounded, color: AppColors.accent, size: 11),
                          ),
                          ...profile.likes.take(4).map((like) {
                            return Container(
                              margin: const EdgeInsets.only(right: 5),
                              padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                              decoration: BoxDecoration(
                                color: Colors.white.withValues(alpha: 0.2),
                                borderRadius: BorderRadius.circular(14),
                                border: Border.all(color: Colors.white.withValues(alpha: 0.3), width: 0.8),
                              ),
                              child: Text(
                                tr.localizeTag(like),
                                style: const TextStyle(
                                  color: Colors.white,
                                  fontSize: 11,
                                  fontWeight: FontWeight.w600,
                                ),
                              ),
                            );
                          }),
                        ],
                      ),
                    ),
                  ],

                  // 1-line Bio Description
                  if (profile.bio.isNotEmpty) ...[
                    const Gap(5),
                    GestureDetector(
                      onTap: () => _openProfileDetails(context),
                      child: Text(
                        tr.localizeBio(profile.bio),
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: TextStyle(
                          color: Colors.white.withValues(alpha: 0.9),
                          fontSize: 12,
                          height: 1.2,
                          shadows: const [
                            Shadow(color: Colors.black45, blurRadius: 4),
                          ],
                        ),
                      ),
                    ),
                  ],
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
