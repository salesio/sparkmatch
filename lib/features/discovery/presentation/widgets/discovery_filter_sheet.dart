import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/constants/global_constants.dart';
import '../../../../core/localization/app_language_provider.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../controllers/discovery_controller.dart';

class DiscoveryFilterSheet extends ConsumerStatefulWidget {
  const DiscoveryFilterSheet({super.key});

  static Future<void> show(BuildContext context) {
    return showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (context) => const DiscoveryFilterSheet(),
    );
  }

  @override
  ConsumerState<DiscoveryFilterSheet> createState() => _DiscoveryFilterSheetState();
}

class _DiscoveryFilterSheetState extends ConsumerState<DiscoveryFilterSheet> {
  late bool _isGlobalMode;
  late String? _selectedCountry;
  late String? _selectedCity;
  late RangeValues _ageRange;
  late double _distanceKm;
  late String? _lookingForGender;
  late Set<String> _selectedHobbies;
  late String? _selectedIntention;
  late bool _verifiedOnly;
  late bool _onlineOnly;

  @override
  void initState() {
    super.initState();
    final prefs = ref.read(userPreferencesProvider);
    _isGlobalMode = prefs.isGlobalMode;
    _selectedCountry = prefs.targetCountry ?? 'Worldwide / Global 🌍';
    _selectedCity = prefs.targetCity;
    _ageRange = RangeValues(prefs.minAge.toDouble(), prefs.maxAge.toDouble());
    _distanceKm = prefs.distanceKm;
    _lookingForGender = prefs.lookingForGender;
    _selectedHobbies = Set.from(prefs.selectedHobbies);
    _selectedIntention = prefs.selectedIntention;
    _verifiedOnly = prefs.verifiedOnly;
    _onlineOnly = prefs.onlineOnly;
  }

  void _applyFilters() {
    ref.read(userPreferencesProvider.notifier).state = UserSearchPreferences(
      isGlobalMode: _isGlobalMode,
      targetCountry: _selectedCountry,
      targetCity: _selectedCity,
      distanceKm: _distanceKm,
      minAge: _ageRange.start.round(),
      maxAge: _ageRange.end.round(),
      lookingForGender: _lookingForGender,
      selectedHobbies: _selectedHobbies,
      selectedIntention: _selectedIntention,
      verifiedOnly: _verifiedOnly,
      onlineOnly: _onlineOnly,
    );
    Navigator.pop(context);
  }

  void _resetFilters() {
    setState(() {
      _isGlobalMode = true;
      _selectedCountry = 'Worldwide / Global 🌍';
      _selectedCity = null;
      _ageRange = const RangeValues(18, 65);
      _distanceKm = 100.0;
      _lookingForGender = null;
      _selectedHobbies.clear();
      _selectedIntention = null;
      _verifiedOnly = false;
      _onlineOnly = false;
    });
  }

  void _openMapLocationPicker(BuildContext context) {
    final isDark = Theme.of(context).brightness == Brightness.dark;

    final regions = {
      'Southern Africa 🇿🇦🇲🇿': [
        'South Africa 🇿🇦',
        'Mozambique 🇲🇿',
        'Zimbabwe 🇿🇼',
        'Botswana 🇧🇼',
        'Namibia 🇳🇦',
        'Malawi 🇲🇼',
        'Lesotho 🇱🇸',
        'Eswatini 🇸🇿',
        'Zambia 🇿🇲',
        'Angola 🇦🇴',
        'Madagascar 🇲🇬',
      ],
      'Other Africa 🌍': [
        'Nigeria 🇳🇬',
        'Kenya 🇰🇪',
        'Ghana 🇬🇭',
        'Tanzania 🇹🇿',
        'Uganda 🇺🇬',
        'Cape Verde 🇨🇻',
        'São Tomé & Príncipe 🇸🇹',
      ],
      'Europe 🇪🇺': [
        'Portugal 🇵🇹',
        'United Kingdom 🇬🇧',
        'Germany 🇩🇪',
        'France 🇫🇷',
        'Spain 🇪🇸',
        'Italy 🇮🇹',
        'Netherlands 🇳🇱',
        'Switzerland 🇨🇭',
      ],
      'Americas & Global 🌎': [
        'United States 🇺🇸',
        'Brazil 🇧🇷',
        'Canada 🇨🇦',
        'Australia 🇦🇺',
        'Worldwide / Global 🌍',
      ],
    };

    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (ctx) {
        return StatefulBuilder(
          builder: (context, setModalState) {
            return Container(
              height: MediaQuery.of(context).size.height * 0.85,
              decoration: BoxDecoration(
                color: isDark ? const Color(0xFF1B0C2E) : Colors.white,
                borderRadius: const BorderRadius.vertical(top: Radius.circular(28)),
              ),
              padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Center(
                    child: Container(
                      width: 44,
                      height: 4,
                      decoration: BoxDecoration(
                        color: Colors.grey.withValues(alpha: 0.4),
                        borderRadius: BorderRadius.circular(2),
                      ),
                    ),
                  ),
                  const Gap(14),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      const Row(
                        children: [
                          Icon(Icons.public_rounded, color: AppColors.primary, size: 24),
                          Gap(8),
                          Text(
                            'Escolher País no Mapa 🗺️',
                            style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900),
                          ),
                        ],
                      ),
                      IconButton(
                        icon: const Icon(Icons.close_rounded),
                        onPressed: () => Navigator.pop(ctx),
                      ),
                    ],
                  ),
                  const Gap(10),
                  // Stylized interactive map banner
                  Container(
                    width: double.infinity,
                    padding: const EdgeInsets.all(16),
                    decoration: BoxDecoration(
                      gradient: LinearGradient(
                        colors: isDark
                            ? [const Color(0xFF38104E), const Color(0xFF1F0933)]
                            : [const Color(0xFFFFECEF), const Color(0xFFF0E5FF)],
                      ),
                      borderRadius: BorderRadius.circular(20),
                      border: Border.all(color: AppColors.primary.withValues(alpha: 0.3)),
                    ),
                    child: Column(
                      children: [
                        const Icon(Icons.travel_explore_rounded, color: AppColors.primary, size: 40),
                        const Gap(6),
                        const Text(
                          'SparkMatch Global Passport 🚀',
                          style: TextStyle(fontWeight: FontWeight.w900, fontSize: 15),
                        ),
                        const Gap(2),
                        Text(
                          'Conecta-te com pessoas de qualquer país ou cidade do mundo!',
                          textAlign: TextAlign.center,
                          style: TextStyle(fontSize: 12, color: isDark ? Colors.white70 : Colors.black54),
                        ),
                      ],
                    ),
                  ),
                  const Gap(16),
                  Expanded(
                    child: ListView(
                      children: regions.entries.map((entry) {
                        return Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Padding(
                              padding: const EdgeInsets.symmetric(vertical: 8),
                              child: Text(
                                entry.key,
                                style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14, color: AppColors.primary),
                              ),
                            ),
                            Wrap(
                              spacing: 8,
                              runSpacing: 8,
                              children: entry.value.map((country) {
                                final isSelected = _selectedCountry == country;
                                return ChoiceChip(
                                  label: Text(country),
                                  selected: isSelected,
                                  selectedColor: AppColors.primary,
                                  backgroundColor: isDark ? AppColors.darkSurface : Colors.grey.shade100,
                                  labelStyle: TextStyle(
                                    color: isSelected ? Colors.white : (isDark ? Colors.white70 : Colors.black87),
                                    fontWeight: isSelected ? FontWeight.bold : FontWeight.w500,
                                    fontSize: 12,
                                  ),
                                  onSelected: (_) {
                                    setState(() {
                                      _selectedCountry = country;
                                      _selectedCity = null;
                                      if (country == 'Worldwide / Global 🌍') {
                                        _isGlobalMode = true;
                                      } else {
                                        _isGlobalMode = false;
                                      }
                                    });
                                    Navigator.pop(ctx);
                                  },
                                );
                              }).toList(),
                            ),
                            const Gap(12),
                          ],
                        );
                      }).toList(),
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

  @override
  Widget build(BuildContext context) {
    final tr = ref.watch(appTranslationsProvider);
    final isDark = Theme.of(context).brightness == Brightness.dark;
    final cities = (_selectedCountry != null && GlobalConstants.countryCities.containsKey(_selectedCountry!))
        ? GlobalConstants.countryCities[_selectedCountry!]!
        : <String>['Any City / Area'];

    return Container(
      height: MediaQuery.of(context).size.height * 0.88,
      decoration: BoxDecoration(
        color: isDark ? const Color(0xFF1B0C2E) : Colors.white,
        borderRadius: const BorderRadius.vertical(top: Radius.circular(28)),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withValues(alpha: 0.4),
            blurRadius: 20,
            spreadRadius: 4,
          ),
        ],
      ),
      child: Column(
        children: [
          // Drag handle
          Center(
            child: Container(
              width: 44,
              height: 4,
              margin: const EdgeInsets.symmetric(vertical: 12),
              decoration: BoxDecoration(
                color: Colors.grey.withValues(alpha: 0.4),
                borderRadius: BorderRadius.circular(2),
              ),
            ),
          ),

          // Header
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 6),
            child: Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Row(
                  children: [
                    const Icon(Icons.tune_rounded, color: AppColors.primary, size: 24),
                    const Gap(8),
                    Text(
                      tr.get('filters_title'),
                      style: const TextStyle(fontSize: 20, fontWeight: FontWeight.w900),
                    ),
                  ],
                ),
                TextButton(
                  onPressed: _resetFilters,
                  child: Text(
                    tr.get('reset_filters'),
                    style: const TextStyle(color: AppColors.primary, fontWeight: FontWeight.bold),
                  ),
                ),
              ],
            ),
          ),

          const Divider(height: 1),

          // Filter controls list
          Expanded(
            child: ListView(
              padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
              children: [
                // 1. Worldwide / Global Mode Toggle
                Container(
                  padding: const EdgeInsets.all(16),
                  decoration: BoxDecoration(
                    color: _isGlobalMode ? AppColors.primary.withValues(alpha: 0.15) : Colors.white.withValues(alpha: 0.05),
                    borderRadius: BorderRadius.circular(18),
                    border: Border.all(
                      color: _isGlobalMode ? AppColors.primary : Colors.white.withValues(alpha: 0.1),
                    ),
                  ),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      const Row(
                        children: [
                          Icon(Icons.public_rounded, color: AppColors.primary, size: 28),
                          Gap(12),
                          Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                'Global Mode 🌍',
                                style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                              ),
                              Text(
                                'Discover singles from all countries',
                                style: TextStyle(color: Colors.grey, fontSize: 12),
                              ),
                            ],
                          ),
                        ],
                      ),
                      Switch(
                        value: _isGlobalMode,
                        activeThumbColor: AppColors.primary,
                        onChanged: (val) {
                          setState(() => _isGlobalMode = val);
                        },
                      ),
                    ],
                  ),
                ),

                const Gap(20),

                // 2. Specific Country & City (if not purely global mode or to filter by region)
                if (!_isGlobalMode) ...[
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        tr.get('choose_country'),
                        style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
                      ),
                      TextButton.icon(
                        style: TextButton.styleFrom(
                          visualDensity: VisualDensity.compact,
                          padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                        ),
                        onPressed: () => _openMapLocationPicker(context),
                        icon: const Icon(Icons.map_rounded, size: 16, color: AppColors.primary),
                        label: Text(
                          tr.get('choose_on_map'),
                          style: const TextStyle(fontSize: 12, fontWeight: FontWeight.bold, color: AppColors.primary),
                        ),
                      ),
                    ],
                  ),
                  const Gap(6),
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 14),
                    decoration: BoxDecoration(
                      color: isDark ? AppColors.darkSurface : Colors.grey.shade100,
                      borderRadius: BorderRadius.circular(14),
                      border: Border.all(color: Colors.white12),
                    ),
                    child: DropdownButtonHideUnderline(
                      child: DropdownButton<String>(
                        isExpanded: true,
                        value: GlobalConstants.allCountries.contains(_selectedCountry)
                            ? _selectedCountry
                            : GlobalConstants.allCountries.first,
                        dropdownColor: isDark ? const Color(0xFF26123D) : Colors.white,
                        items: GlobalConstants.allCountries.map((country) {
                          return DropdownMenuItem(
                            value: country,
                            child: Text(tr.localizeCountry(country)),
                          );
                        }).toList(),
                        onChanged: (val) {
                          setState(() {
                            _selectedCountry = val;
                            _selectedCity = null;
                          });
                        },
                      ),
                    ),
                  ),

                  const Gap(14),

                  Text(
                    tr.get('select_city'),
                    style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
                  ),
                  const Gap(8),
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 14),
                    decoration: BoxDecoration(
                      color: isDark ? AppColors.darkSurface : Colors.grey.shade100,
                      borderRadius: BorderRadius.circular(14),
                      border: Border.all(color: Colors.white12),
                    ),
                    child: DropdownButtonHideUnderline(
                      child: DropdownButton<String>(
                        isExpanded: true,
                        value: cities.contains(_selectedCity) ? _selectedCity : cities.first,
                        dropdownColor: isDark ? const Color(0xFF26123D) : Colors.white,
                        items: cities.map((city) {
                          return DropdownMenuItem(
                            value: city,
                            child: Text(city),
                          );
                        }).toList(),
                        onChanged: (val) {
                          setState(() => _selectedCity = val);
                        },
                      ),
                    ),
                  ),

                  const Gap(14),

                  // Distance Radius Slider
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        '${tr.get('distance')} 📏',
                        style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14),
                      ),
                      Text(
                        '${_distanceKm.round()} km',
                        style: const TextStyle(color: AppColors.primary, fontWeight: FontWeight.bold, fontSize: 14),
                      ),
                    ],
                  ),
                  Slider(
                    value: _distanceKm,
                    min: 10,
                    max: 500,
                    divisions: 49,
                    activeColor: AppColors.primary,
                    inactiveColor: Colors.white24,
                    label: '${_distanceKm.round()} km',
                    onChanged: (val) => setState(() => _distanceKm = val),
                  ),

                  const Gap(20),
                ],

                // 3. Age Range Slider
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Text(
                      tr.get('age_range'),
                      style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
                    ),
                    Text(
                      '${_ageRange.start.round()} - ${_ageRange.end.round()} ${tr.get('years_old')}',
                      style: const TextStyle(color: AppColors.primary, fontWeight: FontWeight.bold, fontSize: 14),
                    ),
                  ],
                ),
                RangeSlider(
                  values: _ageRange,
                  min: 18,
                  max: 65,
                  divisions: 47,
                  activeColor: AppColors.primary,
                  inactiveColor: Colors.white24,
                  labels: RangeLabels('${_ageRange.start.round()}', '${_ageRange.end.round()}'),
                  onChanged: (values) => setState(() => _ageRange = values),
                ),

                const Gap(16),

                // 4. Interested In Gender
                Text(
                  tr.get('looking_for'),
                  style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
                ),
                const Gap(8),
                Wrap(
                  spacing: 8,
                  children: [
                    'Women 👩',
                    'Men 👨',
                    'Everyone 🌍',
                  ].map((genderOpt) {
                    final isSelected = genderOpt == 'Women 👩'
                        ? UserProfile.isFemaleGender(_lookingForGender)
                        : (genderOpt == 'Men 👨'
                            ? UserProfile.isMaleGender(_lookingForGender)
                            : (!UserProfile.isFemaleGender(_lookingForGender) && !UserProfile.isMaleGender(_lookingForGender)));
                    String label = genderOpt;
                    if (genderOpt == 'Women 👩') label = tr.get('women');
                    if (genderOpt == 'Men 👨') label = tr.get('men');
                    if (genderOpt == 'Everyone 🌍') label = tr.get('everyone');
                    return ChoiceChip(
                      label: Text(label),
                      selected: isSelected,
                      selectedColor: AppColors.primary,
                      backgroundColor: Colors.white.withValues(alpha: 0.08),
                      labelStyle: TextStyle(
                        color: isSelected ? Colors.white : (isDark ? Colors.white70 : Colors.black87),
                        fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                      ),
                      onSelected: (_) => setState(() => _lookingForGender = genderOpt),
                    );
                  }).toList(),
                ),

                const Gap(20),

                // 5. Relationship Intentions
                Text(
                  tr.get('relationship_goals'),
                  style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
                ),
                const Gap(8),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: GlobalConstants.intentionTags.map((tag) {
                    final isSelected = _selectedIntention == tag;
                    return ChoiceChip(
                      label: Text(tr.localizeIntention(tag)),
                      selected: isSelected,
                      selectedColor: AppColors.primary,
                      backgroundColor: Colors.white.withValues(alpha: 0.08),
                      labelStyle: TextStyle(
                        color: isSelected ? Colors.white : (isDark ? Colors.white70 : Colors.black87),
                        fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                        fontSize: 12,
                      ),
                      onSelected: (selected) {
                        setState(() {
                          _selectedIntention = selected ? tag : null;
                        });
                      },
                    );
                  }).toList(),
                ),

                const Gap(20),

                // 6. Passions & Hobbies
                Text(
                  tr.get('interests_hobbies'),
                  style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
                ),
                const Gap(8),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: GlobalConstants.likesTags.map((hobby) {
                    final isSelected = _selectedHobbies.contains(hobby);
                    return FilterChip(
                      label: Text(tr.localizeTag(hobby)),
                      selected: isSelected,
                      selectedColor: AppColors.primary,
                      backgroundColor: Colors.white.withValues(alpha: 0.08),
                      labelStyle: TextStyle(
                        color: isSelected ? Colors.white : (isDark ? Colors.white70 : Colors.black87),
                        fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                        fontSize: 12,
                      ),
                      onSelected: (selected) {
                        setState(() {
                          if (selected) {
                            _selectedHobbies.add(hobby);
                          } else {
                            _selectedHobbies.remove(hobby);
                          }
                        });
                      },
                    );
                  }).toList(),
                ),

                const Gap(20),

                // 7. Verified & Online Toggles
                SwitchListTile(
                  title: Text(tr.get('verified_only'), style: const TextStyle(fontWeight: FontWeight.w600)),
                  subtitle: Text(tr.get('verified_only_sub'), style: const TextStyle(fontSize: 12, color: Colors.grey)),
                  value: _verifiedOnly,
                  activeThumbColor: AppColors.primary,
                  contentPadding: EdgeInsets.zero,
                  onChanged: (val) => setState(() => _verifiedOnly = val),
                ),
                SwitchListTile(
                  title: Text(tr.get('online_now'), style: const TextStyle(fontWeight: FontWeight.w600)),
                  subtitle: Text(tr.get('online_now_sub'), style: const TextStyle(fontSize: 12, color: Colors.grey)),
                  value: _onlineOnly,
                  activeThumbColor: AppColors.primary,
                  contentPadding: EdgeInsets.zero,
                  onChanged: (val) => setState(() => _onlineOnly = val),
                ),

                const Gap(24),
              ],
            ),
          ),

          // Bottom Apply Button
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
            child: SizedBox(
              width: double.infinity,
              height: 54,
              child: ElevatedButton(
                style: ElevatedButton.styleFrom(
                  backgroundColor: AppColors.primary,
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(28)),
                  elevation: 6,
                ),
                onPressed: _applyFilters,
                child: Text(
                  tr.get('apply_filters'),
                  style: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold, color: Colors.white),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
