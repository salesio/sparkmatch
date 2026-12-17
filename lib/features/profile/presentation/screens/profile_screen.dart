import 'dart:async';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import 'package:flutter/foundation.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/constants/global_constants.dart';
import '../../../../core/constants/cplp_constants.dart';
import '../../../../core/services/media_service.dart';
import '../../../../core/services/web_file_picker_stub.dart'
    if (dart.library.html) '../../../../core/services/web_file_picker_web.dart';
import '../../../../core/widgets/safe_image.dart';
import 'package:firebase_auth/firebase_auth.dart';
import '../../data/repositories/profile_repository.dart';
import '../../domain/models/user_profile.dart';
import '../../../../core/localization/app_language_provider.dart';

class ProfileScreen extends ConsumerStatefulWidget {
  const ProfileScreen({super.key});

  @override
  ConsumerState<ProfileScreen> createState() => _ProfileScreenState();
}

class _ProfileScreenState extends ConsumerState<ProfileScreen> {
  bool _isEditing = false;
  bool _isSaving = false;
  bool _isUploading = false;
  final MediaService _mediaService = MediaService();

  // Controllers for Edit Mode
  late TextEditingController _nameController;
  late TextEditingController _ageController;
  late TextEditingController _bioController;
  late TextEditingController _statusNoteController;

  late String _selectedCountry;
  late String _selectedCity;
  late String _selectedIntention;
  late String _height;
  late String _education;
  late String _drinking;
  late String _smoking;
  late String _gender;
  late String _wantKids;
  late String _hasKids;
  late String _politics;
  late String _religion;
  late Set<String> _selectedLikes;
  late Set<String> _selectedDislikes;
  late List<String> _photoUrls;

  @override
  void initState() {
    super.initState();
    final user = ref.read(currentUserNotifierProvider);
    _initControllers(user);
  }

  void _initControllers(UserProfile user) {
    _nameController = TextEditingController(text: user.name);
    _ageController = TextEditingController(text: user.age.toString());
    _bioController = TextEditingController(text: user.bio);
    _statusNoteController = TextEditingController(text: user.statusNote ?? '');

    _selectedCountry = user.country.isNotEmpty ? user.country : 'Moçambique 🇲🇿';
    _selectedCity = user.city.isNotEmpty ? user.city : 'Maputo';
    _selectedIntention = user.intention.isNotEmpty ? user.intention : CPLPConstants.intentionTags.first;
    _height = user.height ?? '161 cm';
    _education = user.education ?? 'Graduate degree';
    _drinking = user.drinking ?? 'No';
    _smoking = user.smoking ?? 'No';
    _gender = user.gender ?? 'Woman';
    _wantKids = user.wantKids ?? 'Want kids';
    _hasKids = user.hasKids ?? "Don't have kids";
    _politics = user.politics ?? 'Moderate';
    _religion = user.religion ?? 'Christian';
    _selectedLikes = Set.from(user.likes);
    _selectedDislikes = Set.from(user.dislikes);
    _photoUrls = List.from(user.photoUrls);
  }

  @override
  void dispose() {
    _nameController.dispose();
    _ageController.dispose();
    _bioController.dispose();
    _statusNoteController.dispose();
    super.dispose();
  }

  void _handleUploadPhoto() {
    if (kIsWeb) {
      pickWebFileSynchronously((bytes, filename) async {
        setState(() => _isUploading = true);
        try {
          final currentUser = ref.read(currentUserNotifierProvider);
          final compressionResult = await _mediaService.compressImage(
            inputBytes: bytes,
            originalFilename: filename,
            targetMaxBytes: 120 * 1024,
          );
          final downloadUrl = await _mediaService.uploadUserPhoto(
            userId: currentUser.id,
            imageBytes: compressionResult.bytes,
          );

          if (mounted) {
            final updatedList = List<String>.from(_photoUrls)..add(downloadUrl);
            setState(() {
              _photoUrls = updatedList;
              _isUploading = false;
            });
            final updatedProfile = currentUser.copyWith(photoUrls: updatedList);
            await ref.read(currentUserNotifierProvider.notifier).updateProfile(updatedProfile);
            if (mounted) {
              ScaffoldMessenger.of(context).showSnackBar(
                const SnackBar(content: Text('Nova foto adicionada e guardada com sucesso! 🎉'), backgroundColor: AppColors.accent),
              );
            }
          }
        } catch (_) {
          if (mounted) setState(() => _isUploading = false);
        }
      });
      return;
    }

    _handleNativeUploadPhoto();
  }

  Future<void> _handleNativeUploadPhoto() async {
    setState(() => _isUploading = true);

    try {
      final fileData = await _mediaService.pickImageFileData();
      if (fileData != null) {
        final compressionResult = await _mediaService.compressImage(
          inputBytes: fileData.bytes,
          originalFilename: fileData.filename,
          targetMaxBytes: 120 * 1024,
        );

        final currentUser = ref.read(currentUserNotifierProvider);
        final downloadUrl = await _mediaService.uploadUserPhoto(
          userId: currentUser.id,
          imageBytes: compressionResult.bytes,
        );

        if (mounted) {
          final updatedList = List<String>.from(_photoUrls)..add(downloadUrl);
          setState(() {
            _photoUrls = updatedList;
          });
          final updatedProfile = currentUser.copyWith(photoUrls: updatedList);
          await ref.read(currentUserNotifierProvider.notifier).updateProfile(updatedProfile);
          if (mounted) {
            ScaffoldMessenger.of(context).showSnackBar(
              const SnackBar(content: Text('Nova foto adicionada e guardada com sucesso! 🎉'), backgroundColor: AppColors.accent),
            );
          }
        }
      }
    } catch (_) {
    } finally {
      if (mounted) setState(() => _isUploading = false);
    }
  }

  Future<void> _saveProfileChanges() async {
    final current = ref.read(currentUserNotifierProvider);
    final newName = _nameController.text.trim();
    final newAge = int.tryParse(_ageController.text.trim()) ?? current.age;
    final newBio = _bioController.text.trim();

    if (newName.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('O nome não pode estar vazio.')),
      );
      return;
    }

    setState(() => _isSaving = true);

    try {
      final authUid = FirebaseAuth.instance.currentUser?.uid;
      final realId = (authUid != null && authUid.isNotEmpty) ? authUid : current.id;

      final updatedProfile = current.copyWith(
        id: realId,
        name: newName,
        age: newAge,
        country: _selectedCountry,
        city: _selectedCity,
        bio: newBio,
        intention: _selectedIntention,
        likes: _selectedLikes.toList(),
        dislikes: _selectedDislikes.toList(),
        photoUrls: List.from(_photoUrls),
        height: _height,
        education: _education,
        drinking: _drinking,
        smoking: _smoking,
        gender: _gender,
        wantKids: _wantKids,
        hasKids: _hasKids,
        politics: _politics,
        religion: _religion,
        statusNote: _statusNoteController.text.trim(),
      );

      await ref.read(currentUserNotifierProvider.notifier).updateProfile(updatedProfile);

      if (mounted) {
        setState(() {
          _isEditing = false;
          _photoUrls = List.from(updatedProfile.photoUrls);
        });
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Perfil atualizado e guardado com sucesso! 💾✨'),
            backgroundColor: AppColors.accent,
          ),
        );
      }
    } catch (_) {
    } finally {
      if (mounted) setState(() => _isSaving = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final user = ref.watch(currentUserNotifierProvider);
    final tr = ref.watch(appTranslationsProvider);
    final screenWidth = MediaQuery.of(context).size.width;
    final isDesktop = screenWidth > 800;

    return ResponsiveLayout(
      child: Scaffold(
        appBar: AppBar(
          centerTitle: true,
          title: Text(_isEditing ? '${tr.get('edit_profile')} ✏️' : '${tr.get('my_profile')} 👤'),
          leading: isDesktop
              ? null
              : IconButton(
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
          actions: [
            if (!_isEditing)
              TextButton.icon(
                onPressed: () {
                  _initControllers(user);
                  setState(() => _isEditing = true);
                },
                icon: const Icon(Icons.edit_rounded, color: AppColors.primary),
                label: Text(tr.get('edit_profile'), style: const TextStyle(fontWeight: FontWeight.bold, color: AppColors.primary)),
              )
            else
              TextButton.icon(
                onPressed: _isSaving ? null : () => setState(() => _isEditing = false),
                icon: const Icon(Icons.close_rounded, color: Colors.grey),
                label: const Text('Cancel', style: TextStyle(color: Colors.grey)),
              ),
          ],
        ),
        body: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              if (!_isEditing) _buildViewProfile(theme, isDark, user) else _buildEditProfile(theme, isDark),
            ],
          ),
        ),
      ),
    );
  }

  // VIEW PROFILE MODE
  Widget _buildViewProfile(ThemeData theme, bool isDark, UserProfile user) {
    final tr = ref.watch(appTranslationsProvider);
    final mainPhoto = user.photoUrls.isNotEmpty
        ? user.photoUrls.first
        : 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=800&auto=format&fit=crop&q=80';

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        // Profile Header Card with Avatar & Pro Banner
        Container(
          padding: const EdgeInsets.all(20),
          decoration: BoxDecoration(
            color: isDark ? AppColors.darkSurface : Colors.white,
            borderRadius: BorderRadius.circular(24),
            border: Border.all(color: isDark ? Colors.white10 : Colors.grey.shade200),
          ),
          child: Row(
            children: [
              ClipRRect(
                borderRadius: BorderRadius.circular(20),
                child: SafeImage(url: mainPhoto, width: 90, height: 90, fit: BoxFit.cover, fallbackName: user.name),
              ),
              const Gap(16),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Flexible(
                          child: Text(
                            '${user.name}, ${user.age}',
                            style: theme.textTheme.titleLarge?.copyWith(fontWeight: FontWeight.bold),
                            overflow: TextOverflow.ellipsis,
                          ),
                        ),
                        if (user.isVerified) ...[
                          const Gap(6),
                          const Icon(Icons.verified_rounded, color: AppColors.secondary, size: 20),
                        ],
                      ],
                    ),
                    const Gap(4),
                    Text(
                      '${user.city}, ${tr.localizeCountry(user.country)}',
                      style: theme.textTheme.bodyMedium?.copyWith(color: AppColors.textSecondary),
                      overflow: TextOverflow.ellipsis,
                    ),
                    const Gap(8),
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                      decoration: BoxDecoration(
                        gradient: AppColors.primaryGradient,
                        borderRadius: BorderRadius.circular(12),
                      ),
                      child: Text(
                        tr.localizeBadge(user.badgeTitle),
                        style: const TextStyle(color: Colors.white, fontSize: 11, fontWeight: FontWeight.bold),
                        overflow: TextOverflow.ellipsis,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
        if (user.isSuperAdmin) ...[
          const Gap(14),
          Container(
            width: double.infinity,
            decoration: BoxDecoration(
              gradient: AppColors.primaryGradient,
              borderRadius: BorderRadius.circular(16),
              boxShadow: [
                BoxShadow(
                  color: AppColors.primary.withValues(alpha: 0.25),
                  blurRadius: 8,
                  offset: const Offset(0, 4),
                ),
              ],
            ),
            child: ElevatedButton.icon(
              style: ElevatedButton.styleFrom(
                backgroundColor: Colors.transparent,
                shadowColor: Colors.transparent,
                foregroundColor: Colors.white,
                padding: const EdgeInsets.symmetric(vertical: 14),
                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
              ),
              onPressed: () => context.push('/admin'),
              icon: const Icon(Icons.admin_panel_settings_rounded),
              label: Text(
                tr.get('admin_panel'),
                style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14),
              ),
            ),
          ),
        ],
        const Gap(20),

        // Photo Gallery Grid
        Text('Photos (${user.photoUrls.length}) 📸', style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
        const Gap(12),
        SizedBox(
          height: 120,
          child: ListView.builder(
            scrollDirection: Axis.horizontal,
            itemCount: user.photoUrls.length,
            itemBuilder: (context, index) {
              final isMain = index == 0;
              return Padding(
                padding: const EdgeInsets.only(right: 12),
                child: Stack(
                  children: [
                    ClipRRect(
                      borderRadius: BorderRadius.circular(16),
                      child: SafeImage(url: user.photoUrls[index], width: 90, height: 120, fit: BoxFit.cover, fallbackName: user.name),
                    ),
                    if (isMain)
                      Positioned(
                        top: 4,
                        left: 4,
                        child: Container(
                          padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                          decoration: BoxDecoration(
                            color: Colors.amber.shade700,
                            borderRadius: BorderRadius.circular(8),
                          ),
                          child: const Text('⭐ Main', style: TextStyle(color: Colors.white, fontSize: 9, fontWeight: FontWeight.bold)),
                        ),
                      ),
                  ],
                ),
              );
            },
          ),
        ),
        const Gap(24),

        // Bio Section
        Text(tr.get('about_me'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
        const Gap(8),
        Container(
          width: double.infinity,
          padding: const EdgeInsets.all(16),
          decoration: BoxDecoration(
            color: isDark ? AppColors.darkSurface : Colors.white,
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: isDark ? Colors.white10 : Colors.grey.shade200),
          ),
          child: Text(
            user.bio.isNotEmpty ? tr.localizeBio(user.bio) : '${user.city}, ${tr.localizeCountry(user.country)}',
            style: theme.textTheme.bodyMedium,
          ),
        ),
        const Gap(24),

        // Intention Tag
        Text(tr.get('looking_for'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
        const Gap(8),
        Chip(
          label: Text(tr.localizeIntention(user.intention)),
          backgroundColor: AppColors.secondary.withValues(alpha: 0.15),
          side: BorderSide.none,
        ),
        const Gap(24),

        // Likes Chips
        Text('${tr.get('interests_hobbies')} 💚', style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold, color: AppColors.accent)),
        const Gap(8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: user.likes.map((like) {
            return Chip(
              label: Text(tr.localizeTag(like)),
              backgroundColor: AppColors.accent.withValues(alpha: 0.15),
              side: BorderSide.none,
            );
          }).toList(),
        ),
        const Gap(24),

        // Dislikes Chips
        Text('${tr.get('not_for_me')} 🚫', style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold, color: AppColors.passRed)),
        const Gap(8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: user.dislikes.map((dislike) {
            return Chip(
              label: Text(tr.localizeTag(dislike)),
              backgroundColor: AppColors.passRed.withValues(alpha: 0.15),
              side: BorderSide.none,
            );
          }).toList(),
        ),
      ],
    );
  }

  // EDIT PROFILE MODE
  Widget _buildEditProfile(ThemeData theme, bool isDark) {
    final tr = ref.watch(appTranslationsProvider);
    final availableCities = GlobalConstants.countryCities[_selectedCountry] ?? ['Any City / Area'];

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        TextField(
          controller: _nameController,
          decoration: InputDecoration(
            labelText: 'Name',
            filled: true,
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
          ),
        ),
        const Gap(16),

        TextField(
          controller: _ageController,
          keyboardType: TextInputType.number,
          decoration: InputDecoration(
            labelText: tr.get('age_range'),
            filled: true,
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
          ),
        ),
        const Gap(16),

        DropdownButtonFormField<String>(
          initialValue: GlobalConstants.allCountries.contains(_selectedCountry) ? _selectedCountry : GlobalConstants.allCountries.first,
          decoration: InputDecoration(
            labelText: tr.get('choose_country'),
            filled: true,
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
          ),
          items: GlobalConstants.allCountries.map((country) {
            return DropdownMenuItem(value: country, child: Text(tr.localizeCountry(country)));
          }).toList(),
          onChanged: (val) {
            if (val != null) {
              setState(() {
                _selectedCountry = val;
                _selectedCity = (GlobalConstants.countryCities[val] ?? ['Any City / Area']).first;
              });
            }
          },
        ),
        const Gap(16),

        DropdownButtonFormField<String>(
          initialValue: availableCities.contains(_selectedCity) ? _selectedCity : availableCities.first,
          decoration: InputDecoration(
            labelText: tr.get('select_city'),
            filled: true,
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
          ),
          items: availableCities.map((city) {
            return DropdownMenuItem(value: city, child: Text(city));
          }).toList(),
          onChanged: (val) {
            if (val != null) setState(() => _selectedCity = val);
          },
        ),
        const Gap(16),

        TextField(
          controller: _bioController,
          maxLines: 3,
          decoration: InputDecoration(
            labelText: tr.get('my_bio'),
            filled: true,
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
          ),
        ),
        const Gap(24),

        // EDIT INTENTIONS TAGS
        Text(tr.get('relationship_goals'), style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
        const Gap(8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: GlobalConstants.intentionTags.map((tag) {
            final isSelected = _selectedIntention == tag;
            return ChoiceChip(
              label: Text(
                tr.localizeIntention(tag),
                style: TextStyle(
                  fontSize: 13,
                  fontWeight: isSelected ? FontWeight.bold : FontWeight.w600,
                  color: isSelected ? Colors.white : (isDark ? AppColors.textDarkPrimary : AppColors.textPrimary),
                ),
              ),
              selected: isSelected,
              selectedColor: AppColors.secondary,
              backgroundColor: isDark ? AppColors.darkSurfaceVariant : const Color(0xFFE2E8F0),
              showCheckmark: false,
              side: isSelected ? BorderSide.none : BorderSide(color: isDark ? Colors.white24 : const Color(0xFFCBD5E1), width: 1),
              onSelected: (selected) {
                if (selected) setState(() => _selectedIntention = tag);
              },
            );
          }).toList(),
        ),
        const Gap(24),

        // EDIT LIKES TAGS
        Text('${tr.get('interests_hobbies')} 💚', style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold, color: AppColors.accent)),
        const Gap(8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: GlobalConstants.likesTags.map((tag) {
            final isSelected = _selectedLikes.contains(tag);
            return FilterChip(
              label: Text(
                tr.localizeTag(tag),
                style: TextStyle(
                  fontSize: 13,
                  fontWeight: isSelected ? FontWeight.bold : FontWeight.w600,
                  color: isSelected ? Colors.white : (isDark ? AppColors.textDarkPrimary : AppColors.textPrimary),
                ),
              ),
              selected: isSelected,
              selectedColor: AppColors.accent,
              backgroundColor: isDark ? AppColors.darkSurfaceVariant : const Color(0xFFE2E8F0),
              checkmarkColor: Colors.white,
              showCheckmark: isSelected,
              side: isSelected ? BorderSide.none : BorderSide(color: isDark ? Colors.white24 : const Color(0xFFCBD5E1), width: 1),
              onSelected: (selected) {
                setState(() {
                  if (selected) {
                    _selectedLikes.add(tag);
                  } else {
                    _selectedLikes.remove(tag);
                  }
                });
              },
            );
          }).toList(),
        ),
        const Gap(24),

        // EDIT DISLIKES TAGS
        Text('${tr.get('not_for_me')} 🚫', style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold, color: AppColors.passRed)),
        const Gap(8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: GlobalConstants.dislikesTags.map((tag) {
            final isSelected = _selectedDislikes.contains(tag);
            return FilterChip(
              label: Text(
                tr.localizeTag(tag),
                style: TextStyle(
                  fontSize: 13,
                  fontWeight: isSelected ? FontWeight.bold : FontWeight.w600,
                  color: isSelected ? Colors.white : (isDark ? AppColors.textDarkPrimary : AppColors.textPrimary),
                ),
              ),
              selected: isSelected,
              selectedColor: AppColors.passRed,
              backgroundColor: isDark ? AppColors.darkSurfaceVariant : const Color(0xFFE2E8F0),
              checkmarkColor: Colors.white,
              showCheckmark: isSelected,
              side: isSelected ? BorderSide.none : BorderSide(color: isDark ? Colors.white24 : const Color(0xFFCBD5E1), width: 1),
              onSelected: (selected) {
                setState(() {
                  if (selected) {
                    _selectedDislikes.add(tag);
                  } else {
                    _selectedDislikes.remove(tag);
                  }
                });
              },
            );
          }).toList(),
        ),
        const Gap(24),

        // PHOTOS EDITING GRID WITH MAIN PHOTO FEATURE
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Text('Fotos de Perfil', style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
            TextButton.icon(
              onPressed: _isUploading ? null : _handleUploadPhoto,
              icon: const Icon(Icons.add_a_photo_rounded, size: 18),
              label: const Text('Adicionar Foto'),
            ),
          ],
        ),
        const Gap(4),
        const Text('Clica numa foto para a definir como Foto Principal ⭐', style: TextStyle(fontSize: 12, color: Colors.grey)),
        const Gap(12),

        GridView.builder(
          shrinkWrap: true,
          physics: const NeverScrollableScrollPhysics(),
          gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
            crossAxisCount: 3,
            crossAxisSpacing: 10,
            mainAxisSpacing: 10,
            childAspectRatio: 0.8,
          ),
          itemCount: 6,
          itemBuilder: (context, index) {
            final hasPhoto = index < _photoUrls.length;
            final isMainPhoto = index == 0 && hasPhoto;

            if (!hasPhoto) {
              final isTargetSlot = index == _photoUrls.length;
              return GestureDetector(
                onTap: _isUploading ? null : _handleUploadPhoto,
                child: Container(
                  decoration: BoxDecoration(
                    color: isDark ? Colors.white10 : Colors.grey.shade100,
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(
                      color: isDark ? Colors.white24 : Colors.grey.shade300,
                    ),
                  ),
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Icon(
                        Icons.add_a_photo_rounded,
                        color: (_isUploading && isTargetSlot) ? Colors.grey : AppColors.primary,
                        size: 26,
                      ),
                      const Gap(4),
                      Text(
                        (_isUploading && isTargetSlot) ? 'A carregar...' : '+ Foto',
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.w600,
                          color: (_isUploading && isTargetSlot) ? Colors.grey : AppColors.primary,
                        ),
                      ),
                    ],
                  ),
                ),
              );
            }

            return GestureDetector(
              onTap: () {
                if (!isMainPhoto) {
                  setState(() {
                    final chosen = _photoUrls.removeAt(index);
                    _photoUrls.insert(0, chosen);
                  });
                  ScaffoldMessenger.of(context).showSnackBar(
                    const SnackBar(
                      content: Text('Foto definida como Principal ⭐'),
                      backgroundColor: AppColors.accent,
                    ),
                  );
                }
              },
              child: Stack(
                children: [
                  Positioned.fill(
                    child: ClipRRect(
                      borderRadius: BorderRadius.circular(14),
                      child: SafeImage(url: _photoUrls[index], fit: BoxFit.cover),
                    ),
                  ),
                  if (isMainPhoto)
                    Positioned(
                      top: 4,
                      left: 4,
                      child: Container(
                        padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                        decoration: BoxDecoration(
                          color: Colors.amber.shade700,
                          borderRadius: BorderRadius.circular(8),
                        ),
                        child: const Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            Icon(Icons.star_rounded, color: Colors.white, size: 10),
                            Gap(2),
                            Text('Principal', style: TextStyle(color: Colors.white, fontSize: 9, fontWeight: FontWeight.bold)),
                          ],
                        ),
                      ),
                    ),
                  Positioned(
                    top: 4,
                    right: 4,
                    child: GestureDetector(
                      onTap: () => setState(() => _photoUrls.removeAt(index)),
                      child: Container(
                        padding: const EdgeInsets.all(4),
                        decoration: const BoxDecoration(color: Colors.black54, shape: BoxShape.circle),
                        child: const Icon(Icons.close, color: Colors.white, size: 14),
                      ),
                    ),
                  ),
                ],
              ),
            );
          },
        ),
        const Gap(32),

        // SAVE BUTTON WITH SPINNER & DOUBLE-TAP PREVENTION
        SizedBox(
          width: double.infinity,
          height: 52,
          child: ElevatedButton(
            style: ElevatedButton.styleFrom(
              backgroundColor: AppColors.primary,
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(26)),
            ),
            onPressed: _isSaving ? null : _saveProfileChanges,
            child: _isSaving
                ? const Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      SizedBox(
                        width: 20,
                        height: 20,
                        child: CircularProgressIndicator(strokeWidth: 2, color: Colors.white),
                      ),
                      Gap(12),
                      Text('A guardar alterações...', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 16)),
                    ],
                  )
                : const Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Icon(Icons.save_rounded, color: Colors.white),
                      Gap(8),
                      Text(
                        'Guardar Alterações no Perfil',
                        style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Colors.white),
                      ),
                    ],
                  ),
          ),
        ),
      ],
    );
  }
}
