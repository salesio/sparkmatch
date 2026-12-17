import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/localization/app_language_provider.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../data/repositories/notification_repository.dart';
import '../../domain/models/app_notification_model.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../../discovery/presentation/widgets/profile_detail_bottom_sheet.dart';

class NotificationsScreen extends ConsumerWidget {
  const NotificationsScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final notificationRepo = ref.watch(notificationRepositoryProvider);
    final currentUser = ref.watch(currentUserNotifierProvider);
    final currentUserId = FirebaseAuth.instance.currentUser?.uid ?? currentUser.id;
    final tr = ref.watch(appTranslationsProvider);

    return ResponsiveLayout(
      child: Scaffold(
        appBar: AppBar(
          leading: IconButton(
            icon: const Icon(Icons.arrow_back_ios_new_rounded),
            onPressed: () {
              if (context.canPop()) {
                context.pop();
              } else {
                context.go('/discovery');
              }
            },
          ),
          title: Text(
            tr.get('notifications_title'),
            style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 18),
          ),
          centerTitle: true,
          actions: [
            StreamBuilder<List<AppNotificationModel>>(
              stream: notificationRepo.watchUserNotifications(currentUserId),
              builder: (context, snapshot) {
                final notifications = snapshot.data ?? [];
                if (notifications.isEmpty) return const SizedBox.shrink();

                final hasUnread = notifications.any((n) => !n.isRead);

                return PopupMenuButton<String>(
                  icon: const Icon(Icons.more_vert_rounded),
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  onSelected: (value) async {
                    if (value == 'mark_read') {
                      await notificationRepo.markAllAsRead(currentUserId);
                      if (context.mounted) {
                        ScaffoldMessenger.of(context).showSnackBar(
                          SnackBar(
                            content: Text(tr.get('all_notifs_marked_read')),
                            duration: const Duration(seconds: 2),
                          ),
                        );
                      }
                    } else if (value == 'clear_all') {
                      final confirm = await showDialog<bool>(
                        context: context,
                        builder: (ctx) => AlertDialog(
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
                          title: Text(tr.get('clear_notifs_title')),
                          content: Text(tr.get('clear_notifs_confirm')),
                          actions: [
                            TextButton(
                              onPressed: () => Navigator.pop(ctx, false),
                              child: Text(tr.get('cancel')),
                            ),
                            ElevatedButton(
                              style: ElevatedButton.styleFrom(backgroundColor: AppColors.passRed),
                              onPressed: () => Navigator.pop(ctx, true),
                              child: Text(tr.get('clear_all'), style: const TextStyle(color: Colors.white)),
                            ),
                          ],
                        ),
                      );

                      if (confirm == true) {
                        await notificationRepo.clearAllNotifications(currentUserId);
                      }
                    }
                  },
                  itemBuilder: (context) => [
                    if (hasUnread)
                      PopupMenuItem(
                        value: 'mark_read',
                        child: Row(
                          children: [
                            const Icon(Icons.done_all_rounded, color: AppColors.primary, size: 20),
                            const Gap(10),
                            Text(tr.get('mark_all_read')),
                          ],
                        ),
                      ),
                    PopupMenuItem(
                      value: 'clear_all',
                      child: Row(
                        children: [
                          const Icon(Icons.delete_sweep_rounded, color: AppColors.passRed, size: 20),
                          const Gap(10),
                          Text(tr.get('clear_all')),
                        ],
                      ),
                    ),
                  ],
                );
              },
            ),
          ],
        ),
        body: StreamBuilder<List<AppNotificationModel>>(
          stream: notificationRepo.watchUserNotifications(currentUserId),
          builder: (context, snapshot) {
            if (snapshot.connectionState == ConnectionState.waiting && !snapshot.hasData) {
              return const Center(child: CircularProgressIndicator(color: AppColors.primary));
            }

            final notifications = snapshot.data ?? [];

            if (notifications.isEmpty) {
              return _buildEmptyState(context, tr);
            }

            return ListView.separated(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
              itemCount: notifications.length,
              separatorBuilder: (context, index) => const Gap(10),
              itemBuilder: (context, index) {
                final notification = notifications[index];
                return _buildNotificationCard(context, notification, notificationRepo, currentUserId, tr);
              },
            );
          },
        ),
      ),
    );
  }

  Widget _buildEmptyState(BuildContext context, AppTranslations tr) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(32.0),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Container(
              padding: const EdgeInsets.all(28),
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                gradient: LinearGradient(
                  colors: [
                    AppColors.primary.withValues(alpha: 0.15),
                    AppColors.accent.withValues(alpha: 0.15),
                  ],
                ),
              ),
              child: const Icon(
                Icons.notifications_none_rounded,
                size: 72,
                color: AppColors.primary,
              ),
            ),
            const Gap(24),
            Text(
              tr.get('notif_all_caught_up'),
              style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
              textAlign: TextAlign.center,
            ),
            const Gap(10),
            Text(
              tr.get('notif_empty_desc'),
              textAlign: TextAlign.center,
              style: const TextStyle(color: AppColors.textSecondary, fontSize: 14, height: 1.4),
            ),
            const Gap(28),
            ElevatedButton.icon(
              onPressed: () => context.go('/discovery'),
              style: ElevatedButton.styleFrom(
                backgroundColor: AppColors.primary,
                padding: const EdgeInsets.symmetric(horizontal: 28, vertical: 14),
                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
              ),
              icon: const Icon(Icons.explore_rounded, color: Colors.white),
              label: Text(
                tr.get('explore_profiles_btn'),
                style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 15),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildNotificationCard(
    BuildContext context,
    AppNotificationModel notification,
    NotificationRepository repo,
    String currentUserId,
    AppTranslations tr,
  ) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;

    final localizedTitle = tr.localizeNotificationTitle(
      notification.title,
      type: notification.type,
      userName: notification.data?['userName'] as String?,
    );
    final localizedBody = tr.localizeNotificationBody(
      notification.body,
      data: notification.data,
    );

    return Dismissible(
      key: Key(notification.id),
      direction: DismissDirection.endToStart,
      background: Container(
        alignment: Alignment.centerRight,
        padding: const EdgeInsets.only(right: 20),
        decoration: BoxDecoration(
          color: AppColors.passRed,
          borderRadius: BorderRadius.circular(16),
        ),
        child: const Icon(Icons.delete_outline_rounded, color: Colors.white, size: 28),
      ),
      onDismissed: (_) {
        repo.deleteNotification(currentUserId, notification.id);
      },
      child: GestureDetector(
        onTap: () => _handleNotificationTap(context, notification, repo, currentUserId),
        child: Container(
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(
            color: notification.isRead
                ? (isDark ? const Color(0xFF1E1E1E) : Colors.white)
                : (isDark ? const Color(0xFF2A1F26) : const Color(0xFFFFF0F5)),
            borderRadius: BorderRadius.circular(16),
            border: Border.all(
              color: notification.isRead
                  ? (isDark ? Colors.white10 : Colors.grey.shade200)
                  : AppColors.primary.withValues(alpha: 0.35),
              width: notification.isRead ? 1.0 : 1.5,
            ),
            boxShadow: [
              BoxShadow(
                color: Colors.black.withValues(alpha: isDark ? 0.2 : 0.04),
                blurRadius: 8,
                offset: const Offset(0, 2),
              ),
            ],
          ),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              _buildNotificationAvatarOrIcon(notification),
              const Gap(14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Expanded(
                          child: Text(
                            localizedTitle,
                            style: TextStyle(
                              fontSize: 14,
                              fontWeight: notification.isRead ? FontWeight.w600 : FontWeight.bold,
                              color: isDark ? Colors.white : Colors.black87,
                            ),
                          ),
                        ),
                        Text(
                          tr.formatTimeAgo(notification.createdAt),
                          style: TextStyle(
                            fontSize: 11,
                            color: isDark ? Colors.white54 : Colors.grey.shade500,
                          ),
                        ),
                      ],
                    ),
                    const Gap(4),
                    Text(
                      localizedBody,
                      style: TextStyle(
                        fontSize: 13,
                        color: isDark ? Colors.white70 : Colors.grey.shade800,
                        height: 1.3,
                      ),
                    ),
                  ],
                ),
              ),
              if (!notification.isRead) ...[
                const Gap(8),
                Container(
                  width: 9,
                  height: 9,
                  margin: const EdgeInsets.only(top: 4),
                  decoration: const BoxDecoration(
                    color: AppColors.primary,
                    shape: BoxShape.circle,
                  ),
                ),
              ],
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildNotificationAvatarOrIcon(AppNotificationModel notification) {
    if (notification.avatarUrl != null && notification.avatarUrl!.isNotEmpty) {
      return Stack(
        children: [
          ClipRRect(
            borderRadius: BorderRadius.circular(22),
            child: SafeImage(
              url: notification.avatarUrl,
              width: 44,
              height: 44,
              fit: BoxFit.cover,
            ),
          ),
          Positioned(
            right: 0,
            bottom: 0,
            child: Container(
              padding: const EdgeInsets.all(3),
              decoration: const BoxDecoration(
                color: AppColors.primary,
                shape: BoxShape.circle,
              ),
              child: Icon(
                _getIconForType(notification.type),
                color: Colors.white,
                size: 10,
              ),
            ),
          ),
        ],
      );
    }

    final gradient = _getGradientForType(notification.type);
    final icon = _getIconForType(notification.type);

    return Container(
      width: 44,
      height: 44,
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        gradient: gradient,
      ),
      child: Icon(icon, color: Colors.white, size: 22),
    );
  }

  IconData _getIconForType(String type) {
    switch (type) {
      case 'match':
        return Icons.favorite_rounded;
      case 'interest':
      case 'indirect_interest':
      case 'profile_like':
        return Icons.favorite_border_rounded;
      case 'cultural_affinity':
        return Icons.music_note_rounded;
      case 'curiosity_mystery':
      case 'profile_visit':
        return Icons.visibility_rounded;
      case 'anti_vacuo':
      case 'chat':
        return Icons.chat_bubble_rounded;
      case 'city_peak':
      case 'new_profiles':
      case 'high_affinity':
        return Icons.local_fire_department_rounded;
      case 'daily_reward':
      case 'photo_suggestion':
        return Icons.auto_awesome_rounded;
      case 'admin':
        return Icons.shield_rounded;
      case 'retention':
        return Icons.explore_rounded;
      default:
        return Icons.notifications_active_rounded;
    }
  }

  LinearGradient _getGradientForType(String type) {
    switch (type) {
      case 'match':
        return const LinearGradient(
          colors: [Color(0xFFFF416C), Color(0xFFFF4B2B)],
        );
      case 'cultural_affinity':
        return const LinearGradient(
          colors: [Color(0xFF8E2DE2), Color(0xFF4A00E0)],
        );
      case 'curiosity_mystery':
      case 'interest':
      case 'indirect_interest':
      case 'profile_visit':
      case 'profile_like':
        return AppColors.primaryGradient;
      case 'anti_vacuo':
      case 'chat':
        return const LinearGradient(
          colors: [Color(0xFF00B4DB), Color(0xFF0083B0)],
        );
      case 'city_peak':
      case 'new_profiles':
      case 'high_affinity':
      case 'retention':
        return const LinearGradient(
          colors: [Color(0xFFFF416C), Color(0xFFFF4B2B)],
        );
      case 'daily_reward':
      case 'photo_suggestion':
        return const LinearGradient(
          colors: [Color(0xFFF7971E), Color(0xFFFFD200)],
        );
      case 'admin':
        return const LinearGradient(
          colors: [Color(0xFF8E2DE2), Color(0xFF4A00E0)],
        );
      default:
        return AppColors.primaryGradient;
    }
  }

  Future<void> _handleNotificationTap(
    BuildContext context,
    AppNotificationModel notification,
    NotificationRepository repo,
    String currentUserId,
  ) async {
    if (!notification.isRead) {
      repo.markAsRead(currentUserId, notification.id);
    }

    final data = notification.data ?? {};
    final type = notification.type;
    final matchId = data['matchId'] as String?;
    final targetUserId = (data['targetUserId'] as String?) ?? (data['userId'] as String?);
    final userName = data['userName'] as String?;

    // 1. Direct chat or match notification with match ID -> Open chat
    if (type == 'chat' || (type == 'match' && matchId != null && matchId.isNotEmpty)) {
      if (matchId != null && matchId.isNotEmpty) {
        context.push('/chat/$matchId');
        return;
      }
    }

    // 2. Photo suggestion / profile update -> Open my profile
    if (type == 'photo_suggestion') {
      context.push('/profile');
      return;
    }

    // 3. Premium / VIP subscription -> Open premium plans
    if (type == 'premium' || type == 'subscription') {
      context.push('/premium');
      return;
    }

    // 4. Admin panel notification -> Open admin dashboard
    if (type == 'admin') {
      context.push('/admin');
      return;
    }

    // 5. User Profile / Interest / Match notification -> Open User's Full Profile
    if (targetUserId != null && targetUserId.isNotEmpty && targetUserId != currentUserId) {
      try {
        final doc = await FirebaseFirestore.instance.collection('users').doc(targetUserId).get();
        if (doc.exists && doc.data() != null && context.mounted) {
          final profile = UserProfile.fromMap(doc.data()!, doc.id);
          ProfileDetailBottomSheet.show(context, profile);
          return;
        }
      } catch (_) {}
    }

    // Fallback search by userName if targetUserId doc wasn't found directly
    if (userName != null && userName.isNotEmpty) {
      try {
        final query = await FirebaseFirestore.instance
            .collection('users')
            .where('name', isEqualTo: userName)
            .limit(1)
            .get();

        if (query.docs.isNotEmpty && context.mounted) {
          final profile = UserProfile.fromMap(query.docs.first.data(), query.docs.first.id);
          ProfileDetailBottomSheet.show(context, profile);
          return;
        }
      } catch (_) {}

      // If user profile is simulated/engagement notification, construct full preview profile
      if (context.mounted) {
        final previewProfile = UserProfile(
          id: targetUserId ?? 'user_interest_${userName.hashCode}',
          name: userName,
          age: 25,
          country: 'Moçambique 🇲🇿',
          city: (data['location'] as String?) ?? 'Maputo',
          bio: 'Demonstrou interesse no teu perfil no SparkMatch! ✨ Conecta-te e começa uma conversa autêntica.',
          intention: 'Relacionamento Sério 💍',
          photoUrls: notification.avatarUrl != null && notification.avatarUrl!.isNotEmpty
              ? [notification.avatarUrl!]
              : const ['https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=800&auto=format&fit=crop&q=80'],
          likes: const ['Kizomba 🕺', 'Praia 🌅', 'Conversas Profundas 💬'],
          dislikes: const ['Falsidade 🚫'],
          gender: (data['gender'] as String?) == 'male' ? 'Homem' : 'Mulher',
          isVerified: true,
          createdAt: DateTime.now(),
        );
        ProfileDetailBottomSheet.show(context, previewProfile);
        return;
      }
    }

    // 6. Default fallback -> go to discovery
    if (context.mounted) {
      context.go('/discovery');
    }
  }
}
