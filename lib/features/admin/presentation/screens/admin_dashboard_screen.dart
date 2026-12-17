import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/localization/app_language_provider.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../../../core/providers/notification_provider.dart';
import '../../../premium/data/services/subscription_welcome_service.dart';

class AdminDashboardScreen extends ConsumerStatefulWidget {
  const AdminDashboardScreen({super.key});

  @override
  ConsumerState<AdminDashboardScreen> createState() => _AdminDashboardScreenState();
}

class _AdminDashboardScreenState extends ConsumerState<AdminDashboardScreen> {
  final TextEditingController _searchController = TextEditingController();
  String _searchQuery = '';
  @override
  void initState() {
    super.initState();
  }

  @override
  void dispose() {
    _searchController.dispose();
    super.dispose();
  }

  Future<void> _dismissNotification(String notifId) async {
    try {
      await FirebaseFirestore.instance
          .collection('admin_notifications')
          .doc(notifId)
          .set({
        'status': 'dismissed',
        'dismissedAt': FieldValue.serverTimestamp(),
      }, SetOptions(merge: true));
    } catch (_) {}
  }

  Future<void> _completeNotification(String notifId) async {
    try {
      await FirebaseFirestore.instance
          .collection('admin_notifications')
          .doc(notifId)
          .set({
        'status': 'completed',
        'completedAt': FieldValue.serverTimestamp(),
      }, SetOptions(merge: true));

      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Notificação marcada como concluída no Firebase! ✅'),
            backgroundColor: Colors.green,
          ),
        );
      }
    } catch (_) {}
  }

  Future<void> _createTestAdminNotification() async {
    try {
      await FirebaseFirestore.instance.collection('admin_notifications').add({
        'title': 'Comprovativo de Pagamento Pro Submetido 💎',
        'user': 'Celma Namburete',
        'userId': 'cplp_profile_3',
        'email': 'celma.namburete@gmail.com',
        'authMethod': 'Conta Google 🌐',
        'details': 'Comprovativo M-Pesa (845942760) enviado via WhatsApp. Solicita 3 meses Pro.',
        'type': 'payment_proof',
        'planMonths': 3,
        'status': 'pending',
        'createdAt': FieldValue.serverTimestamp(),
      });
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Notificação de teste criada no Firestore! ✨'),
            backgroundColor: AppColors.accent,
          ),
        );
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('Erro ao criar notificação: $e'),
            backgroundColor: Colors.redAccent,
          ),
        );
      }
    }
  }

  Future<void> _toggleUserVerification(UserProfile user) async {
    try {
      final newVerifiedState = !user.isVerified;
      await FirebaseFirestore.instance.collection('users').doc(user.id).update({
        'isVerified': newVerifiedState,
      });

      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(
              newVerifiedState
                  ? 'Selo de Verificado (⭐) concedido a ${user.name}!'
                  : 'Selo de Verificado removido de ${user.name}.',
            ),
            backgroundColor: newVerifiedState ? AppColors.accent : Colors.orange,
          ),
        );
      }
    } catch (_) {}
  }



  Future<void> _startSupportChatWithUser(UserProfile user) async {
    final currentAdmin = ref.read(currentUserNotifierProvider);
    final adminId = currentAdmin.id.isNotEmpty ? currentAdmin.id : 'super_admin_salesio';
    final matchDocId = 'admin_${user.id}';

    try {
      await FirebaseFirestore.instance.collection('matches').doc(matchDocId).set({
        'userIds': [adminId, user.id],
        'otherUserName': user.name,
        'otherUserPhoto': user.photoUrls.isNotEmpty ? user.photoUrls.first : '',
        'matchedAt': FieldValue.serverTimestamp(),
        'isSupportChat': true,
        'lastMessage': 'Conversa de suporte iniciada com ${user.name} 👑',
        'updatedAt': FieldValue.serverTimestamp(),
      }, SetOptions(merge: true));
    } catch (_) {}

    if (mounted) {
      context.go('/chat/$matchDocId');
    }
  }

  Future<void> _updateProSubscription(UserProfile user, int months) async {
    try {
      final now = DateTime.now();
      final baseDate = (user.isProActive && user.premiumExpiresAt != null && user.premiumExpiresAt!.isAfter(now))
          ? user.premiumExpiresAt!
          : now;
      final newExpiry = baseDate.add(Duration(days: months * 30));

      await FirebaseFirestore.instance.collection('users').doc(user.id).set({
        'premiumExpiresAt': newExpiry.toIso8601String(),
        'subscriptionTier': '${months}_months',
      }, SetOptions(merge: true));

      final tierName = SubscriptionWelcomeService.getTierName(months);

      // Send Push Notification to user's account
      await ref.read(notificationServiceProvider).sendNotificationToUser(
            userId: user.id,
            title: '🎉 Assinatura Pro Ativada!',
            body: 'O teu plano $tierName foi ativado com sucesso! Desfruta de swipes ilimitados e sem anúncios.',
            type: 'subscription_activated',
          );

      if (mounted) {
        SubscriptionWelcomeService.showWelcomeReceiptModal(
          context,
          user: user,
          durationMonths: months,
          expiresAt: newExpiry,
        );
      }
    } catch (_) {}
  }

  Future<void> _downgradeToFree(UserProfile user) async {
    try {
      final nowPast = DateTime.now().subtract(const Duration(days: 365)).toIso8601String();
      await FirebaseFirestore.instance.collection('users').doc(user.id).set({
        'trialEndsAt': nowPast,
        'premiumExpiresAt': null,
        'subscriptionTier': 'free',
      }, SetOptions(merge: true));

      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('${user.name} foi alterado(a) para o plano Gratuito (Downgrade efetuado).'),
            backgroundColor: Colors.orange,
          ),
        );
      }
    } catch (_) {}
  }

  Future<void> _deleteUser(UserProfile user) async {
    final confirm = await showDialog<bool>(
      context: context,
      builder: (dialogCtx) => AlertDialog(
        title: Text('Eliminar Utilizador ${user.name}?'),
        content: Text('Esta ação removerá permanentemente a conta ${user.name} (${user.id}) do Firebase Firestore.'),
        actions: [
          TextButton(onPressed: () => Navigator.pop(dialogCtx, false), child: const Text('Cancelar')),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: Colors.redAccent),
            onPressed: () => Navigator.pop(dialogCtx, true),
            child: const Text('Eliminar Permanente', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
          ),
        ],
      ),
    );

    if (confirm == true) {
      try {
        await FirebaseFirestore.instance.collection('users').doc(user.id).delete();

        // Clean up matches involving this user
        final matchesQuery = await FirebaseFirestore.instance
            .collection('matches')
            .where('userIds', arrayContains: user.id)
            .get();
        for (var doc in matchesQuery.docs) {
          await doc.reference.delete();
        }

        // Clean up swipes involving this user
        final swipes1 = await FirebaseFirestore.instance
            .collection('swipes')
            .where('fromUserId', isEqualTo: user.id)
            .get();
        for (var doc in swipes1.docs) {
          await doc.reference.delete();
        }

        final swipes2 = await FirebaseFirestore.instance
            .collection('swipes')
            .where('toUserId', isEqualTo: user.id)
            .get();
        for (var doc in swipes2.docs) {
          await doc.reference.delete();
        }

        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(
              content: Text('Utilizador ${user.name} eliminado com sucesso do Firebase!'),
              backgroundColor: AppColors.accent,
            ),
          );
        }
      } catch (e) {
        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(
              content: Text('Erro ao eliminar utilizador: $e'),
              backgroundColor: Colors.redAccent,
            ),
          );
        }
      }
    }
  }

  void _showAdminUserInspector(UserProfile user) {
    final tr = ref.read(appTranslationsProvider);
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (ctx) {
        final isDark = Theme.of(ctx).brightness == Brightness.dark;

        return StatefulBuilder(
          builder: (context, setModalState) {
            return Container(
              height: MediaQuery.of(context).size.height * 0.88,
              decoration: BoxDecoration(
                color: isDark ? AppColors.darkSurface : Colors.white,
                borderRadius: const BorderRadius.vertical(top: Radius.circular(28)),
              ),
              child: Column(
                children: [
                  // Modal Top Drag Handle
                  const Gap(12),
                  Container(
                    width: 44,
                    height: 5,
                    decoration: BoxDecoration(
                      color: Colors.grey.shade400,
                      borderRadius: BorderRadius.circular(10),
                    ),
                  ),
                  const Gap(16),

                  // Header with User Name & Close Button
                  Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 20),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Expanded(
                          child: Row(
                            children: [
                              Flexible(
                                child: Text(
                                  '${user.name}, ${user.age}',
                                  style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
                                  overflow: TextOverflow.ellipsis,
                                ),
                              ),
                              if (user.isVerified) ...[
                                const Gap(6),
                                const Icon(Icons.verified_rounded, color: AppColors.accent, size: 20),
                              ],
                            ],
                          ),
                        ),
                        IconButton(
                          icon: const Icon(Icons.close_rounded),
                          onPressed: () => Navigator.pop(ctx),
                        ),
                      ],
                    ),
                  ),
                  const Divider(),

                  // Inspector Body
                  Expanded(
                    child: ListView(
                      padding: const EdgeInsets.all(20),
                      children: [
                        // Auth Provider Method Badge
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
                          decoration: BoxDecoration(
                            color: AppColors.primary.withValues(alpha: 0.1),
                            borderRadius: BorderRadius.circular(16),
                            border: Border.all(color: AppColors.primary.withValues(alpha: 0.3)),
                          ),
                          child: Wrap(
                            alignment: WrapAlignment.spaceBetween,
                            crossAxisAlignment: WrapCrossAlignment.center,
                            spacing: 8,
                            runSpacing: 8,
                            children: [
                              const Row(
                                mainAxisSize: MainAxisSize.min,
                                children: [
                                  Icon(Icons.fingerprint_rounded, color: AppColors.primary, size: 20),
                                  Gap(8),
                                  Text('Método de Autenticação:', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 13)),
                                ],
                              ),
                              Chip(
                                label: Text(
                                  user.authMethod,
                                  style: const TextStyle(fontSize: 12, fontWeight: FontWeight.bold, color: Colors.white),
                                ),
                                backgroundColor: AppColors.primary,
                                padding: const EdgeInsets.symmetric(horizontal: 4),
                                visualDensity: VisualDensity.compact,
                                materialTapTargetSize: MaterialTapTargetSize.shrinkWrap,
                              ),
                            ],
                          ),
                        ),
                        const Gap(20),

                        // Large Image Cards Gallery
                        const Text(
                          'Galeria de Fotos do Utilizador (Tamanho Maior)',
                          style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                        ),
                        const Gap(12),
                        SizedBox(
                          height: 240,
                          child: user.photoUrls.isEmpty
                              ? Container(
                                  alignment: Alignment.center,
                                  decoration: BoxDecoration(
                                    color: Colors.grey.shade200,
                                    borderRadius: BorderRadius.circular(20),
                                  ),
                                  child: const Text('Nenhuma foto enviada.'),
                                )
                              : ListView.builder(
                                  scrollDirection: Axis.horizontal,
                                  itemCount: user.photoUrls.length,
                                  itemBuilder: (context, idx) {
                                    return Container(
                                      width: 180,
                                      margin: const EdgeInsets.only(right: 12),
                                      decoration: BoxDecoration(
                                        borderRadius: BorderRadius.circular(20),
                                        boxShadow: [
                                          BoxShadow(
                                            color: Colors.black.withValues(alpha: 0.2),
                                            blurRadius: 8,
                                            offset: const Offset(0, 4),
                                          ),
                                        ],
                                      ),
                                      child: ClipRRect(
                                        borderRadius: BorderRadius.circular(20),
                                        child: SafeImage(
                                          url: user.photoUrls[idx],
                                          fit: BoxFit.cover,
                                          fallbackName: user.name,
                                        ),
                                      ),
                                    );
                                  },
                                ),
                        ),
                        const Gap(24),

                        // Account Information Table
                        const Text(
                          'Informações da Conta',
                          style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                        ),
                        const Gap(10),
                        _buildInfoRow('ID do Utilizador (UID)', user.id),
                        _buildInfoRow('E-mail Registado', user.displayEmail),
                        _buildInfoRow('Localização', '${user.city}, ${user.country}'),
                        _buildInfoRow('Intenção', user.intention),
                        _buildInfoRow('Biografia / Sobre mim', user.bio.isNotEmpty ? user.bio : 'Sem biografia'),
                        _buildInfoRow('Estado Pro', user.isProActive ? '👑 Ativo' : 'Gratuito (${user.trialDaysRemaining}d teste)'),
                        const Gap(24),

                        // Manual Subscriptions & Downgrade Options (GitHub / Google Best Practices)
                        const Text(
                          'Gestão de Assinatura & Downgrade (Painel Admin)',
                          style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                        ),
                        const Gap(12),

                        // Upgrade Tiers Buttons (Bronze up progression)
                        Wrap(
                          spacing: 10,
                          runSpacing: 10,
                          children: [
                            ElevatedButton.icon(
                              onPressed: () {
                                _updateProSubscription(user, 1);
                                Navigator.pop(ctx);
                              },
                              style: ElevatedButton.styleFrom(
                                backgroundColor: const Color(0xFFB87333), // Bronze
                                foregroundColor: Colors.white,
                              ),
                              icon: const Icon(Icons.military_tech_outlined, color: Colors.white, size: 18),
                              label: const Text('Activar Pro 1 Mês 🥉', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
                            ),
                            ElevatedButton.icon(
                              onPressed: () {
                                _updateProSubscription(user, 3);
                                Navigator.pop(ctx);
                              },
                              style: ElevatedButton.styleFrom(
                                backgroundColor: const Color(0xFF718096), // Prata (Silver)
                                foregroundColor: Colors.white,
                              ),
                              icon: const Icon(Icons.military_tech_rounded, color: Colors.white, size: 18),
                              label: const Text('Activar Pro 3 Meses 🥈', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
                            ),
                            ElevatedButton.icon(
                              onPressed: () {
                                _updateProSubscription(user, 6);
                                Navigator.pop(ctx);
                              },
                              style: ElevatedButton.styleFrom(
                                backgroundColor: const Color(0xFFD97706), // Ouro (Gold)
                                foregroundColor: Colors.white,
                              ),
                              icon: const Icon(Icons.workspace_premium_rounded, color: Colors.white, size: 18),
                              label: const Text('Activar Pro 6 Meses 🥇', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
                            ),
                            ElevatedButton.icon(
                              onPressed: () {
                                _updateProSubscription(user, 12);
                                Navigator.pop(ctx);
                              },
                              style: ElevatedButton.styleFrom(
                                backgroundColor: const Color(0xFF0284C7), // Diamante (Diamond Cyan)
                                foregroundColor: Colors.white,
                              ),
                              icon: const Icon(Icons.diamond_rounded, color: Colors.white, size: 18),
                              label: const Text('Activar Pro 12 Meses 💎', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
                            ),
                          ],
                        ),
                        const Gap(14),

                        // Start Support Chat Button
                        ElevatedButton.icon(
                          onPressed: () {
                            Navigator.pop(ctx);
                            _startSupportChatWithUser(user);
                          },
                          style: ElevatedButton.styleFrom(
                            backgroundColor: AppColors.primary,
                            padding: const EdgeInsets.symmetric(vertical: 14),
                            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                          ),
                          icon: const Icon(Icons.chat_bubble_rounded, color: Colors.white),
                          label: Text(
                            tr.get('start_support_chat'),
                            style: TextStyle(fontWeight: FontWeight.bold, color: Colors.white, fontSize: 15),
                          ),
                        ),
                        const Gap(14),

                        // Downgrade Button
                        OutlinedButton.icon(
                          onPressed: () {
                            _downgradeToFree(user);
                            Navigator.pop(ctx);
                          },
                          style: OutlinedButton.styleFrom(
                            side: const BorderSide(color: Colors.orange, width: 1.5),
                            padding: const EdgeInsets.symmetric(vertical: 12),
                          ),
                          icon: const Icon(Icons.arrow_downward_rounded, color: Colors.orange),
                          label: Text(
                            tr.get('downgrade_free'),
                            style: TextStyle(color: Colors.orange, fontWeight: FontWeight.bold),
                          ),
                        ),
                        const Gap(14),

                        // Verification Toggle & Delete Account
                        Row(
                          children: [
                            Expanded(
                              child: OutlinedButton.icon(
                                onPressed: () {
                                  _toggleUserVerification(user);
                                  Navigator.pop(ctx);
                                },
                                style: OutlinedButton.styleFrom(side: const BorderSide(color: AppColors.accent)),
                                icon: Icon(user.isVerified ? Icons.cancel_outlined : Icons.verified_rounded, color: AppColors.accent),
                                label: Text(user.isVerified ? tr.get('remove_badge') : tr.get('grant_badge'), style: const TextStyle(color: AppColors.accent)),
                              ),
                            ),
                            const Gap(10),
                            Expanded(
                              child: ElevatedButton.icon(
                                onPressed: () {
                                  Navigator.pop(ctx);
                                  _deleteUser(user);
                                },
                                style: ElevatedButton.styleFrom(backgroundColor: Colors.redAccent),
                                icon: const Icon(Icons.delete_forever_rounded, color: Colors.white),
                                label: Text(tr.get('delete_permanent'), style: const TextStyle(color: Colors.white)),
                              ),
                            ),
                          ],
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            );
          },
        );
      },
    );
  }

  Widget _buildInfoRow(String label, String value) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          SizedBox(
            width: 130,
            child: Text(
              label,
              style: const TextStyle(color: Colors.grey, fontSize: 13),
            ),
          ),
          const Gap(10),
          Expanded(
            child: SelectableText(
              value,
              textAlign: TextAlign.right,
              style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 13),
            ),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final tr = ref.watch(appTranslationsProvider);
    final currentUser = ref.watch(currentUserNotifierProvider);
    final authEmail = FirebaseAuth.instance.currentUser?.email;
    final isSuperAdmin = currentUser.isSuperAdmin ||
        currentUser.email == 'alves.rei.144@gmail.com' ||
        authEmail == 'alves.rei.144@gmail.com' ||
        currentUser.name.toLowerCase().contains('salésio machava') ||
        currentUser.name.toLowerCase().contains('salesio machava');

    if (!isSuperAdmin) {
      return ResponsiveLayout(
        child: Scaffold(
          appBar: AppBar(
            title: Text(tr.get('admin_restricted_title')),
          ),
          body: Center(
            child: Padding(
              padding: const EdgeInsets.all(24.0),
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  const Icon(Icons.security_rounded, size: 80, color: AppColors.primary),
                  const Gap(20),
                  Text(
                    tr.get('admin_restricted_title'),
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontSize: 22,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  const Gap(12),
                  Text(
                    tr.get('admin_restricted_desc'),
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontSize: 14,
                      color: Colors.grey,
                    ),
                  ),
                  const Gap(24),
                  ElevatedButton.icon(
                    onPressed: () => context.go('/signin'),
                    icon: const Icon(Icons.login_rounded),
                    label: Text(tr.get('go_to_login')),
                    style: ElevatedButton.styleFrom(
                      backgroundColor: AppColors.primary,
                      foregroundColor: Colors.white,
                      padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      );
    }

    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, result) {
        if (!didPop) {
          context.go('/discovery');
        }
      },
      child: ResponsiveLayout(
        child: Scaffold(
          appBar: AppBar(
            titleSpacing: 0,
            leading: IconButton(
              icon: const Icon(Icons.arrow_back_rounded),
              tooltip: tr.get('back_to_discovery'),
              onPressed: () => context.go('/discovery'),
            ),
            title: Row(
              mainAxisSize: MainAxisSize.min,
              children: [
                const Icon(Icons.admin_panel_settings_rounded, color: AppColors.accent, size: 22),
                const Gap(6),
                Flexible(
                  child: Text(
                    '${tr.get('admin_panel')} 👑',
                    style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                    overflow: TextOverflow.ellipsis,
                  ),
                ),
              ],
            ),
            actions: [
              IconButton(
                onPressed: () => context.go('/discovery'),
                icon: const Icon(Icons.explore_rounded, color: AppColors.primary),
                tooltip: tr.get('back_to_discovery'),
              ),
            ],
          ),
          body: StreamBuilder<QuerySnapshot<Map<String, dynamic>>>(
            stream: FirebaseFirestore.instance.collection('users').snapshots(),
            builder: (context, snapshot) {
              if (snapshot.connectionState == ConnectionState.waiting) {
                return const Center(child: CircularProgressIndicator(color: AppColors.primary));
              }

              final docs = snapshot.data?.docs ?? [];
              final allUsers = docs.map((doc) => UserProfile.fromMap(doc.data(), doc.id)).toList();

              final filteredUsers = allUsers.where((u) {
                final query = _searchQuery.toLowerCase();
                return u.name.toLowerCase().contains(query) ||
                    u.displayEmail.toLowerCase().contains(query) ||
                    u.city.toLowerCase().contains(query) ||
                    u.country.toLowerCase().contains(query);
              }).toList();

              final totalUsers = allUsers.length;
              final verifiedCount = allUsers.where((u) => u.isVerified).length;
              final proCount = allUsers.where((u) => u.isProActive).length;

              return SingleChildScrollView(
                padding: const EdgeInsets.all(20),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    // Super Admin Welcome Header
                    Container(
                      padding: const EdgeInsets.all(20),
                      decoration: BoxDecoration(
                        gradient: AppColors.primaryGradient,
                        borderRadius: BorderRadius.circular(20),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            children: [
                              ClipRRect(
                                borderRadius: BorderRadius.circular(24),
                                child: SafeImage(
                                  url: currentUser.photoUrls.isNotEmpty ? currentUser.photoUrls.first : null,
                                  width: 48,
                                  height: 48,
                                  fallbackName: currentUser.name,
                                ),
                              ),
                              const Gap(12),
                              Expanded(
                                child: Column(
                                  crossAxisAlignment: CrossAxisAlignment.start,
                                  children: [
                                    Text(
                                      '${tr.get('welcome_admin')}, ${currentUser.name}! 👑',
                                      style: theme.textTheme.titleLarge?.copyWith(
                                        color: Colors.white,
                                        fontWeight: FontWeight.bold,
                                      ),
                                      overflow: TextOverflow.ellipsis,
                                    ),
                                    Text(
                                      '${tr.get('platform_admin_desc')} (${currentUser.displayEmail})',
                                      style: TextStyle(color: Colors.white70, fontSize: 12),
                                      overflow: TextOverflow.ellipsis,
                                    ),
                                  ],
                                ),
                              ),
                            ],
                          ),
                        ],
                      ),
                    ),
                    const Gap(20),

                    // Admin Metrics Cards
                    Row(
                      children: [
                        _buildMetricCard(
                          title: tr.get('total_users'),
                          value: '$totalUsers',
                          icon: Icons.people_alt_rounded,
                          color: AppColors.primary,
                          isDark: isDark,
                        ),
                        const Gap(10),
                        _buildMetricCard(
                          title: tr.get('verified_accounts'),
                          value: '$verifiedCount',
                          icon: Icons.verified_rounded,
                          color: AppColors.accent,
                          isDark: isDark,
                        ),
                        const Gap(10),
                        _buildMetricCard(
                          title: tr.get('pro_subscribers'),
                          value: '$proCount',
                          icon: Icons.workspace_premium_rounded,
                          color: Colors.amber,
                          isDark: isDark,
                        ),
                      ],
                    ),
                    const Gap(24),

                    // Special Admin Notifications System Queue
                    _buildAdminNotificationsQueue(isDark),
                    const Gap(24),

                    // iHappy Push Notification Live Tester
                    _buildIHappyNotificationTester(isDark),
                    const Gap(24),

                    // Search Bar
                    TextField(
                      controller: _searchController,
                      onChanged: (val) => setState(() => _searchQuery = val),
                      decoration: InputDecoration(
                        hintText: tr.get('search_users_placeholder'),
                        prefixIcon: const Icon(Icons.search_rounded),
                        filled: true,
                        fillColor: isDark ? AppColors.darkSurface : Colors.grey.shade100,
                        border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
                      ),
                    ),
                    const Gap(20),

                    // Users Table Header
                    Row(
                      children: [
                        Expanded(
                          child: Text(
                            'Utilizadores Registados (${filteredUsers.length}) — Clica para Ver Detalhes 🔍',
                            style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold),
                            overflow: TextOverflow.ellipsis,
                          ),
                        ),
                      ],
                    ),
                    const Gap(12),

                    // Users List View / Table
                    if (filteredUsers.isEmpty)
                      Container(
                        padding: const EdgeInsets.all(30),
                        alignment: Alignment.center,
                        child: const Text('Nenhum utilizador encontrado com esta pesquisa.'),
                      )
                    else
                      ListView.builder(
                        shrinkWrap: true,
                        physics: const NeverScrollableScrollPhysics(),
                        itemCount: filteredUsers.length,
                        itemBuilder: (context, index) {
                          final user = filteredUsers[index];

                          return Card(
                            margin: const EdgeInsets.only(bottom: 12),
                            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(18)),
                            child: ListTile(
                              contentPadding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                              onTap: () => _showAdminUserInspector(user),
                              leading: ClipRRect(
                                borderRadius: BorderRadius.circular(24),
                                child: SafeImage(
                                  url: user.photoUrls.isNotEmpty ? user.photoUrls.first : null,
                                  width: 48,
                                  height: 48,
                                  fallbackName: user.name,
                                ),
                              ),
                              title: Row(
                                children: [
                                  Expanded(
                                    child: Text(
                                      '${user.name}, ${user.age}',
                                      style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
                                      overflow: TextOverflow.ellipsis,
                                    ),
                                  ),
                                  if (user.isVerified) ...[
                                    const Gap(4),
                                    const Icon(Icons.verified_rounded, size: 16, color: AppColors.accent),
                                  ],
                                ],
                              ),
                              subtitle: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Text(
                                    '${user.displayEmail} • ${user.authMethod}',
                                    style: const TextStyle(fontSize: 12, color: Colors.grey),
                                    maxLines: 1,
                                    overflow: TextOverflow.ellipsis,
                                  ),
                                  const Gap(4),
                                  Row(
                                    children: [
                                      Container(
                                        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                                        decoration: BoxDecoration(
                                          color: user.isProActive
                                              ? AppColors.accent.withValues(alpha: 0.2)
                                              : Colors.grey.shade200,
                                          borderRadius: BorderRadius.circular(8),
                                        ),
                                        child: Text(
                                          user.isProActive ? '👑 SparkMatch Pro' : 'Gratuito',
                                          style: TextStyle(
                                            fontSize: 11,
                                            fontWeight: FontWeight.bold,
                                            color: user.isProActive ? AppColors.accent : Colors.grey.shade700,
                                          ),
                                        ),
                                      ),
                                    ],
                                  ),
                                ],
                              ),
                              trailing: Row(
                                mainAxisSize: MainAxisSize.min,
                                children: [
                                  IconButton(
                                    constraints: const BoxConstraints(),
                                    padding: const EdgeInsets.all(6),
                                    tooltip: 'Iniciar Conversa de Suporte 💬',
                                    icon: const Icon(Icons.chat_bubble_outline_rounded, color: AppColors.primary, size: 20),
                                    onPressed: () => _startSupportChatWithUser(user),
                                  ),
                                  const Gap(4),
                                  IconButton(
                                    constraints: const BoxConstraints(),
                                    padding: const EdgeInsets.all(6),
                                    tooltip: 'Inspecionar Perfil 🔍',
                                    icon: const Icon(Icons.manage_accounts_rounded, color: AppColors.accent, size: 22),
                                    onPressed: () => _showAdminUserInspector(user),
                                  ),
                                ],
                              ),
                            ),
                          );
                        },
                      ),
                  ],
                ),
              );
            },
          ),
        ),
      ),
    );
  }

  Widget _buildAdminNotificationsQueue(bool isDark) {
    return StreamBuilder<QuerySnapshot>(
      stream: FirebaseFirestore.instance.collection('admin_notifications').snapshots(),
      builder: (context, snapshot) {
        final docs = (snapshot.data?.docs ?? []).where((doc) {
          final data = doc.data() as Map<String, dynamic>? ?? {};
          final status = data['status'] as String? ?? 'pending';
          return status != 'completed' && status != 'dismissed';
        }).toList();

        // Sort by createdAt descending
        docs.sort((a, b) {
          final aData = a.data() as Map<String, dynamic>? ?? {};
          final bData = b.data() as Map<String, dynamic>? ?? {};
          final aTime = (aData['createdAt'] as Timestamp?)?.toDate() ?? DateTime.fromMillisecondsSinceEpoch(0);
          final bTime = (bData['createdAt'] as Timestamp?)?.toDate() ?? DateTime.fromMillisecondsSinceEpoch(0);
          return bTime.compareTo(aTime);
        });

        return Container(
          padding: const EdgeInsets.all(16),
          decoration: BoxDecoration(
            color: isDark ? AppColors.darkSurfaceVariant : Colors.amber.shade50,
            borderRadius: BorderRadius.circular(20),
            border: Border.all(color: Colors.amber.shade400, width: 1.5),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Expanded(
                    child: Row(
                      children: [
                        Icon(Icons.notifications_active_rounded, color: Colors.amber.shade700),
                        const Gap(8),
                        Expanded(
                          child: Text(
                            'Notificações Super Admin 👑',
                            style: TextStyle(fontWeight: FontWeight.bold, fontSize: 15, color: Colors.amber.shade700),
                            overflow: TextOverflow.ellipsis,
                          ),
                        ),
                      ],
                    ),
                  ),
                  const Gap(8),
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                    decoration: BoxDecoration(
                      color: Colors.amber.shade800,
                      borderRadius: BorderRadius.circular(12),
                    ),
                    child: Text(
                      '${docs.length} pendente(s)',
                      style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 12),
                    ),
                  ),
                ],
              ),
              const Gap(8),
              Text(
                'Solicitações de utilizadores, comprovativos de transferência e novos registos sincronizados em tempo real no Firestore:',
                style: TextStyle(fontSize: 12, color: isDark ? Colors.white70 : Colors.black87, height: 1.3),
              ),
              const Gap(14),

              if (docs.isEmpty)
                Container(
                  padding: const EdgeInsets.all(16),
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    color: isDark ? AppColors.darkSurface : Colors.white,
                    borderRadius: BorderRadius.circular(14),
                  ),
                  child: Column(
                    children: [
                      Text(
                        'Sem notificações pendentes de momento no Firebase! Tudo em dia. ✅',
                        style: TextStyle(fontWeight: FontWeight.bold, color: Colors.green.shade400, fontSize: 13),
                        textAlign: TextAlign.center,
                      ),
                      const Gap(10),
                      OutlinedButton.icon(
                        onPressed: _createTestAdminNotification,
                        icon: const Icon(Icons.add_alert_rounded, size: 16),
                        label: const Text('Criar Notificação de Teste no Firestore 🧪', style: TextStyle(fontSize: 12)),
                        style: OutlinedButton.styleFrom(
                          foregroundColor: Colors.amber.shade700,
                          side: BorderSide(color: Colors.amber.shade700),
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                        ),
                      ),
                    ],
                  ),
                )
              else
                ListView.separated(
                  shrinkWrap: true,
                  physics: const NeverScrollableScrollPhysics(),
                  itemCount: docs.length,
                  separatorBuilder: (context, index) => const Gap(10),
                  itemBuilder: (context, index) {
                    final itemDoc = docs[index];
                    final item = itemDoc.data() as Map<String, dynamic>? ?? {};
                    final String notifId = itemDoc.id;
                    final String userStr = item['user'] as String? ?? 'Utilizador';
                    final String userId = item['userId'] as String? ?? '';
                    final String title = item['title'] as String? ?? '';
                    final String details = item['details'] as String? ?? '';
                    final String email = item['email'] as String? ?? '';
                    final String authMethod = item['authMethod'] as String? ?? 'E-mail & Senha ✉️';
                    final String type = item['type'] as String? ?? 'general';
                    final int planMonths = (item['planMonths'] as num?)?.toInt() ?? 1;

                    final targetUser = UserProfile(
                      id: userId.isNotEmpty ? userId : 'user_$index',
                      name: userStr,
                      age: 25,
                      country: 'Moçambique 🇲🇿',
                      city: 'Maputo',
                      bio: 'Perfil sob atendimento do Super Admin',
                      intention: 'Relacionamento Sério 💍',
                      photoUrls: const [
                        'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=800&auto=format&fit=crop&q=80',
                      ],
                      email: email,
                      authMethod: authMethod,
                      createdAt: DateTime.now(),
                    );

                    return Container(
                      padding: const EdgeInsets.all(14),
                      decoration: BoxDecoration(
                        color: isDark ? AppColors.darkSurface : Colors.white,
                        borderRadius: BorderRadius.circular(16),
                        boxShadow: [
                          BoxShadow(
                            color: Colors.black.withValues(alpha: 0.04),
                            blurRadius: 6,
                            offset: const Offset(0, 2),
                          ),
                        ],
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            mainAxisAlignment: MainAxisAlignment.spaceBetween,
                            children: [
                              Expanded(
                                child: Text(
                                  title,
                                  style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14),
                                ),
                              ),
                              IconButton(
                                icon: const Icon(Icons.close_rounded, size: 18, color: Colors.grey),
                                tooltip: 'Descartar notificação',
                                onPressed: () => _dismissNotification(notifId),
                              ),
                            ],
                          ),
                          const Gap(4),
                          Text(
                            '👤 Utilizador: $userStr ($email) • $authMethod',
                            style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: AppColors.primary),
                          ),
                          const Gap(2),
                          Text(
                            details,
                            style: const TextStyle(fontSize: 12, color: Colors.grey),
                          ),
                          const Gap(10),

                          // Action Buttons depending on Notification Type
                          Wrap(
                            spacing: 8,
                            runSpacing: 8,
                            children: [
                              if (type == 'payment_proof') ...[
                                ElevatedButton.icon(
                                  onPressed: () async {
                                    await _updateProSubscription(targetUser, planMonths);
                                    await _completeNotification(notifId);
                                  },
                                  style: ElevatedButton.styleFrom(
                                    backgroundColor: AppColors.accent,
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                                  ),
                                  icon: const Icon(Icons.check_circle_rounded, color: Colors.white, size: 16),
                                  label: Text(
                                    'Aprovar Pro $planMonths Mês/Meses 👑',
                                    style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 12),
                                  ),
                                ),
                                OutlinedButton.icon(
                                  onPressed: () => _startSupportChatWithUser(targetUser),
                                  style: OutlinedButton.styleFrom(
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                                  ),
                                  icon: const Icon(Icons.chat_bubble_rounded, color: AppColors.primary, size: 16),
                                  label: const Text(
                                    'Abrir Chat 💬',
                                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 12),
                                  ),
                                ),
                              ] else if (type == 'new_user') ...[
                                ElevatedButton.icon(
                                  onPressed: () => _showAdminUserInspector(targetUser),
                                  style: ElevatedButton.styleFrom(
                                    backgroundColor: AppColors.primary,
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                                  ),
                                  icon: const Icon(Icons.manage_accounts_rounded, color: Colors.white, size: 16),
                                  label: const Text(
                                    'Inspecionar 🔍',
                                    style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 12),
                                  ),
                                ),
                                OutlinedButton.icon(
                                  onPressed: () => _startSupportChatWithUser(targetUser),
                                  style: OutlinedButton.styleFrom(
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                                  ),
                                  icon: const Icon(Icons.waving_hand_rounded, color: Colors.amber, size: 16),
                                  label: const Text(
                                    'Enviar Boas-Vindas 💬',
                                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 12),
                                  ),
                                ),
                                OutlinedButton.icon(
                                  onPressed: () => _completeNotification(notifId),
                                  style: OutlinedButton.styleFrom(
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                                  ),
                                  icon: const Icon(Icons.done_all_rounded, color: Colors.green, size: 16),
                                  label: const Text(
                                    'Marcar Visto ✅',
                                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 12),
                                  ),
                                ),
                              ] else ...[
                                ElevatedButton.icon(
                                  onPressed: () => _startSupportChatWithUser(targetUser),
                                  style: ElevatedButton.styleFrom(
                                    backgroundColor: AppColors.primary,
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                                  ),
                                  icon: const Icon(Icons.support_agent_rounded, color: Colors.white, size: 16),
                                  label: const Text(
                                    'Responder no Chat 💬',
                                    style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 12),
                                  ),
                                ),
                                OutlinedButton.icon(
                                  onPressed: () => _completeNotification(notifId),
                                  style: OutlinedButton.styleFrom(
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                                  ),
                                  icon: const Icon(Icons.done_all_rounded, color: Colors.green, size: 16),
                                  label: const Text(
                                    'Marcar Concluído ✅',
                                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 12),
                                  ),
                                ),
                              ],
                            ],
                          ),
                        ],
                      ),
                    );
                  },
                ),
            ],
          ),
        );
      },
    );
  }

  Widget _buildMetricCard({
    required String title,
    required String value,
    required IconData icon,
    required Color color,
    required bool isDark,
  }) {
    return Expanded(
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 12),
        decoration: BoxDecoration(
          color: isDark ? AppColors.darkSurface : Colors.white,
          borderRadius: BorderRadius.circular(18),
          border: Border.all(color: color.withValues(alpha: 0.35)),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(icon, color: color, size: 22),
            const Gap(8),
            FittedBox(
              fit: BoxFit.scaleDown,
              child: Text(
                value,
                style: TextStyle(fontSize: 20, fontWeight: FontWeight.w900, color: color),
              ),
            ),
            const Gap(3),
            Text(
              title,
              style: TextStyle(
                fontSize: 11,
                color: isDark ? Colors.white70 : Colors.black87,
                fontWeight: FontWeight.bold,
              ),
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildIHappyNotificationTester(bool isDark) {
    return Container(
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        color: isDark ? AppColors.darkSurface : Colors.white,
        borderRadius: BorderRadius.circular(20),
        border: Border.all(color: AppColors.primary.withValues(alpha: 0.3)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Row(
            children: [
              Icon(Icons.notifications_active_rounded, color: AppColors.primary, size: 22),
              Gap(8),
              Expanded(
                child: Text(
                  'Testador de Push Notifications 🔔',
                  style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                  overflow: TextOverflow.ellipsis,
                ),
              ),
            ],
          ),
          const Gap(4),
          Text(
            'Testa a resposta em tempo real e o surgimento do banner superior no app:',
            style: TextStyle(
              color: isDark ? Colors.white70 : Colors.black87,
              fontSize: 12,
              height: 1.3,
            ),
          ),
          const Gap(14),
          Wrap(
            spacing: 10,
            runSpacing: 10,
            children: [
              // 1. 🎵 Afinidade Cultural (CPLP)
              ElevatedButton.icon(
                onPressed: () {
                  ref.read(notificationServiceProvider).triggerCulturalAffinityNotification(
                        userName: 'Neuza',
                        sharedInterest: 'Kizomba & Marrabenta',
                        location: 'Maputo',
                        gender: 'Mulher',
                      );
                },
                style: ElevatedButton.styleFrom(
                  backgroundColor: const Color(0xFF8B5CF6), // Purple Violet
                  foregroundColor: Colors.white,
                ),
                icon: const Icon(Icons.music_note_rounded, size: 18),
                label: const Text('🎵 Afinidade Cultural ("Kizomba & Marrabenta")'),
              ),

              // 2. 👀 Curiosidade & Mistério
              ElevatedButton.icon(
                onPressed: () {
                  ref.read(notificationServiceProvider).triggerCuriosityMysteryNotification(
                        userName: 'Amanda',
                        location: 'Maputo',
                        gender: 'Mulher',
                      );
                },
                style: ElevatedButton.styleFrom(
                  backgroundColor: const Color(0xFFEC4899), // Pink
                  foregroundColor: Colors.white,
                ),
                icon: const Icon(Icons.visibility_rounded, size: 18),
                label: const Text('👀 Mistério ("30s a olhar para as tuas fotos")'),
              ),

              // 3. 💬 Anti-Vácuo & Quebra-Gelo
              ElevatedButton.icon(
                onPressed: () {
                  ref.read(notificationServiceProvider).triggerAntiVacuoChatNotification(
                        senderName: 'Carlos',
                        topic: 'última viagem',
                        gender: 'Homem',
                      );
                },
                style: ElevatedButton.styleFrom(
                  backgroundColor: const Color(0xFF0284C7), // Sky Blue
                  foregroundColor: Colors.white,
                ),
                icon: const Icon(Icons.chat_bubble_rounded, size: 18),
                label: const Text('💬 Anti-Vácuo ("Não deixes a conversa morrer")'),
              ),

              // 4. 📍 Picos de Atividade na Cidade
              ElevatedButton.icon(
                onPressed: () {
                  ref.read(notificationServiceProvider).triggerCityPeakWeekendNotification(
                        location: 'Maputo',
                      );
                },
                style: ElevatedButton.styleFrom(
                  backgroundColor: const Color(0xFFF97316), // Orange
                  foregroundColor: Colors.white,
                ),
                icon: const Icon(Icons.local_fire_department_rounded, size: 18),
                label: const Text('📍 Pico Local ("Maputo está a ferver hoje")'),
              ),

              // 5. 🎁 Gamificação & Recompensas
              ElevatedButton.icon(
                onPressed: () {
                  ref.read(notificationServiceProvider).triggerDailyRewardGamificationNotification();
                },
                style: ElevatedButton.styleFrom(
                  backgroundColor: const Color(0xFFEAB308), // Amber Gold
                  foregroundColor: Colors.white,
                ),
                icon: const Icon(Icons.auto_awesome_rounded, size: 18),
                label: const Text('✨ Bónus Diário ("Swipes renovados / Perfil em alta")'),
              ),

              // Psychological Hook: Profile Visit
              ElevatedButton.icon(
                onPressed: () {
                  ref.read(notificationServiceProvider).triggerProfileVisitHook(
                        visitorName: 'Adriana',
                        gender: 'Mulher',
                      );
                },
                style: ElevatedButton.styleFrom(
                  backgroundColor: const Color(0xFFE11D48), // Rose Red
                  foregroundColor: Colors.white,
                ),
                icon: const Icon(Icons.remove_red_eye_rounded, size: 18),
                label: const Text('Visita ("Adriana... diz olá!")'),
              ),

              // Match Celebration
              ElevatedButton.icon(
                onPressed: () {
                  ref.read(notificationServiceProvider).triggerNewMatchNotification(
                        matchUserName: 'Nayla',
                        matchId: 'test_match_123',
                        gender: 'Mulher',
                      );
                },
                style: ElevatedButton.styleFrom(
                  backgroundColor: AppColors.accent,
                  foregroundColor: Colors.white,
                ),
                icon: const Icon(Icons.celebration_rounded, size: 18),
                label: const Text('Alerta de Match 🎉'),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
