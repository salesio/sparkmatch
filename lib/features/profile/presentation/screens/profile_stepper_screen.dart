import 'dart:async';
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:google_sign_in/google_sign_in.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/constants/global_constants.dart';
import '../../../../core/localization/app_language_provider.dart';
import '../../../../core/services/analytics_service.dart';
import '../../../../core/services/media_service.dart';
import '../../../../core/services/phone_auth_service.dart';
import '../../../../core/widgets/safe_image.dart';
import '../../data/repositories/profile_repository.dart';
import '../../domain/models/user_profile.dart';

class ProfileStepperScreen extends ConsumerStatefulWidget {
  const ProfileStepperScreen({super.key});

  @override
  ConsumerState<ProfileStepperScreen> createState() => _ProfileStepperScreenState();
}

class _ProfileStepperScreenState extends ConsumerState<ProfileStepperScreen> {
  int _currentStep = 0;
  final MediaService _mediaService = MediaService();
  final PhoneAuthService _phoneAuthService = PhoneAuthService();

  // Step 0: Country & City
  String _selectedCountry = 'Worldwide / Global 🌍';
  String _selectedCity = 'Any City / Global';
  final _customCityController = TextEditingController();
  final _countrySearchController = TextEditingController();
  String _countrySearchQuery = '';

  // Step 1: Language
  String _selectedLanguageCode = 'en';

  // Step 2: Gender & Looking For
  String _gender = 'Man 👨';
  String _lookingForGender = 'Women 👩';

  // Step 3: Auth Method & Credentials
  String _authMethod = 'phone'; // 'phone', 'email', 'google'
  String _selectedCountryCode = '+27';
  final _phoneController = TextEditingController();
  final _smsCodeController = TextEditingController();
  bool _codeSent = false;
  String? _verificationId;
  bool _isSendingCode = false;
  bool _isVerifyingCode = false;
  bool _isPhoneVerified = false;

  final _emailController = TextEditingController();
  final _passwordController = TextEditingController();
  bool _isPasswordVisible = false;

  // Step 4: Profile Details
  final _nameController = TextEditingController();
  final _ageController = TextEditingController();
  final _bioController = TextEditingController();
  final _statusNoteController = TextEditingController();

  String _selectedIntention = GlobalConstants.intentionTags.first;
  final Set<String> _selectedLikes = {};
  final Set<String> _selectedDislikes = {};
  final List<String> _uploadedPhotoUrls = [];

  String? _ageError;
  bool _isUploadingPhoto = false;
  bool _isSubmitting = false;

  String get _fullPhoneNumber {
    final rawPhone = _phoneController.text.trim();
    final cleanPhone = rawPhone.replaceAll(RegExp(r'[\s\-()]'), '');
    if (cleanPhone.startsWith('+')) {
      return cleanPhone;
    }
    final normalized = cleanPhone.startsWith('0') ? cleanPhone.substring(1) : cleanPhone;
    return '$_selectedCountryCode$normalized';
  }

  double get _passwordStrength {
    final pass = _passwordController.text;
    if (pass.isEmpty) return 0.0;
    double score = 0.0;
    if (pass.length >= 6) score += 0.3;
    if (pass.length >= 8) score += 0.3;
    if (RegExp(r'[0-9]').hasMatch(pass)) score += 0.2;
    if (RegExp(r'[A-Z]').hasMatch(pass) || RegExp(r'[@$!%*?&]').hasMatch(pass)) score += 0.2;
    return score.clamp(0.0, 1.0);
  }

  String get _passwordStrengthText {
    final score = _passwordStrength;
    if (score == 0.0) return '';
    if (score < 0.4) return 'Weak (Add more characters)';
    if (score < 0.7) return 'Medium (Good combination)';
    return 'Strong 🛡️ (Secure password)';
  }

  Color get _passwordStrengthColor {
    final score = _passwordStrength;
    if (score < 0.4) return Colors.red;
    if (score < 0.7) return Colors.orange;
    return Colors.green;
  }

  @override
  void initState() {
    super.initState();
    // Default cities for South Africa
    final cities = GlobalConstants.countryCities[_selectedCountry] ?? [];
    if (cities.isNotEmpty) {
      _selectedCity = cities.first;
    }
  }

  @override
  void dispose() {
    _customCityController.dispose();
    _countrySearchController.dispose();
    _phoneController.dispose();
    _smsCodeController.dispose();
    _emailController.dispose();
    _passwordController.dispose();
    _nameController.dispose();
    _ageController.dispose();
    _bioController.dispose();
    _statusNoteController.dispose();
    super.dispose();
  }

  Future<void> _sendPhoneVerificationCode() async {
    final tr = ref.read(appTranslationsProvider);
    final phoneNum = _phoneController.text.trim();
    if (phoneNum.isEmpty || phoneNum.length < 5) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(tr.get('enter_phone')),
          backgroundColor: Colors.redAccent,
        ),
      );
      return;
    }

    setState(() => _isSendingCode = true);

    try {
      final fullNumber = _fullPhoneNumber;
      await _phoneAuthService.sendVerificationCode(
        phoneNumber: fullNumber,
        onCodeSent: (verificationId) {
          if (mounted) {
            setState(() {
              _verificationId = verificationId;
              _codeSent = true;
              _isSendingCode = false;
            });
            ScaffoldMessenger.of(context).showSnackBar(
              SnackBar(
                content: Text('${tr.get('sms_code_sent_to')} $fullNumber'),
                backgroundColor: AppColors.primary,
              ),
            );
          }
        },
        onVerificationFailed: (error) {
          if (mounted) {
            setState(() => _isSendingCode = false);
            ScaffoldMessenger.of(context).showSnackBar(
              SnackBar(
                content: Text(error.message ?? tr.get('phone_auth_failed')),
                backgroundColor: Colors.redAccent,
              ),
            );
          }
        },
        onAutoVerified: (credential) async {
          try {
            await FirebaseAuth.instance.signInWithCredential(credential);
            if (mounted) {
              setState(() {
                _isPhoneVerified = true;
                _isSendingCode = false;
                _currentStep = 4;
              });
            }
          } catch (_) {}
        },
        onTimeout: (verificationId) {
          if (mounted) {
            setState(() {
              _verificationId = verificationId;
              _isSendingCode = false;
            });
          }
        },
      );
    } catch (e) {
      if (mounted) {
        setState(() => _isSendingCode = false);
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('${tr.get('phone_auth_failed')}: $e'),
            backgroundColor: Colors.redAccent,
          ),
        );
      }
    }
  }

  Future<void> _verifyPhoneSmsCode() async {
    final tr = ref.read(appTranslationsProvider);
    final smsCode = _smsCodeController.text.trim();

    if (smsCode.isEmpty || smsCode.length < 6) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(tr.get('invalid_code')),
          backgroundColor: Colors.redAccent,
        ),
      );
      return;
    }

    setState(() => _isVerifyingCode = true);

    try {
      final userCred = await _phoneAuthService.verifySmsCode(
        smsCode: smsCode,
        verificationId: _verificationId,
      );

      final user = userCred.user;
      if (user != null && mounted) {
        setState(() {
          _isPhoneVerified = true;
          _isVerifyingCode = false;
          _currentStep = 4; // Advance automatically to profile details!
        });
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(tr.get('phone_verification_success')),
            backgroundColor: AppColors.primary,
          ),
        );
      }
    } on FirebaseAuthException catch (e) {
      setState(() => _isVerifyingCode = false);
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(e.message ?? tr.get('phone_auth_failed')),
            backgroundColor: Colors.redAccent,
          ),
        );
      }
    } catch (e) {
      setState(() => _isVerifyingCode = false);
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('${tr.get('phone_auth_failed')}: $e'),
            backgroundColor: Colors.redAccent,
          ),
        );
      }
    }
  }

  bool _validateStep() {
    final tr = ref.read(appTranslationsProvider);

    if (_currentStep == 0) {
      if (_selectedCountry.isEmpty) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text(tr.get('choose_country'))),
        );
        return false;
      }
      return true;
    } else if (_currentStep == 1) {
      return true;
    } else if (_currentStep == 2) {
      return true;
    } else if (_currentStep == 3) {
      if (_authMethod == 'phone') {
        if (!_isPhoneVerified) {
          if (_codeSent) {
            if (_smsCodeController.text.trim().length == 6) {
              _verifyPhoneSmsCode();
              return _isPhoneVerified;
            } else {
              ScaffoldMessenger.of(context).showSnackBar(
                SnackBar(content: Text(tr.get('enter_sms_code')), backgroundColor: Colors.redAccent),
              );
              return false;
            }
          } else {
            _sendPhoneVerificationCode();
            return false;
          }
        }
        return true;
      } else if (_authMethod == 'email') {
        final email = _emailController.text.trim();
        final pass = _passwordController.text.trim();
        if (email.isEmpty || !email.contains('@')) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text(tr.get('enter_valid_email')), backgroundColor: Colors.redAccent),
          );
          return false;
        }
        if (pass.length < 6) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text(tr.get('password_min_chars')), backgroundColor: Colors.redAccent),
          );
          return false;
        }
      }
      return true;
    } else if (_currentStep == 4) {
      final name = _nameController.text.trim();
      final ageStr = _ageController.text.trim();
      final age = int.tryParse(ageStr) ?? 0;

      if (name.isEmpty) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text(tr.get('enter_name_error')), backgroundColor: Colors.redAccent),
        );
        return false;
      }
      if (age < 18) {
        setState(() => _ageError = tr.get('age_requirement_error'));
        return false;
      }
      if (_uploadedPhotoUrls.isEmpty) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(tr.get('upload_photo_required')),
            backgroundColor: Colors.orangeAccent,
          ),
        );
        return false;
      }
      setState(() => _ageError = null);
      return true;
    }
    return true;
  }

  Future<bool> _showEmailVerificationDialog(String email) async {
    final tr = ref.read(appTranslationsProvider);
    bool isVerified = false;
    Timer? autoCheckTimer;

    try {
      await FirebaseAuth.instance.currentUser?.sendEmailVerification();
    } catch (_) {}

    if (!mounted) return false;

    // Check if user is already verified
    try {
      await FirebaseAuth.instance.currentUser?.reload();
      if (FirebaseAuth.instance.currentUser?.emailVerified == true) {
        return true;
      }
    } catch (_) {}

    if (!mounted) return false;

    await showDialog(
      context: context,
      barrierDismissible: false,
      builder: (dialogCtx) {
        return StatefulBuilder(
          builder: (context, setDialogState) {
            autoCheckTimer ??= Timer.periodic(const Duration(seconds: 3), (timer) async {
              try {
                await FirebaseAuth.instance.currentUser?.reload();
                final user = FirebaseAuth.instance.currentUser;
                if (user != null && user.emailVerified) {
                  timer.cancel();
                  isVerified = true;
                  if (dialogCtx.mounted) {
                    Navigator.pop(dialogCtx);
                  }
                }
              } catch (_) {}
            });

            return AlertDialog(
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
              title: Row(
                children: [
                  const Icon(Icons.mark_email_read_rounded, color: AppColors.primary, size: 28),
                  const Gap(10),
                  Expanded(
                    child: Text(tr.get('email_verification_title'), style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),
                  ),
                ],
              ),
              content: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Container(
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: AppColors.primary.withValues(alpha: 0.1),
                      borderRadius: BorderRadius.circular(12),
                    ),
                    child: Row(
                      children: [
                        const Icon(Icons.email_outlined, color: AppColors.primary),
                        const Gap(10),
                        Expanded(
                          child: Text(
                            email,
                            style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 13),
                            overflow: TextOverflow.ellipsis,
                          ),
                        ),
                      ],
                    ),
                  ),
                  const Gap(16),
                  Text(
                    tr.get('email_verification_instructions'),
                    style: const TextStyle(fontSize: 13, height: 1.4),
                  ),
                  const Gap(16),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      const SizedBox(
                        width: 16,
                        height: 16,
                        child: CircularProgressIndicator(strokeWidth: 2, color: AppColors.primary),
                      ),
                      const Gap(10),
                      Text(
                        tr.get('confirming_realtime'),
                        style: TextStyle(fontSize: 12, color: Colors.grey.shade600, fontStyle: FontStyle.italic),
                      ),
                    ],
                  ),
                ],
              ),
              actionsAlignment: MainAxisAlignment.spaceBetween,
              actions: [
                TextButton.icon(
                  icon: const Icon(Icons.refresh_rounded, size: 18),
                  onPressed: () async {
                    try {
                      await FirebaseAuth.instance.currentUser?.sendEmailVerification();
                      if (dialogCtx.mounted) {
                        ScaffoldMessenger.of(dialogCtx).showSnackBar(
                          SnackBar(content: Text(tr.get('code_resent'))),
                        );
                      }
                    } catch (_) {}
                  },
                  label: Text(tr.get('resend_email')),
                ),
                ElevatedButton(
                  style: ElevatedButton.styleFrom(
                    backgroundColor: AppColors.primary,
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14)),
                  ),
                  onPressed: () async {
                    try {
                      await FirebaseAuth.instance.currentUser?.reload();
                    } catch (_) {}
                    final user = FirebaseAuth.instance.currentUser;
                    if (user != null && user.emailVerified) {
                      isVerified = true;
                      autoCheckTimer?.cancel();
                      if (dialogCtx.mounted) Navigator.pop(dialogCtx);
                    } else {
                      if (dialogCtx.mounted) {
                        ScaffoldMessenger.of(dialogCtx).showSnackBar(
                          SnackBar(
                            content: Text(tr.get('email_not_confirmed')),
                            backgroundColor: Colors.orangeAccent,
                          ),
                        );
                      }
                    }
                  },
                  child: Text(tr.get('i_have_confirmed'), style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
                ),
              ],
            );
          },
        );
      },
    );

    autoCheckTimer?.cancel();
    return isVerified;
  }

  Future<void> _handleGoogleSignIn() async {
    setState(() => _isSubmitting = true);
    try {
      UserCredential? userCredential;
      if (kIsWeb) {
        final googleProvider = GoogleAuthProvider();
        googleProvider.addScope('email');
        googleProvider.addScope('profile');
        userCredential = await FirebaseAuth.instance.signInWithPopup(googleProvider);
      } else {
        final GoogleSignIn googleSignIn = GoogleSignIn(
          serverClientId: '9363680432-leaci7t7klk0204840r8gkdi03m2d3o6.apps.googleusercontent.com',
        );
        try {
          await googleSignIn.signOut();
        } catch (_) {}
        final GoogleSignInAccount? googleUser = await googleSignIn.signIn();
        if (googleUser == null) {
          setState(() => _isSubmitting = false);
          return;
        }
        final GoogleSignInAuthentication googleAuth = await googleUser.authentication;
        final OAuthCredential credential = GoogleAuthProvider.credential(
          accessToken: googleAuth.accessToken,
          idToken: googleAuth.idToken,
        );
        userCredential = await FirebaseAuth.instance.signInWithCredential(credential);
      }

      final user = userCredential.user;
      if (user != null) {
        _authMethod = 'google';
        if (_nameController.text.isEmpty && user.displayName != null) {
          _nameController.text = user.displayName!;
        }
        if (user.photoURL != null && !_uploadedPhotoUrls.contains(user.photoURL)) {
          _uploadedPhotoUrls.insert(0, user.photoURL!);
        }

        setState(() {
          _isSubmitting = false;
          _currentStep = 4; // Advance directly to Profile Details
        });
      } else {
        setState(() => _isSubmitting = false);
      }
    } catch (e) {
      setState(() => _isSubmitting = false);
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Google Sign-In Error: $e'), backgroundColor: Colors.redAccent),
        );
      }
    }
  }

  Future<void> _nextStep() async {
    final tr = ref.read(appTranslationsProvider);
    if (!_validateStep()) return;

    if (_currentStep == 0) {
      setState(() => _currentStep = 1);
    } else if (_currentStep == 1) {
      setState(() => _currentStep = 2);
    } else if (_currentStep == 2) {
      setState(() => _currentStep = 3);
    } else if (_currentStep == 3) {
      if (_authMethod == 'phone') {
        if (_isPhoneVerified) {
          setState(() => _currentStep = 4);
        }
        return;
      } else if (_authMethod == 'email') {
        final email = _emailController.text.trim();
        final password = _passwordController.text.trim();

        if (email.isNotEmpty && password.length >= 6) {
          setState(() => _isSubmitting = true);
          try {
            await FirebaseAuth.instance.createUserWithEmailAndPassword(
              email: email,
              password: password,
            );
          } on FirebaseAuthException catch (e) {
            if (e.code == 'email-already-in-use') {
              try {
                await FirebaseAuth.instance.signInWithEmailAndPassword(
                  email: email,
                  password: password,
                );
              } on FirebaseAuthException catch (_) {
                setState(() => _isSubmitting = false);
                if (mounted) {
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(
                      content: Text(tr.get('email_exists_error')),
                      backgroundColor: Colors.redAccent,
                    ),
                  );
                }
                return;
              }
            } else {
              setState(() => _isSubmitting = false);
              if (mounted) {
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(
                    content: Text(e.message ?? tr.get('phone_auth_failed')),
                    backgroundColor: Colors.redAccent,
                  ),
                );
              }
              return;
            }
          }

          setState(() => _isSubmitting = false);

          // Real Firebase Email Verification
          final verified = await _showEmailVerificationDialog(email);
          if (!verified) {
            if (mounted) {
              ScaffoldMessenger.of(context).showSnackBar(
                SnackBar(
                  content: Text(tr.get('email_verification_required')),
                  backgroundColor: Colors.orangeAccent,
                ),
              );
            }
            return;
          }

          setState(() => _currentStep = 4);
        }
      }
    } else if (_currentStep == 4) {
      await _completeRegistration();
    }
  }

  Future<void> _completeRegistration() async {
    final tr = ref.read(appTranslationsProvider);
    setState(() => _isSubmitting = true);

    final finalCity = _customCityController.text.trim().isNotEmpty
        ? _customCityController.text.trim()
        : _selectedCity;

    final finalPhotos = List<String>.from(_uploadedPhotoUrls);

    final age = int.tryParse(_ageController.text.trim()) ?? 25;
    final name = _nameController.text.trim().isNotEmpty ? _nameController.text.trim() : tr.get('spark_member');
    final bio = _bioController.text.trim().isNotEmpty ? _bioController.text.trim() : tr.get('bio_preset_authentic');

    final authUser = FirebaseAuth.instance.currentUser;
    final uid = authUser?.uid ?? 'user_${DateTime.now().millisecondsSinceEpoch}';

    String authMethodStr = 'Email & Password ✉️';
    if (_authMethod == 'phone') {
      authMethodStr = 'Phone 📱';
    } else if (_authMethod == 'google') {
      authMethodStr = 'Google 🌐';
    }

    final profile = UserProfile(
      id: uid,
      name: name,
      age: age,
      country: _selectedCountry,
      city: finalCity,
      bio: bio,
      intention: _selectedIntention,
      gender: _gender,
      lookingForGender: _lookingForGender,
      likes: _selectedLikes.toList(),
      dislikes: _selectedDislikes.toList(),
      photoUrls: finalPhotos,
      statusNote: _statusNoteController.text.trim(),
      authMethod: authMethodStr,
      email: authUser?.email ?? _emailController.text.trim(),
      phoneNumber: authUser?.phoneNumber ?? (_authMethod == 'phone' ? _fullPhoneNumber : null),
      createdAt: DateTime.now(),
      // No automatic trial: new users start on the free tier (see
      // UserProfile). Verification is granted via the safety/admin flow,
      // never self-asserted at signup.
      isVerified: false,
    );

    try {
      await FirebaseFirestore.instance.collection('users').doc(uid).set(profile.toMap());
    } catch (_) {}

    ref.read(currentUserNotifierProvider.notifier).updateProfile(profile);

    final analytics = ref.read(analyticsServiceProvider);
    analytics.logSignUpComplete(authMethodStr);
    analytics.logProfileComplete();

    setState(() => _isSubmitting = false);

    if (mounted) {
      context.go('/discovery');
    }
  }

  Future<void> _pickPhoto() async {
    setState(() => _isUploadingPhoto = true);
    try {
      final fileData = await _mediaService.pickImageFileData();
      if (fileData != null) {
        final compressed = await _mediaService.compressImage(inputBytes: fileData.bytes);
        final base64String = base64Encode(compressed.bytes);
        final dataUri = 'data:image/jpeg;base64,$base64String';
        setState(() {
          _uploadedPhotoUrls.add(dataUri);
        });
      }
    } catch (_) {}
    setState(() => _isUploadingPhoto = false);
  }

  @override
  Widget build(BuildContext context) {
    final tr = ref.watch(appTranslationsProvider);

    return ResponsiveLayout(
      child: Scaffold(
        backgroundColor: const Color(0xFF140824),
        appBar: AppBar(
          backgroundColor: Colors.transparent,
          elevation: 0,
          toolbarHeight: 64,
          leading: _currentStep > 0
              ? IconButton(
                  icon: const Icon(Icons.arrow_back_ios_new_rounded, color: Colors.white),
                  onPressed: () {
                    setState(() => _currentStep -= 1);
                  },
                )
              : IconButton(
                  icon: const Icon(Icons.close_rounded, color: Colors.white),
                  onPressed: () => context.go('/welcome'),
                ),
          title: ConstrainedBox(
            constraints: const BoxConstraints(maxHeight: 52, maxWidth: 280),
            child: Image.asset(
              'assets/images/app_logo_horizontal.png',
              height: 50,
              fit: BoxFit.contain,
            ),
          ),
          centerTitle: true,
        ),
        body: SafeArea(
          child: Column(
            children: [
              // Step Progress Indicator (5 Steps: 0 Country -> 1 Language -> 2 Identity -> 3 Auth -> 4 Profile)
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 8),
                child: Row(
                  children: List.generate(5, (index) {
                    final isActive = index <= _currentStep;
                    final isCurrent = index == _currentStep;
                    return Expanded(
                      child: Container(
                        height: 5,
                        margin: const EdgeInsets.symmetric(horizontal: 3),
                        decoration: BoxDecoration(
                          gradient: isActive ? AppColors.primaryGradient : null,
                          color: isActive ? null : Colors.white.withValues(alpha: 0.15),
                          borderRadius: BorderRadius.circular(3),
                          boxShadow: isCurrent
                              ? [
                                  BoxShadow(
                                    color: AppColors.primary.withValues(alpha: 0.6),
                                    blurRadius: 8,
                                    spreadRadius: 1,
                                  ),
                                ]
                              : null,
                        ),
                      ),
                    );
                  }),
                ),
              ),

              const Gap(10),

              // Main Step View
              Expanded(
                child: SingleChildScrollView(
                  padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12),
                  child: _buildCurrentStep(tr),
                ),
              ),

              // Bottom Navigation Bar
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 16),
                child: SizedBox(
                  width: double.infinity,
                  height: 56,
                  child: ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: AppColors.primary,
                      elevation: 8,
                      shadowColor: AppColors.primary.withValues(alpha: 0.5),
                      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(28)),
                    ),
                    onPressed: _isSubmitting ? null : _nextStep,
                    child: _isSubmitting
                        ? const SizedBox(
                            width: 22,
                            height: 22,
                            child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2.5),
                          )
                        : Text(
                            _currentStep == 4 ? tr.get('complete_profile') : tr.get('continue_btn'),
                            style: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold, color: Colors.white),
                          ),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildCurrentStep(AppTranslations tr) {
    switch (_currentStep) {
      case 0:
        return _buildCountryStep(tr);
      case 1:
        return _buildLanguageStep(tr);
      case 2:
        return _buildGenderStep(tr);
      case 3:
        return _buildAuthStep(tr);
      case 4:
        return _buildProfileDetailsStep(tr);
      default:
        return const SizedBox.shrink();
    }
  }

  // STEP 0: Choose Country / Region & City
  Widget _buildCountryStep(AppTranslations tr) {
    final filteredCountries = GlobalConstants.allCountries.where((c) {
      if (_countrySearchQuery.isEmpty) return true;
      return c.toLowerCase().contains(_countrySearchQuery.toLowerCase());
    }).toList();

    final availableCities = GlobalConstants.countryCities[_selectedCountry] ?? ['Any City / Area'];

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          tr.get('choose_country'),
          style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w900, color: Colors.white),
        ),
        const Gap(6),
        Text(
          tr.get('choose_country_sub'),
          style: TextStyle(fontSize: 14, color: Colors.white.withValues(alpha: 0.75), height: 1.4),
        ),
        const Gap(20),

        // Quick Pick Flags Bar
        Text(
          tr.get('popular_regions'),
          style: const TextStyle(color: Colors.white70, fontSize: 13, fontWeight: FontWeight.w600),
        ),
        const Gap(8),
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          child: Row(
            children: GlobalConstants.popularCountries.take(8).map((country) {
              final isSelected = _selectedCountry == country;
              return Padding(
                padding: const EdgeInsets.only(right: 8),
                child: ChoiceChip(
                  label: Text(tr.localizeCountry(country)),
                  selected: isSelected,
                  selectedColor: AppColors.primary,
                  backgroundColor: Colors.white.withValues(alpha: 0.08),
                  labelStyle: TextStyle(
                    color: isSelected ? Colors.white : Colors.white70,
                    fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                    fontSize: 12,
                  ),
                  onSelected: (_) {
                    setState(() {
                      _selectedCountry = country;
                      final cities = GlobalConstants.countryCities[country] ?? [];
                      if (cities.isNotEmpty) {
                        _selectedCity = cities.first;
                      }
                    });
                  },
                ),
              );
            }).toList(),
          ),
        ),

        const Gap(16),

        // Country Search TextField
        TextField(
          controller: _countrySearchController,
          style: const TextStyle(color: Colors.white),
          decoration: InputDecoration(
            hintText: tr.get('search_country'),
            hintStyle: TextStyle(color: Colors.white.withValues(alpha: 0.4)),
            prefixIcon: const Icon(Icons.search_rounded, color: AppColors.primary),
            filled: true,
            fillColor: Colors.white.withValues(alpha: 0.08),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
          ),
          onChanged: (val) {
            setState(() {
              _countrySearchQuery = val;
            });
          },
        ),

        const Gap(12),

        // Country Selection List
        Container(
          height: 180,
          decoration: BoxDecoration(
            color: Colors.white.withValues(alpha: 0.05),
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: Colors.white.withValues(alpha: 0.08)),
          ),
          child: ListView.separated(
            padding: const EdgeInsets.symmetric(vertical: 6),
            itemCount: filteredCountries.length,
            separatorBuilder: (_, _) => Divider(color: Colors.white.withValues(alpha: 0.06), height: 1),
            itemBuilder: (context, index) {
              final country = filteredCountries[index];
              final isSelected = _selectedCountry == country;
              return ListTile(
                dense: true,
                title: Text(
                  tr.localizeCountry(country),
                  style: TextStyle(
                    color: isSelected ? Colors.white : Colors.white70,
                    fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                  ),
                ),
                trailing: isSelected ? const Icon(Icons.check_circle_rounded, color: AppColors.primary, size: 20) : null,
                onTap: () {
                  setState(() {
                    _selectedCountry = country;
                    final cities = GlobalConstants.countryCities[country] ?? [];
                    if (cities.isNotEmpty) {
                      _selectedCity = cities.first;
                    }
                  });
                },
              );
            },
          ),
        ),

        const Gap(20),

        // City / Area Selection
        Text(
          tr.get('select_city'),
          style: const TextStyle(color: Colors.white, fontSize: 16, fontWeight: FontWeight.bold),
        ),
        const Gap(10),

        Container(
          padding: const EdgeInsets.symmetric(horizontal: 16),
          decoration: BoxDecoration(
            color: Colors.white.withValues(alpha: 0.08),
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: Colors.white.withValues(alpha: 0.1)),
          ),
          child: DropdownButtonHideUnderline(
            child: DropdownButton<String>(
              isExpanded: true,
              dropdownColor: const Color(0xFF200B33),
              value: availableCities.contains(_selectedCity) ? _selectedCity : availableCities.first,
              items: availableCities.map((city) {
                return DropdownMenuItem(
                  value: city,
                  child: Text(city, style: const TextStyle(color: Colors.white)),
                );
              }).toList(),
              onChanged: (val) {
                if (val != null) {
                  setState(() => _selectedCity = val);
                }
              },
            ),
          ),
        ),

        const Gap(12),

        // Custom City input option
        TextField(
          controller: _customCityController,
          style: const TextStyle(color: Colors.white),
          decoration: InputDecoration(
            hintText: tr.get('custom_city_hint'),
            hintStyle: TextStyle(color: Colors.white.withValues(alpha: 0.4), fontSize: 13),
            prefixIcon: const Icon(Icons.location_on_outlined, color: Colors.white54),
            filled: true,
            fillColor: Colors.white.withValues(alpha: 0.05),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
          ),
        ),
      ],
    );
  }

  // STEP 1: Choose Language
  Widget _buildLanguageStep(AppTranslations tr) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          tr.get('choose_language'),
          style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w900, color: Colors.white),
        ),
        const Gap(6),
        Text(
          tr.get('choose_language_sub'),
          style: TextStyle(fontSize: 14, color: Colors.white.withValues(alpha: 0.75), height: 1.4),
        ),
        const Gap(20),

        ListView.builder(
          shrinkWrap: true,
          physics: const NeverScrollableScrollPhysics(),
          itemCount: GlobalConstants.supportedLanguages.length,
          itemBuilder: (context, index) {
            final lang = GlobalConstants.supportedLanguages[index];
            final isSelected = _selectedLanguageCode == lang['code'];

            return Container(
              margin: const EdgeInsets.only(bottom: 10),
              decoration: BoxDecoration(
                color: isSelected ? AppColors.primary.withValues(alpha: 0.18) : Colors.white.withValues(alpha: 0.05),
                borderRadius: BorderRadius.circular(16),
                border: Border.all(
                  color: isSelected ? AppColors.primary : Colors.white.withValues(alpha: 0.12),
                  width: isSelected ? 2 : 1,
                ),
              ),
              child: ListTile(
                leading: Text(lang['flag']!, style: const TextStyle(fontSize: 26)),
                title: Text(
                  '${lang['native']} (${lang['name']})',
                  style: TextStyle(
                    color: Colors.white,
                    fontWeight: isSelected ? FontWeight.bold : FontWeight.w500,
                  ),
                ),
                subtitle: Text(
                  tr.get('lang_sub_${lang['code']}'),
                  style: TextStyle(color: Colors.white.withValues(alpha: 0.6), fontSize: 12),
                ),
                trailing: isSelected
                    ? const Icon(Icons.check_circle_rounded, color: AppColors.primary, size: 24)
                    : Icon(Icons.circle_outlined, color: Colors.white.withValues(alpha: 0.3), size: 24),
                onTap: () {
                  setState(() {
                    _selectedLanguageCode = lang['code']!;
                  });
                  ref.read(appLocaleProvider.notifier).setLanguageCode(lang['code']!);
                },
              ),
            );
          },
        ),
      ],
    );
  }

  // STEP 2: Identity & Gender Orientation
  Widget _buildGenderStep(AppTranslations tr) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          tr.get('gender_title'),
          style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w900, color: Colors.white),
        ),
        const Gap(6),
        Text(
          tr.get('gender_sub'),
          style: TextStyle(fontSize: 14, color: Colors.white.withValues(alpha: 0.75), height: 1.4),
        ),
        const Gap(24),

        // I AM A...
        Text(
          tr.get('i_am_a'),
          style: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        const Gap(12),
        Column(
          children: GlobalConstants.genderOptions.map((g) {
            final isSelected = _gender == g;
            String label = g;
            if (g == 'Man 👨') label = tr.get('man');
            if (g == 'Woman 👩') label = tr.get('woman');
            if (g == 'Non-Binary / Other 🌈') label = tr.get('non_binary');
            return Container(
              margin: const EdgeInsets.only(bottom: 10),
              child: InkWell(
                borderRadius: BorderRadius.circular(16),
                onTap: () => setState(() => _gender = g),
                child: Container(
                  padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 16),
                  decoration: BoxDecoration(
                    color: isSelected ? AppColors.primary.withValues(alpha: 0.2) : Colors.white.withValues(alpha: 0.05),
                    borderRadius: BorderRadius.circular(16),
                    border: Border.all(
                      color: isSelected ? AppColors.primary : Colors.white.withValues(alpha: 0.12),
                      width: isSelected ? 2 : 1,
                    ),
                  ),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(label, style: const TextStyle(color: Colors.white, fontSize: 16, fontWeight: FontWeight.w600)),
                      if (isSelected) const Icon(Icons.check_circle_rounded, color: AppColors.primary, size: 22),
                    ],
                  ),
                ),
              ),
            );
          }).toList(),
        ),

        const Gap(24),

        // LOOKING FOR...
        Text(
          tr.get('looking_for'),
          style: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        const Gap(12),
        Column(
          children: GlobalConstants.lookingForOptions.map((opt) {
            final isSelected = _lookingForGender == opt;
            String label = opt;
            if (opt == 'Women 👩') label = tr.get('looking_women');
            if (opt == 'Men 👨') label = tr.get('looking_men');
            if (opt == 'Everyone (Both) 🌍') label = tr.get('looking_everyone');
            return Container(
              margin: const EdgeInsets.only(bottom: 10),
              child: InkWell(
                borderRadius: BorderRadius.circular(16),
                onTap: () => setState(() => _lookingForGender = opt),
                child: Container(
                  padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 16),
                  decoration: BoxDecoration(
                    color: isSelected ? AppColors.primary.withValues(alpha: 0.2) : Colors.white.withValues(alpha: 0.05),
                    borderRadius: BorderRadius.circular(16),
                    border: Border.all(
                      color: isSelected ? AppColors.primary : Colors.white.withValues(alpha: 0.12),
                      width: isSelected ? 2 : 1,
                    ),
                  ),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(label, style: const TextStyle(color: Colors.white, fontSize: 16, fontWeight: FontWeight.w600)),
                      if (isSelected) const Icon(Icons.check_circle_rounded, color: AppColors.primary, size: 22),
                    ],
                  ),
                ),
              ),
            );
          }).toList(),
        ),
      ],
    );
  }

  // STEP 3: Account / Authentication
  Widget _buildAuthStep(AppTranslations tr) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          tr.get('account_setup'),
          style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w900, color: Colors.white),
        ),
        const Gap(6),
        Text(
          tr.get('sign_in_subtitle'),
          style: TextStyle(fontSize: 14, color: Colors.white.withValues(alpha: 0.75), height: 1.4),
        ),
        const Gap(20),

        // Auth Method Switcher (Phone / Email)
        Container(
          padding: const EdgeInsets.all(4),
          decoration: BoxDecoration(
            color: Colors.white.withValues(alpha: 0.08),
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: Colors.white.withValues(alpha: 0.12)),
          ),
          child: Row(
            children: [
              Expanded(
                child: InkWell(
                  borderRadius: BorderRadius.circular(12),
                  onTap: () => setState(() => _authMethod = 'phone'),
                  child: Container(
                    padding: const EdgeInsets.symmetric(vertical: 12),
                    decoration: BoxDecoration(
                      color: _authMethod == 'phone' ? AppColors.primary : Colors.transparent,
                      borderRadius: BorderRadius.circular(12),
                    ),
                    alignment: Alignment.center,
                    child: Text(
                      tr.get('auth_phone_tab'),
                      style: TextStyle(
                        color: Colors.white,
                        fontWeight: _authMethod == 'phone' ? FontWeight.bold : FontWeight.normal,
                        fontSize: 14,
                      ),
                    ),
                  ),
                ),
              ),
              Expanded(
                child: InkWell(
                  borderRadius: BorderRadius.circular(12),
                  onTap: () => setState(() => _authMethod = 'email'),
                  child: Container(
                    padding: const EdgeInsets.symmetric(vertical: 12),
                    decoration: BoxDecoration(
                      color: _authMethod == 'email' ? AppColors.primary : Colors.transparent,
                      borderRadius: BorderRadius.circular(12),
                    ),
                    alignment: Alignment.center,
                    child: Text(
                      tr.get('auth_email_tab'),
                      style: TextStyle(
                        color: Colors.white,
                        fontWeight: _authMethod == 'email' ? FontWeight.bold : FontWeight.normal,
                        fontSize: 14,
                      ),
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),

        const Gap(24),

        if (_authMethod == 'phone')
          _buildPhoneAuthSignupSection(tr)
        else
          _buildEmailAuthSignupSection(tr),

        const Gap(24),

        Row(
          children: [
            Expanded(child: Divider(color: Colors.white.withValues(alpha: 0.15))),
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 12),
              child: Text(tr.get('or_continue_with'), style: TextStyle(color: Colors.white.withValues(alpha: 0.6), fontSize: 13)),
            ),
            Expanded(child: Divider(color: Colors.white.withValues(alpha: 0.15))),
          ],
        ),

        const Gap(20),

        // Google Sign-In One-Tap Button
        SizedBox(
          width: double.infinity,
          height: 52,
          child: OutlinedButton(
            style: OutlinedButton.styleFrom(
              backgroundColor: Colors.white,
              side: BorderSide.none,
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
            ),
            onPressed: _isSubmitting ? null : _handleGoogleSignIn,
            child: Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Image.asset('assets/images/google_logo.png', height: 22, errorBuilder: (context, error, stackTrace) => const Icon(Icons.g_mobiledata, color: Colors.black)),
                const Gap(12),
                Text(
                  tr.get('continue_with_google'),
                  style: const TextStyle(color: Colors.black87, fontSize: 15, fontWeight: FontWeight.bold),
                ),
              ],
            ),
          ),
        ),
      ],
    );
  }

  Widget _buildPhoneAuthSignupSection(AppTranslations tr) {
    if (_isPhoneVerified) {
      return Container(
        padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(
          color: Colors.green.withValues(alpha: 0.15),
          borderRadius: BorderRadius.circular(16),
          border: Border.all(color: Colors.greenAccent),
        ),
        child: Row(
          children: [
            const Icon(Icons.check_circle_rounded, color: Colors.greenAccent, size: 28),
            const Gap(12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    tr.get('phone_verification_success'),
                    style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 15),
                  ),
                  const Gap(4),
                  Text(
                    _fullPhoneNumber,
                    style: TextStyle(color: Colors.white.withValues(alpha: 0.8), fontSize: 13),
                  ),
                ],
              ),
            ),
          ],
        ),
      );
    }

    if (_codeSent) {
      return Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Container(
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(
              color: AppColors.primary.withValues(alpha: 0.15),
              borderRadius: BorderRadius.circular(16),
              border: Border.all(color: AppColors.primary.withValues(alpha: 0.3)),
            ),
            child: Row(
              children: [
                const Icon(Icons.mark_chat_read_rounded, color: AppColors.primary, size: 24),
                const Gap(12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        tr.get('sms_code_sent_to'),
                        style: TextStyle(fontSize: 12, color: Colors.white.withValues(alpha: 0.7)),
                      ),
                      const Gap(2),
                      Text(
                        _fullPhoneNumber,
                        style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.white),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
          const Gap(20),

          TextField(
            controller: _smsCodeController,
            keyboardType: TextInputType.number,
            maxLength: 6,
            textAlign: TextAlign.center,
            style: const TextStyle(color: Colors.white, fontSize: 24, letterSpacing: 8, fontWeight: FontWeight.bold),
            decoration: InputDecoration(
              counterText: '',
              labelText: tr.get('enter_sms_code'),
              labelStyle: const TextStyle(color: Colors.white70),
              prefixIcon: const Icon(Icons.pin_outlined, color: AppColors.primary),
              filled: true,
              fillColor: Colors.white.withValues(alpha: 0.08),
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
            ),
          ),
          const Gap(16),

          ElevatedButton(
            onPressed: _isVerifyingCode ? null : _verifyPhoneSmsCode,
            style: ElevatedButton.styleFrom(
              backgroundColor: AppColors.primary,
              padding: const EdgeInsets.symmetric(vertical: 14),
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
            ),
            child: _isVerifyingCode
                ? const SizedBox(
                    height: 20,
                    width: 20,
                    child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2),
                  )
                : Text(
                    tr.get('verify_code'),
                    style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.white),
                  ),
          ),
          const Gap(12),

          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              TextButton.icon(
                icon: const Icon(Icons.arrow_back_rounded, size: 16, color: Colors.white70),
                onPressed: () {
                  setState(() {
                    _codeSent = false;
                    _smsCodeController.clear();
                  });
                },
                label: Text(tr.get('change_number'), style: const TextStyle(fontSize: 13, color: Colors.white70)),
              ),
              TextButton.icon(
                icon: const Icon(Icons.refresh_rounded, size: 16, color: Colors.white70),
                onPressed: _isSendingCode ? null : _sendPhoneVerificationCode,
                label: Text(tr.get('resend_code'), style: const TextStyle(fontSize: 13, color: Colors.white70)),
              ),
            ],
          ),
        ],
      );
    }

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Country Calling Code Picker
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
              decoration: BoxDecoration(
                color: Colors.white.withValues(alpha: 0.08),
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: Colors.white.withValues(alpha: 0.12)),
              ),
              child: DropdownButtonHideUnderline(
                child: DropdownButton<String>(
                  value: _selectedCountryCode,
                  dropdownColor: const Color(0xFF200B33),
                  items: GlobalConstants.phoneCountryCodes.map((item) {
                    return DropdownMenuItem<String>(
                      value: item['code'],
                      child: Text(
                        '${item['code']} (${item['country']?.split(' ').last ?? ''})',
                        style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w600, color: Colors.white),
                      ),
                    );
                  }).toList(),
                  onChanged: (val) {
                    if (val != null) setState(() => _selectedCountryCode = val);
                  },
                ),
              ),
            ),
            const Gap(10),

            // Phone Number Input
            Expanded(
              child: TextField(
                controller: _phoneController,
                keyboardType: TextInputType.phone,
                style: const TextStyle(color: Colors.white),
                decoration: InputDecoration(
                  labelText: tr.get('phone_number'),
                  labelStyle: const TextStyle(color: Colors.white70),
                  hintText: '84 123 4567',
                  hintStyle: TextStyle(color: Colors.white.withValues(alpha: 0.3)),
                  prefixIcon: const Icon(Icons.phone_android_rounded, color: AppColors.primary),
                  filled: true,
                  fillColor: Colors.white.withValues(alpha: 0.08),
                  border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
                ),
              ),
            ),
          ],
        ),
        const Gap(16),

        ElevatedButton(
          onPressed: _isSendingCode ? null : _sendPhoneVerificationCode,
          style: ElevatedButton.styleFrom(
            backgroundColor: AppColors.primary,
            padding: const EdgeInsets.symmetric(vertical: 14),
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
          ),
          child: _isSendingCode
              ? const SizedBox(
                  height: 20,
                  width: 20,
                  child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2),
                )
              : Text(
                  tr.get('send_code'),
                  style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.white),
                ),
        ),
      ],
    );
  }

  Widget _buildEmailAuthSignupSection(AppTranslations tr) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // Email Field
        TextField(
          controller: _emailController,
          keyboardType: TextInputType.emailAddress,
          style: const TextStyle(color: Colors.white),
          decoration: InputDecoration(
            labelText: tr.get('email_address'),
            labelStyle: const TextStyle(color: Colors.white70),
            prefixIcon: const Icon(Icons.email_outlined, color: AppColors.primary),
            filled: true,
            fillColor: Colors.white.withValues(alpha: 0.08),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
          ),
        ),

        const Gap(16),

        // Password Field
        TextField(
          controller: _passwordController,
          obscureText: !_isPasswordVisible,
          style: const TextStyle(color: Colors.white),
          onChanged: (_) => setState(() {}),
          decoration: InputDecoration(
            labelText: tr.get('password'),
            labelStyle: const TextStyle(color: Colors.white70),
            prefixIcon: const Icon(Icons.lock_outline, color: AppColors.primary),
            suffixIcon: IconButton(
              icon: Icon(_isPasswordVisible ? Icons.visibility_off : Icons.visibility, color: Colors.white54),
              onPressed: () => setState(() => _isPasswordVisible = !_isPasswordVisible),
            ),
            filled: true,
            fillColor: Colors.white.withValues(alpha: 0.08),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
          ),
        ),

        if (_passwordController.text.isNotEmpty) ...[
          const Gap(10),
          ClipRRect(
            borderRadius: BorderRadius.circular(4),
            child: LinearProgressIndicator(
              value: _passwordStrength,
              color: _passwordStrengthColor,
              backgroundColor: Colors.white12,
              minHeight: 5,
            ),
          ),
          const Gap(6),
          Text(
            _passwordStrengthText,
            style: TextStyle(color: _passwordStrengthColor, fontSize: 12, fontWeight: FontWeight.w600),
          ),
        ],
      ],
    );
  }

  // STEP 4: Profile Details & Photos
  Widget _buildProfileDetailsStep(AppTranslations tr) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          tr.get('profile_details'),
          style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w900, color: Colors.white),
        ),
        const Gap(6),
        Text(
          tr.get('profile_details_sub'),
          style: TextStyle(fontSize: 14, color: Colors.white.withValues(alpha: 0.75), height: 1.4),
        ),
        const Gap(20),

        // Name
        TextField(
          controller: _nameController,
          style: const TextStyle(color: Colors.white),
          decoration: InputDecoration(
            labelText: tr.get('first_name'),
            labelStyle: const TextStyle(color: Colors.white70),
            prefixIcon: const Icon(Icons.person_outline, color: AppColors.primary),
            filled: true,
            fillColor: Colors.white.withValues(alpha: 0.08),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
          ),
        ),

        const Gap(14),

        // Age
        TextField(
          controller: _ageController,
          keyboardType: TextInputType.number,
          style: const TextStyle(color: Colors.white),
          decoration: InputDecoration(
            labelText: tr.get('age_label'),
            labelStyle: const TextStyle(color: Colors.white70),
            prefixIcon: const Icon(Icons.cake_outlined, color: AppColors.primary),
            errorText: _ageError,
            filled: true,
            fillColor: Colors.white.withValues(alpha: 0.08),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
          ),
        ),

        const Gap(14),

        // Bio
        TextField(
          controller: _bioController,
          maxLines: 3,
          style: const TextStyle(color: Colors.white),
          decoration: InputDecoration(
            labelText: tr.get('bio'),
            hintText: tr.get('bio_hint'),
            labelStyle: const TextStyle(color: Colors.white70),
            hintStyle: TextStyle(color: Colors.white.withValues(alpha: 0.35), fontSize: 13),
            filled: true,
            fillColor: Colors.white.withValues(alpha: 0.08),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide.none),
          ),
        ),

        const Gap(20),

        // Photos Grid & Picker
        Text(
          tr.get('profile_photos'),
          style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        const Gap(10),

        SizedBox(
          height: 110,
          child: ListView(
            scrollDirection: Axis.horizontal,
            children: [
              // Add photo button
              GestureDetector(
                onTap: _isUploadingPhoto ? null : _pickPhoto,
                child: Container(
                  width: 90,
                  height: 110,
                  margin: const EdgeInsets.only(right: 12),
                  decoration: BoxDecoration(
                    color: Colors.white.withValues(alpha: 0.08),
                    borderRadius: BorderRadius.circular(16),
                    border: Border.all(color: AppColors.primary.withValues(alpha: 0.5), width: 1.5),
                  ),
                  child: Center(
                    child: _isUploadingPhoto
                        ? const CircularProgressIndicator(color: AppColors.primary, strokeWidth: 2)
                        : Column(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              const Icon(Icons.add_a_photo_rounded, color: AppColors.primary, size: 28),
                              const Gap(4),
                              Text(tr.get('upload_photo'), style: const TextStyle(color: Colors.white70, fontSize: 11)),
                            ],
                          ),
                  ),
                ),
              ),

              // Uploaded photos
              ..._uploadedPhotoUrls.map((url) {
                return Stack(
                  children: [
                    Container(
                      width: 90,
                      height: 110,
                      margin: const EdgeInsets.only(right: 12),
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(16),
                      ),
                      child: ClipRRect(
                        borderRadius: BorderRadius.circular(16),
                        child: SafeImage(url: url, fit: BoxFit.cover),
                      ),
                    ),
                    Positioned(
                      top: 4,
                      right: 16,
                      child: GestureDetector(
                        onTap: () => setState(() => _uploadedPhotoUrls.remove(url)),
                        child: Container(
                          padding: const EdgeInsets.all(3),
                          decoration: const BoxDecoration(color: Colors.black87, shape: BoxShape.circle),
                          child: const Icon(Icons.close, color: Colors.white, size: 14),
                        ),
                      ),
                    ),
                  ],
                );
              }),
            ],
          ),
        ),

        const Gap(22),

        // Relationship Intentions
        Text(
          tr.get('relationship_goals'),
          style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        const Gap(10),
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
                color: isSelected ? Colors.white : Colors.white70,
                fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
              ),
              onSelected: (_) => setState(() => _selectedIntention = tag),
            );
          }).toList(),
        ),

        const Gap(22),

        // Passions / Hobbies
        Text(
          '${tr.get('interests_hobbies')} (Pick 3+):',
          style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        const Gap(10),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: GlobalConstants.likesTags.map((like) {
            final isSelected = _selectedLikes.contains(like);
            return FilterChip(
              label: Text(tr.localizeTag(like)),
              selected: isSelected,
              selectedColor: AppColors.primary,
              backgroundColor: Colors.white.withValues(alpha: 0.08),
              labelStyle: TextStyle(
                color: isSelected ? Colors.white : Colors.white70,
                fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
              ),
              onSelected: (selected) {
                setState(() {
                  if (selected) {
                    _selectedLikes.add(like);
                  } else {
                    _selectedLikes.remove(like);
                  }
                });
              },
            );
          }).toList(),
        ),
      ],
    );
  }
}
