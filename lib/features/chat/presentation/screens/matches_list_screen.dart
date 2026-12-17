import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../../match/domain/models/match_model.dart';

import '../../../../core/utils/mock_seeder.dart';
import '../../../../core/localization/app_language_provider.dart';

class MatchesListScreen extends ConsumerStatefulWidget {
  const MatchesListScreen({super.key});

  @override
  ConsumerState<MatchesListScreen> createState() => _MatchesListScreenState();
}

class _MatchesListScreenState extends ConsumerState<MatchesListScreen> {
  List<MatchModel> _matches = [];
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadRealMatches();
  }

  Future<void> _loadRealMatches() async {
    final currentUid = FirebaseAuth.instance.currentUser?.uid ?? 'super_admin_salesio';

    try {
      final isAdminView = currentUid == 'super_admin_salesio' ||
          FirebaseAuth.instance.currentUser?.email == 'alves.rei.144@gmail.com';
      final matchesQuery = FirebaseFirestore.instance.collection('matches');
      final snap = await (isAdminView
              ? matchesQuery.get()
              : matchesQuery.where('userIds', arrayContains: currentUid).get());
      final realMatches = <MatchModel>[];
      final seenKeys = <String>{};

      for (var doc in snap.docs) {
        final data = doc.data();
        final userIds = List<String>.from(data['userIds'] ?? []);

        final matchesMe = userIds.contains(currentUid) ||
            currentUid == 'super_admin_salesio' ||
            FirebaseAuth.instance.currentUser?.email == 'alves.rei.144@gmail.com' ||
            doc.id.startsWith('admin_');

        if (matchesMe) {
          final otherUid = userIds.firstWhere(
            (id) => id != currentUid && id != 'alves.rei.144@gmail.com',
            orElse: () => doc.id.replaceFirst('admin_', ''),
          );

          if (otherUid.isNotEmpty) {
            UserProfile? otherUser;
            final userDoc = await FirebaseFirestore.instance.collection('users').doc(otherUid).get();
            if (userDoc.exists && userDoc.data() != null) {
              otherUser = UserProfile.fromMap(userDoc.data()!, userDoc.id);
            } else {
              final mockList = MockSeeder.seedProfiles();
              final foundInMock = mockList.where((p) => p.id == otherUid);
              if (foundInMock.isNotEmpty) {
                otherUser = foundInMock.first;
              } else {
                otherUser = UserProfile(
                  id: otherUid,
                  name: 'Utilizador ${otherUid.length > 5 ? otherUid.substring(0, 5) : otherUid}',
                  age: 24,
                  country: 'Moçambique',
                  city: 'Maputo',
                  bio: 'Perfil do SparkMatch',
                  intention: 'Relacionamento Sério',
                  likes: const [],
                  dislikes: const [],
                  photoUrls: const [],
                  createdAt: DateTime.now(),
                );
              }
            }

            final userKey = (otherUser.id.isNotEmpty && otherUser.id != 'user_current')
                ? otherUser.id
                : otherUser.name.toLowerCase().trim();

            if (!seenKeys.contains(userKey)) {
              seenKeys.add(userKey);
              realMatches.add(
                MatchModel(
                  id: doc.id,
                  userIds: [currentUid, otherUid],
                  otherUser: otherUser,
                  matchedAt: DateTime.now(),
                ),
              );
            }
          }
        }
      }

      if (mounted) {
        setState(() {
          _matches = realMatches;
          _isLoading = false;
        });
      }
    } catch (_) {
      if (mounted) setState(() => _isLoading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final tr = ref.watch(appTranslationsProvider);

    if (_isLoading) {
      return const Scaffold(
        body: Center(
          child: CircularProgressIndicator(color: AppColors.primary),
        ),
      );
    }

    return ResponsiveLayout(
      child: Scaffold(
        appBar: AppBar(
          leading: IconButton(
            icon: const Icon(Icons.arrow_back_ios_new_rounded),
            tooltip: tr.get('back_to_discovery'),
            onPressed: () {
              if (context.canPop()) {
                context.pop();
              } else {
                context.go('/discovery');
              }
            },
          ),
          title: Text('${tr.get('chat')} & ${tr.get('messages')} 💬'),
          centerTitle: true,
        ),
        body: _matches.isEmpty
            ? Center(
                child: Padding(
                  padding: const EdgeInsets.all(24),
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Icon(
                        Icons.favorite_outline_rounded,
                        size: 64,
                        color: AppColors.primary.withValues(alpha: 0.5),
                      ),
                      const Gap(16),
                      Text(
                        tr.get('no_matches_yet'),
                        style: theme.textTheme.titleLarge?.copyWith(fontWeight: FontWeight.bold),
                      ),
                      const Gap(8),
                      Text(
                        tr.get('explore_profiles_sub'),
                        textAlign: TextAlign.center,
                        style: theme.textTheme.bodyMedium?.copyWith(color: Colors.grey),
                      ),
                      const Gap(24),
                      ElevatedButton.icon(
                        onPressed: () => context.go('/discovery'),
                        style: ElevatedButton.styleFrom(
                          backgroundColor: AppColors.primary,
                          padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 14),
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
                        ),
                        icon: const Icon(Icons.explore_rounded, color: Colors.white),
                        label: Text('${tr.get('explore_profiles')} 🚀', style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
                      ),
                    ],
                  ),
                ),
              )
            : ListView.builder(
                padding: const EdgeInsets.all(16),
                itemCount: _matches.length,
                itemBuilder: (context, index) {
                  final match = _matches[index];
                  final user = match.otherUser;

                  return Card(
                    margin: const EdgeInsets.only(bottom: 12),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
                    child: ListTile(
                      contentPadding: const EdgeInsets.all(12),
                      leading: SafeImage(
                        url: user.photoUrls.isNotEmpty ? user.photoUrls.first : null,
                        width: 56,
                        height: 56,
                        borderRadius: BorderRadius.circular(28),
                        fallbackName: user.name,
                      ),
                      title: Text(
                        '${user.name}, ${user.age}',
                        style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                      ),
                      subtitle: Text('${user.city}, ${user.country}'),
                      trailing: ElevatedButton(
                        onPressed: () => context.go('/chat/${match.id}'),
                        style: ElevatedButton.styleFrom(
                          backgroundColor: AppColors.primary,
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                        ),
                        child: Text(tr.get('start_chat'), style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
                      ),
                    ),
                  );
                },
              ),
      ),
    );
  }
}
