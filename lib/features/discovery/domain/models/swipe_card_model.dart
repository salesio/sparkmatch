import 'package:equatable/equatable.dart';
import '../../../profile/domain/models/user_profile.dart';

enum SwipeDirection { left, right, up, none }

class SwipeCardModel extends Equatable {
  final UserProfile profile;
  final int compatibilityScore;
  final double distanceKm;
  final SwipeDirection swipeDirection;

  const SwipeCardModel({
    required this.profile,
    required this.compatibilityScore,
    this.distanceKm = 4.5,
    this.swipeDirection = SwipeDirection.none,
  });

  SwipeCardModel copyWith({
    UserProfile? profile,
    int? compatibilityScore,
    double? distanceKm,
    SwipeDirection? swipeDirection,
  }) {
    return SwipeCardModel(
      profile: profile ?? this.profile,
      compatibilityScore: compatibilityScore ?? this.compatibilityScore,
      distanceKm: distanceKm ?? this.distanceKm,
      swipeDirection: swipeDirection ?? this.swipeDirection,
    );
  }

  @override
  List<Object?> get props => [profile, compatibilityScore, distanceKm, swipeDirection];
}
