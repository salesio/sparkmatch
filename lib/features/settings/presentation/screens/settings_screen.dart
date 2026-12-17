import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:google_sign_in/google_sign_in.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/localization/app_language_provider.dart';
import '../../../discovery/presentation/controllers/discovery_controller.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../profile/domain/models/user_profile.dart';

class SettingsScreen extends ConsumerStatefulWidget {
  const SettingsScreen({super.key});

  @override
  ConsumerState<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends ConsumerState<SettingsScreen> {
  bool _matchNotifications = true;
  bool _messageNotifications = true;
  bool _isAccountPaused = false;

  void _showAdminProActivationDialog() {
    final tr = ref.read(appTranslationsProvider);
    final userIdController = TextEditingController(text: 'user_current');
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        title: Row(
          children: [
            const Icon(Icons.stars_rounded, color: AppColors.accent),
            const Gap(10),
            Text(tr.get('admin_manual_pro')),
          ],
        ),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              tr.get('pro_perks_subtitle'),
              style: const TextStyle(fontSize: 13),
            ),
            const Gap(16),
            TextField(
              controller: userIdController,
              decoration: InputDecoration(
                labelText: 'User ID / Email',
                filled: true,
                border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
              ),
            ),
          ],
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: Text(tr.get('cancel')),
          ),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: AppColors.accent),
            onPressed: () {
              ref.read(discoveryControllerProvider.notifier).unlockPremiumSubscription();
              Navigator.pop(context);
              ScaffoldMessenger.of(context).showSnackBar(
                SnackBar(
                  content: Text('${tr.get('pro_active')} ⭐'),
                  backgroundColor: AppColors.accent,
                ),
              );
            },
            child: Text(tr.get('confirm_action')),
          ),
        ],
      ),
    );
  }

  void _handleLogout() {
    final tr = ref.read(appTranslationsProvider);
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        title: Row(
          children: [
            const Icon(Icons.logout_rounded, color: AppColors.primary),
            const Gap(10),
            Text(tr.get('logout_title')),
          ],
        ),
        content: Text(
          tr.get('logout_confirm'),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: Text(tr.get('cancel')),
          ),
          ElevatedButton(
            onPressed: () async {
              final messenger = ScaffoldMessenger.of(context);
              final router = GoRouter.of(context);
              Navigator.pop(context);
              try {
                await FirebaseAuth.instance.signOut();
                final googleSignIn = GoogleSignIn();
                if (await googleSignIn.isSignedIn()) {
                  await googleSignIn.signOut();
                  await googleSignIn.disconnect();
                }
              } catch (_) {}
              router.go('/welcome');
              messenger.showSnackBar(
                SnackBar(content: Text('${tr.get('logout')} 👋')),
              );
            },
            child: Text(tr.get('logout')),
          ),
        ],
      ),
    );
  }

  void _confirmDeleteAccount() {
    final tr = ref.read(appTranslationsProvider);
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        title: Row(
          children: [
            const Icon(Icons.warning_amber_rounded, color: AppColors.passRed),
            const Gap(10),
            Text(tr.get('delete_account')),
          ],
        ),
        content: Text(
          tr.get('delete_account_confirm'),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: Text(tr.get('cancel')),
          ),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: AppColors.passRed),
            onPressed: () async {
              Navigator.pop(context);

              // Show loading dialog while purging data and deleting auth account
              showDialog(
                context: context,
                barrierDismissible: false,
                builder: (loadingCtx) => PopScope(
                  canPop: false,
                  child: Center(
                    child: Card(
                      color: AppColors.darkSurface,
                      child: Padding(
                        padding: const EdgeInsets.all(24.0),
                        child: Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            const CircularProgressIndicator(color: AppColors.passRed),
                            const Gap(16),
                            Text(
                              tr.get('deleting_account_progress'),
                              style: const TextStyle(color: Colors.white, fontSize: 14),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),
              );

              final navigator = Navigator.of(context, rootNavigator: true);
              final messenger = ScaffoldMessenger.of(context);
              final router = GoRouter.of(context);

              try {
                await ref.read(profileRepositoryProvider).deleteAccount();
              } catch (_) {}

              if (mounted) {
                navigator.pop(); // dismiss loading
                router.go('/welcome');
                messenger.showSnackBar(
                  SnackBar(
                    content: Text(tr.get('account_deleted_success')),
                    backgroundColor: AppColors.passRed,
                  ),
                );
              }
            },
            child: Text(tr.get('delete_permanent')),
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
    final currentLocale = ref.watch(appLocaleProvider);
    final discoveryState = ref.watch(discoveryControllerProvider);
    final userPrefs = ref.watch(userPreferencesProvider);
    final currentUser = ref.watch(currentUserNotifierProvider);
    final authEmail = FirebaseAuth.instance.currentUser?.email;
    final isSuperAdmin = currentUser.isSuperAdmin ||
        currentUser.email == 'alves.rei.144@gmail.com' ||
        authEmail == 'alves.rei.144@gmail.com' ||
        currentUser.name.toLowerCase().contains('salésio machava') ||
        currentUser.name.toLowerCase().contains('salesio machava');
    final screenWidth = MediaQuery.of(context).size.width;
    final isDesktop = screenWidth > 800;
    final currentLookingFor = userPrefs.lookingForGender ??
        currentUser.lookingForGender ??
        'everyone';

    final lookingForOptions = [
      {'key': 'women', 'label': tr.get('women')},
      {'key': 'men', 'label': tr.get('men')},
      {'key': 'everyone', 'label': tr.get('everyone')},
    ];

    if (isDesktop) {
      return ResponsiveLayout(
        child: Scaffold(
          appBar: AppBar(
            automaticallyImplyLeading: false,
            title: Text(tr.get('settings_title')),
          ),
          body: SingleChildScrollView(
            padding: const EdgeInsets.all(20),
            child: Column(
              children: [
                // Top Premium Status Banner
                Container(
                  padding: const EdgeInsets.all(20),
                  decoration: BoxDecoration(
                    gradient: AppColors.primaryGradient,
                    borderRadius: BorderRadius.circular(24),
                  ),
                  child: Row(
                    children: [
                      const Icon(Icons.workspace_premium_rounded, color: Colors.white, size: 40),
                      const Gap(16),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              discoveryState.isPremiumSubscriber ? tr.get('pro_active') : tr.get('pro_free'),
                              style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 18),
                            ),
                            Text(
                              discoveryState.isPremiumSubscriber
                                  ? tr.get('pro_perks_subtitle')
                                  : tr.get('free_swipes_left'),
                              style: TextStyle(color: Colors.white.withValues(alpha: 0.9), fontSize: 13),
                            ),
                          ],
                        ),
                      ),
                      ElevatedButton(
                        style: ElevatedButton.styleFrom(
                          backgroundColor: Colors.white,
                          foregroundColor: AppColors.primary,
                          padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 12),
                        ),
                        onPressed: () => context.push('/premium'),
                        child: Text(discoveryState.isPremiumSubscriber ? tr.get('manage') : tr.get('upgrade_pro')),
                      ),
                    ],
                  ),
                ),
                const Gap(24),

                // 2-Column Settings Dashboard
                Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    // Left Column: Language & Search Filters
                    Expanded(
                      child: Container(
                        padding: const EdgeInsets.all(20),
                        decoration: BoxDecoration(
                          color: isDark ? AppColors.darkSurface : Colors.white,
                          borderRadius: BorderRadius.circular(24),
                          border: Border.all(
                            color: isDark ? Colors.white10 : Colors.grey.shade200,
                          ),
                        ),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(tr.get('language_region'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                            const Gap(10),
                            Container(
                              padding: const EdgeInsets.symmetric(horizontal: 14),
                              decoration: BoxDecoration(
                                color: isDark ? const Color(0xFF1E1E2C) : Colors.grey.shade100,
                                borderRadius: BorderRadius.circular(16),
                              ),
                              child: DropdownButtonHideUnderline(
                                child: DropdownButton<String>(
                                  value: AppTranslations.supportedLanguages.any((l) => l.code == currentLocale.languageCode)
                                      ? currentLocale.languageCode
                                      : 'en',
                                  isExpanded: true,
                                  dropdownColor: isDark ? const Color(0xFF1E1E2C) : Colors.white,
                                  items: AppTranslations.supportedLanguages.map((lang) {
                                    return DropdownMenuItem(value: lang.code, child: Text(lang.displayName));
                                  }).toList(),
                                  onChanged: (val) {
                                    if (val != null) {
                                      ref.read(appLocaleProvider.notifier).setLanguageCode(val);
                                    }
                                  },
                                ),
                              ),
                            ),
                            const Gap(24),

                            Text(tr.get('looking_for_title'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                            const Gap(10),
                            Wrap(
                              spacing: 8,
                              runSpacing: 8,
                              children: lookingForOptions.map((opt) {
                                final isSelected = opt['key'] == 'women'
                                    ? UserProfile.isFemaleGender(currentLookingFor)
                                    : (opt['key'] == 'men'
                                        ? UserProfile.isMaleGender(currentLookingFor)
                                        : (!UserProfile.isFemaleGender(currentLookingFor) && !UserProfile.isMaleGender(currentLookingFor)));
                                return ChoiceChip(
                                  label: Text(opt['label']!, style: TextStyle(fontWeight: isSelected ? FontWeight.bold : FontWeight.normal, color: isSelected ? Colors.white : null)),
                                  selected: isSelected,
                                  selectedColor: AppColors.primary,
                                  onSelected: (selected) {
                                    if (selected) {
                                      ref.read(userPreferencesProvider.notifier).state = userPrefs.copyWith(lookingForGender: opt['label']);
                                      ref.read(currentUserNotifierProvider.notifier).updateProfile(currentUser.copyWith(lookingForGender: opt['label']));
                                    }
                                  },
                                );
                              }).toList(),
                            ),
                            const Gap(24),

                            Row(
                              mainAxisAlignment: MainAxisAlignment.spaceBetween,
                              children: [
                                Text(tr.get('search_radius'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                                Text('${userPrefs.distanceKm.round()} km', style: const TextStyle(fontWeight: FontWeight.bold, color: AppColors.primary)),
                              ],
                            ),
                            Slider(
                              value: userPrefs.distanceKm,
                              min: 1,
                              max: 100,
                              activeColor: AppColors.primary,
                              onChanged: (val) {
                                ref.read(userPreferencesProvider.notifier).state = userPrefs.copyWith(distanceKm: val);
                              },
                            ),
                            const Gap(20),

                            Row(
                              mainAxisAlignment: MainAxisAlignment.spaceBetween,
                              children: [
                                Text(tr.get('age_range_preferred'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                                Text('${userPrefs.minAge} - ${userPrefs.maxAge} ${tr.get('years_old')}', style: const TextStyle(fontWeight: FontWeight.bold, color: AppColors.primary)),
                              ],
                            ),
                            RangeSlider(
                              values: RangeValues(userPrefs.minAge.toDouble(), userPrefs.maxAge.toDouble()),
                              min: 18,
                              max: 65,
                              activeColor: AppColors.primary,
                              onChanged: (val) {
                                ref.read(userPreferencesProvider.notifier).state = userPrefs.copyWith(
                                  minAge: val.start.round(),
                                  maxAge: val.end.round(),
                                );
                              },
                            ),
                          ],
                        ),
                      ),
                    ),
                    const Gap(20),

                    // Right Column: Notifications, Admin Tools & Account Management
                    Expanded(
                      child: Container(
                        padding: const EdgeInsets.all(20),
                        decoration: BoxDecoration(
                          color: isDark ? AppColors.darkSurface : Colors.white,
                          borderRadius: BorderRadius.circular(24),
                          border: Border.all(
                            color: isDark ? Colors.white10 : Colors.grey.shade200,
                          ),
                        ),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(tr.get('push_notifications'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                            const Gap(8),
                            ListTile(
                              contentPadding: EdgeInsets.zero,
                              leading: Container(
                                padding: const EdgeInsets.all(8),
                                decoration: BoxDecoration(
                                  color: AppColors.primary.withValues(alpha: 0.12),
                                  shape: BoxShape.circle,
                                ),
                                child: const Icon(Icons.notifications_active_rounded, color: AppColors.primary, size: 20),
                              ),
                              title: Text(tr.get('notification_center'), style: const TextStyle(fontWeight: FontWeight.w600)),
                              subtitle: Text(tr.get('notification_center_sub')),
                              trailing: const Icon(Icons.arrow_forward_ios_rounded, size: 16),
                              onTap: () => context.push('/notifications'),
                            ),
                            const Gap(6),
                            SwitchListTile(
                              activeTrackColor: AppColors.primary,
                              title: Text(tr.get('new_matches')),
                              subtitle: Text(tr.get('new_matches_sub')),
                              value: _matchNotifications,
                              onChanged: (val) => setState(() => _matchNotifications = val),
                            ),
                            SwitchListTile(
                              activeTrackColor: AppColors.primary,
                              title: Text(tr.get('new_messages')),
                              subtitle: Text(tr.get('new_messages_sub')),
                              value: _messageNotifications,
                              onChanged: (val) => setState(() => _messageNotifications = val),
                            ),
                            const Divider(height: 24),

                            Text(
                              isSuperAdmin ? '${tr.get('account_management')} & Admin' : tr.get('account_management'),
                              style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold),
                            ),
                            const Gap(8),
                            SwitchListTile(
                              activeTrackColor: AppColors.secondary,
                              title: Text(tr.get('pause_account')),
                              subtitle: Text(tr.get('pause_account_sub')),
                              value: _isAccountPaused,
                              onChanged: (val) => setState(() => _isAccountPaused = val),
                            ),
                            if (isSuperAdmin) ...[
                              const Gap(14),
                              // Admin Account Management Dashboard Button
                              Container(
                                width: double.infinity,
                                decoration: BoxDecoration(
                                  gradient: AppColors.primaryGradient,
                                  borderRadius: BorderRadius.circular(16),
                                  boxShadow: [
                                    BoxShadow(
                                      color: AppColors.primary.withValues(alpha: 0.25),
                                      blurRadius: 10,
                                      offset: const Offset(0, 4),
                                    ),
                                  ],
                                ),
                                child: ElevatedButton.icon(
                                  style: ElevatedButton.styleFrom(
                                    backgroundColor: Colors.transparent,
                                    shadowColor: Colors.transparent,
                                    foregroundColor: Colors.white,
                                    padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 16),
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                                  ),
                                  onPressed: () => context.push('/admin'),
                                  icon: const Icon(Icons.admin_panel_settings_rounded, size: 22),
                                  label: Flexible(
                                    child: Text(
                                      tr.get('admin_panel'),
                                      style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14),
                                      overflow: TextOverflow.ellipsis,
                                    ),
                                  ),
                                ),
                              ),
                              const Gap(12),

                              // Admin Pro Activation Button
                              OutlinedButton.icon(
                                style: OutlinedButton.styleFrom(
                                  foregroundColor: AppColors.accent,
                                  side: const BorderSide(color: AppColors.accent, width: 2),
                                  padding: const EdgeInsets.symmetric(vertical: 14),
                                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                                ),
                                onPressed: _showAdminProActivationDialog,
                                icon: const Icon(Icons.stars_rounded),
                                label: Text(
                                  tr.get('admin_manual_pro'),
                                  style: const TextStyle(fontWeight: FontWeight.bold),
                                ),
                              ),
                            ],
                            const Gap(12),

                            OutlinedButton.icon(
                              style: OutlinedButton.styleFrom(
                                foregroundColor: AppColors.primary,
                                side: const BorderSide(color: AppColors.primary, width: 2),
                                padding: const EdgeInsets.symmetric(vertical: 14),
                                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                              ),
                              onPressed: _handleLogout,
                              icon: const Icon(Icons.logout_rounded),
                              label: Text(
                                tr.get('logout'),
                                style: const TextStyle(fontWeight: FontWeight.bold),
                              ),
                            ),
                            const Gap(12),

                            OutlinedButton.icon(
                              style: OutlinedButton.styleFrom(
                                foregroundColor: AppColors.passRed,
                                side: const BorderSide(color: AppColors.passRed),
                                padding: const EdgeInsets.symmetric(vertical: 14),
                                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                              ),
                              onPressed: _confirmDeleteAccount,
                              icon: const Icon(Icons.delete_forever_rounded),
                              label: Text(tr.get('delete_account')),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ),
      );
    }

    // Mobile View Layout
    return ResponsiveLayout(
      child: Scaffold(
        appBar: AppBar(
          centerTitle: true,
          title: Text(tr.get('settings_title')),
          leading: IconButton(
            icon: const Icon(Icons.arrow_back_ios_new_rounded),
            tooltip: tr.get('back_btn'),
            onPressed: () {
              if (context.canPop()) {
                context.pop();
              } else {
                context.go('/discovery');
              }
            },
          ),
        ),
        body: ListView(
          padding: const EdgeInsets.all(20),
          children: [
            Container(
              padding: const EdgeInsets.all(18),
              decoration: BoxDecoration(
                gradient: AppColors.primaryGradient,
                borderRadius: BorderRadius.circular(20),
              ),
              child: Row(
                children: [
                  const Icon(Icons.workspace_premium_rounded, color: Colors.white, size: 36),
                  const Gap(14),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          discoveryState.isPremiumSubscriber ? tr.get('pro_active') : tr.get('pro_free'),
                          style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 16),
                        ),
                        Text(
                          discoveryState.isPremiumSubscriber
                              ? tr.get('pro_perks_subtitle')
                              : tr.get('free_swipes_left'),
                          style: TextStyle(color: Colors.white.withValues(alpha: 0.9), fontSize: 12),
                        ),
                      ],
                    ),
                  ),
                  ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: Colors.white,
                      foregroundColor: AppColors.primary,
                      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                    ),
                    onPressed: () => context.push('/premium'),
                    child: Text(discoveryState.isPremiumSubscriber ? tr.get('manage') : tr.get('upgrade_pro')),
                  ),
                ],
              ),
            ),
            const Gap(24),

            Text(tr.get('language_region'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
            const Gap(8),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 14),
              decoration: BoxDecoration(
                color: theme.cardColor,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: Colors.grey.shade300),
              ),
              child: DropdownButtonHideUnderline(
                child: DropdownButton<String>(
                  value: AppTranslations.supportedLanguages.any((l) => l.code == currentLocale.languageCode)
                      ? currentLocale.languageCode
                      : 'en',
                  isExpanded: true,
                  dropdownColor: isDark ? const Color(0xFF1E1E2C) : Colors.white,
                  items: AppTranslations.supportedLanguages.map((lang) {
                    return DropdownMenuItem(value: lang.code, child: Text(lang.displayName));
                  }).toList(),
                  onChanged: (val) {
                    if (val != null) {
                      ref.read(appLocaleProvider.notifier).setLanguageCode(val);
                    }
                  },
                ),
              ),
            ),
            const Gap(24),

            Text(tr.get('looking_for_title'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
            const Gap(8),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: lookingForOptions.map((opt) {
                final isSelected = opt['key'] == 'women'
                    ? UserProfile.isFemaleGender(currentLookingFor)
                    : (opt['key'] == 'men'
                        ? UserProfile.isMaleGender(currentLookingFor)
                        : (!UserProfile.isFemaleGender(currentLookingFor) && !UserProfile.isMaleGender(currentLookingFor)));
                return ChoiceChip(
                  label: Text(opt['label']!, style: TextStyle(fontWeight: isSelected ? FontWeight.bold : FontWeight.normal, color: isSelected ? Colors.white : null)),
                  selected: isSelected,
                  selectedColor: AppColors.primary,
                  onSelected: (selected) {
                    if (selected) {
                      ref.read(userPreferencesProvider.notifier).state = userPrefs.copyWith(lookingForGender: opt['label']);
                      ref.read(currentUserNotifierProvider.notifier).updateProfile(currentUser.copyWith(lookingForGender: opt['label']));
                    }
                  },
                );
              }).toList(),
            ),
            const Gap(24),

            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(tr.get('search_radius'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                Text('${userPrefs.distanceKm.round()} km', style: const TextStyle(fontWeight: FontWeight.bold, color: AppColors.primary)),
              ],
            ),
            Slider(
              value: userPrefs.distanceKm,
              min: 1,
              max: 100,
              activeColor: AppColors.primary,
              onChanged: (val) {
                ref.read(userPreferencesProvider.notifier).state = userPrefs.copyWith(distanceKm: val);
              },
            ),
            const Gap(16),

            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(tr.get('age_range_preferred'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                Text('${userPrefs.minAge} - ${userPrefs.maxAge} ${tr.get('years_old')}', style: const TextStyle(fontWeight: FontWeight.bold, color: AppColors.primary)),
              ],
            ),
            RangeSlider(
              values: RangeValues(userPrefs.minAge.toDouble(), userPrefs.maxAge.toDouble()),
              min: 18,
              max: 65,
              activeColor: AppColors.primary,
              onChanged: (val) {
                ref.read(userPreferencesProvider.notifier).state = userPrefs.copyWith(
                  minAge: val.start.round(),
                  maxAge: val.end.round(),
                );
              },
            ),
            const Divider(height: 32),

            Text(tr.get('push_notifications'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
            const Gap(8),
            ListTile(
              contentPadding: EdgeInsets.zero,
              leading: Container(
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: AppColors.primary.withValues(alpha: 0.12),
                  shape: BoxShape.circle,
                ),
                child: const Icon(Icons.notifications_active_rounded, color: AppColors.primary, size: 20),
              ),
              title: Text(tr.get('notification_center'), style: const TextStyle(fontWeight: FontWeight.w600)),
              subtitle: Text(tr.get('notification_center_sub')),
              trailing: const Icon(Icons.arrow_forward_ios_rounded, size: 16),
              onTap: () => context.push('/notifications'),
            ),
            const Gap(6),
            SwitchListTile(
              activeTrackColor: AppColors.primary,
              title: Text(tr.get('new_matches')),
              subtitle: Text(tr.get('new_matches_sub')),
              value: _matchNotifications,
              onChanged: (val) => setState(() => _matchNotifications = val),
            ),
            SwitchListTile(
              activeTrackColor: AppColors.primary,
              title: Text(tr.get('new_messages')),
              subtitle: Text(tr.get('new_messages_sub')),
              value: _messageNotifications,
              onChanged: (val) => setState(() => _messageNotifications = val),
            ),
            const Divider(height: 32),

            Text(
              isSuperAdmin ? '${tr.get('account_management')} & Admin' : tr.get('account_management'),
              style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold),
            ),
            const Gap(8),
            SwitchListTile(
              activeTrackColor: AppColors.secondary,
              title: Text(tr.get('pause_account')),
              subtitle: Text(tr.get('pause_account_sub')),
              value: _isAccountPaused,
              onChanged: (val) => setState(() => _isAccountPaused = val),
            ),
            if (isSuperAdmin) ...[
              const Gap(14),
              // Admin Account Management Dashboard Button
              Container(
                width: double.infinity,
                decoration: BoxDecoration(
                  gradient: AppColors.primaryGradient,
                  borderRadius: BorderRadius.circular(16),
                  boxShadow: [
                    BoxShadow(
                      color: AppColors.primary.withValues(alpha: 0.25),
                      blurRadius: 10,
                      offset: const Offset(0, 4),
                    ),
                  ],
                ),
                child: ElevatedButton.icon(
                  style: ElevatedButton.styleFrom(
                    backgroundColor: Colors.transparent,
                    shadowColor: Colors.transparent,
                    foregroundColor: Colors.white,
                    padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 16),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  ),
                  onPressed: () => context.push('/admin'),
                  icon: const Icon(Icons.admin_panel_settings_rounded, size: 22),
                  label: Flexible(
                    child: Text(
                      tr.get('admin_panel'),
                      style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14),
                      overflow: TextOverflow.ellipsis,
                    ),
                  ),
                ),
              ),
              const Gap(12),

              OutlinedButton.icon(
                style: OutlinedButton.styleFrom(
                  foregroundColor: AppColors.accent,
                  side: const BorderSide(color: AppColors.accent, width: 2),
                  padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 10),
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                ),
                onPressed: _showAdminProActivationDialog,
                icon: const Icon(Icons.stars_rounded),
                label: Flexible(
                  child: Text(
                    tr.get('admin_manual_pro'),
                    style: const TextStyle(fontWeight: FontWeight.bold),
                    overflow: TextOverflow.ellipsis,
                  ),
                ),
              ),
            ],
            const Gap(12),

            OutlinedButton.icon(
              style: OutlinedButton.styleFrom(
                foregroundColor: AppColors.primary,
                side: const BorderSide(color: AppColors.primary, width: 2),
                padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 10),
                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
              ),
              onPressed: _handleLogout,
              icon: const Icon(Icons.logout_rounded),
              label: Text(
                tr.get('logout'),
                style: const TextStyle(fontWeight: FontWeight.bold),
              ),
            ),
            const Gap(12),

            OutlinedButton.icon(
              style: OutlinedButton.styleFrom(
                foregroundColor: AppColors.passRed,
                side: const BorderSide(color: AppColors.passRed),
                padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 10),
                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
              ),
              onPressed: _confirmDeleteAccount,
              icon: const Icon(Icons.delete_forever_rounded),
              label: Text(tr.get('delete_account')),
            ),
          ],
        ),
      ),
    );
  }
}
