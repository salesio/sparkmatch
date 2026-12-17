import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../theme/app_colors.dart';
import 'safe_image.dart';
import '../../features/profile/data/repositories/profile_repository.dart';
import '../localization/app_language_provider.dart';

class DesktopSidebar extends ConsumerWidget {
  final String activePath;

  const DesktopSidebar({
    super.key,
    required this.activePath,
  });

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final currentUser = ref.watch(currentUserNotifierProvider);
    final tr = ref.watch(appTranslationsProvider);
    final authEmail = FirebaseAuth.instance.currentUser?.email;

    final isSuperAdmin = currentUser.isSuperAdmin ||
        currentUser.email == 'alves.rei.144@gmail.com' ||
        authEmail == 'alves.rei.144@gmail.com' ||
        currentUser.name.toLowerCase().contains('salésio machava') ||
        currentUser.name.toLowerCase().contains('salesio machava');

    return Container(
      width: 280,
      decoration: BoxDecoration(
        color: isDark ? AppColors.darkSurface : Colors.white,
        border: Border(
          right: BorderSide(
            color: isDark ? Colors.white10 : Colors.grey.shade200,
          ),
        ),
      ),
      child: SafeArea(
        child: Column(
          children: [
            // App Horizontal Logo Header
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
              child: Image.asset(
                'assets/images/app_logo_horizontal.png',
                height: 48,
                fit: BoxFit.contain,
              ),
            ),
            // User Header
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
              decoration: BoxDecoration(
                border: Border(
                  bottom: BorderSide(
                    color: isDark ? Colors.white10 : Colors.grey.shade200,
                  ),
                ),
              ),
              child: Row(
                children: [
                  ClipRRect(
                    borderRadius: BorderRadius.circular(22),
                    child: SafeImage(
                      url: currentUser.photoUrls.isNotEmpty ? currentUser.photoUrls.first : null,
                      width: 44,
                      height: 44,
                      fallbackName: currentUser.name,
                    ),
                  ),
                  const Gap(12),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          currentUser.name,
                          style: const TextStyle(
                            fontWeight: FontWeight.bold,
                            fontSize: 15,
                          ),
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                        ),
                        Row(
                          children: [
                            Text(
                              isSuperAdmin
                                  ? 'Super Admin Pro'
                                  : (currentUser.isProActive ? 'SparkMatch Pro' : 'Free'),
                              style: TextStyle(
                                fontSize: 11,
                                color: currentUser.isProActive ? AppColors.primary : Colors.grey,
                                fontWeight: FontWeight.bold,
                              ),
                            ),
                            const Gap(4),
                            const Icon(Icons.star_rounded, size: 12, color: Colors.amber),
                          ],
                        ),
                      ],
                    ),
                  ),
                  IconButton(
                    icon: const Icon(Icons.settings_outlined, size: 20),
                    onPressed: () => context.go('/settings'),
                  ),
                ],
              ),
            ),

            // Navigation Links
            Expanded(
              child: ListView(
                padding: const EdgeInsets.symmetric(vertical: 12, horizontal: 8),
                children: [
                  _buildNavItem(
                    context: context,
                    icon: Icons.explore_rounded,
                    label: tr.get('discovery'),
                    path: '/discovery',
                    isSelected: activePath == '/discovery',
                  ),
                  _buildNavItem(
                    context: context,
                    icon: Icons.forum_rounded,
                    label: '${tr.get('chat')} & ${tr.get('messages')}',
                    path: '/matches',
                    badgeCount: null,
                    isSelected: activePath == '/matches',
                  ),
                  _buildNavItem(
                    context: context,
                    icon: Icons.workspace_premium_rounded,
                    label: 'SparkMatch Pro',
                    path: '/subscription',
                    isSelected: activePath == '/subscription',
                  ),
                  _buildNavItem(
                    context: context,
                    icon: Icons.person_rounded,
                    label: tr.get('profile'),
                    path: '/profile',
                    isSelected: activePath == '/profile',
                  ),
                  _buildNavItem(
                    context: context,
                    icon: Icons.tune_rounded,
                    label: tr.get('settings_title'),
                    path: '/settings',
                    isSelected: activePath == '/settings',
                  ),
                  if (isSuperAdmin) ...[
                    const Gap(6),
                    _buildNavItem(
                      context: context,
                      icon: Icons.admin_panel_settings_rounded,
                      label: tr.get('admin_panel'),
                      path: '/admin',
                      isSelected: activePath == '/admin',
                    ),
                  ],
                ],
              ),
            ),
            const Divider(height: 1),

            // Matches Stream Header
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    tr.get('new_matches'),
                    style: theme.textTheme.titleSmall?.copyWith(fontWeight: FontWeight.bold),
                  ),
                ],
              ),
            ),
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
              child: Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: isDark ? Colors.white.withValues(alpha: 0.05) : Colors.grey.shade100,
                  borderRadius: BorderRadius.circular(16),
                ),
                child: Row(
                  children: [
                    const Icon(Icons.favorite_border_rounded, size: 20, color: Colors.grey),
                    const Gap(10),
                    Expanded(
                      child: Text(
                        tr.get('no_matches_yet'),
                        style: const TextStyle(fontSize: 12, color: Colors.grey),
                      ),
                    ),
                  ],
                ),
              ),
            ),

            // Active Chats Stream
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    tr.get('active_chats'),
                    style: theme.textTheme.titleSmall?.copyWith(fontWeight: FontWeight.bold),
                  ),
                ],
              ),
            ),
            StreamBuilder<QuerySnapshot<Map<String, dynamic>>>(
              stream: isSuperAdmin
                  ? FirebaseFirestore.instance.collection('matches').snapshots()
                  : FirebaseFirestore.instance
                      .collection('matches')
                      .where('userIds', arrayContains: currentUser.id)
                      .snapshots(),
              builder: (context, snapshot) {
                final docs = snapshot.data?.docs ?? [];
                if (docs.isEmpty) {
                  return Padding(
                    padding: const EdgeInsets.all(16),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        const Icon(Icons.chat_bubble_outline_rounded, size: 36, color: Colors.grey),
                        const Gap(8),
                        Text(
                          tr.get('no_chats_yet'),
                          style: const TextStyle(fontSize: 12, fontWeight: FontWeight.bold, color: Colors.grey),
                        ),
                        const Gap(2),
                        Text(
                          tr.get('no_chats_sub'),
                          textAlign: TextAlign.center,
                          style: TextStyle(fontSize: 10, color: Colors.grey.shade500),
                        ),
                      ],
                    ),
                  );
                }

                return SizedBox(
                  height: 140,
                  child: ListView.builder(
                    padding: const EdgeInsets.symmetric(horizontal: 12),
                    itemCount: docs.length.clamp(0, 3),
                    itemBuilder: (context, index) {
                      final data = docs[index].data();
                      final matchId = docs[index].id;
                      final lastMsg = data['lastMessage'] as String? ?? 'Conversa iniciada';
                      final otherName = data['otherUserName'] as String? ??
                          (matchId.startsWith('admin_') ? 'Suporte Admin 👑' : 'Contacto SparkMatch #${index + 1}');
                      final otherPhoto = data['otherUserPhoto'] as String?;

                      return ListTile(
                        dense: true,
                        leading: CircleAvatar(
                          radius: 16,
                          backgroundImage: (otherPhoto != null && otherPhoto.isNotEmpty)
                              ? NetworkImage(otherPhoto)
                              : null,
                          child: (otherPhoto == null || otherPhoto.isEmpty)
                              ? const Icon(Icons.person_rounded, size: 16, color: AppColors.primary)
                              : null,
                        ),
                        title: Text(
                          otherName,
                          style: const TextStyle(fontSize: 12, fontWeight: FontWeight.bold),
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                        ),
                        subtitle: Text(
                          lastMsg,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: const TextStyle(fontSize: 11, color: Colors.grey),
                        ),
                        onTap: () => context.go('/chat/$matchId'),
                      );
                    },
                  ),
                );
              },
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildNavItem({
    required BuildContext context,
    required IconData icon,
    required String label,
    required String path,
    required bool isSelected,
    int? badgeCount,
  }) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;

    return Container(
      margin: const EdgeInsets.symmetric(vertical: 2),
      child: ListTile(
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(16),
        ),
        selected: isSelected,
        selectedTileColor: AppColors.primary.withValues(alpha: 0.12),
        leading: Icon(
          icon,
          color: isSelected ? AppColors.primary : (isDark ? Colors.white70 : Colors.black87),
        ),
        title: Text(
          label,
          style: TextStyle(
            color: isSelected ? AppColors.primary : (isDark ? Colors.white : Colors.black87),
            fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
            fontSize: 14,
          ),
        ),
        trailing: badgeCount != null && badgeCount > 0
            ? Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                decoration: BoxDecoration(
                  color: AppColors.primary,
                  borderRadius: BorderRadius.circular(12),
                ),
                child: Text(
                  '$badgeCount',
                  style: const TextStyle(
                    color: Colors.white,
                    fontSize: 11,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              )
            : null,
        onTap: () => context.go(path),
      ),
    );
  }
}
