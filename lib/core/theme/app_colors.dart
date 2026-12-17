import 'package:flutter/material.dart';

class AppColors {
  AppColors._();

  // Primary Branding Colors
  static const Color primary = Color(0xFFFF4B6E);      // Coral Pink
  static const Color secondary = Color(0xFF6C5CE7);    // Electric Purple
  static const Color accent = Color(0xFF00B894);       // Mint Green

  // Gradients
  static const LinearGradient primaryGradient = LinearGradient(
    colors: [Color(0xFFFF4B6E), Color(0xFF6C5CE7)],
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
  );

  static const LinearGradient cardGradient = LinearGradient(
    colors: [Colors.transparent, Color(0xAA0D0D18), Color(0xF20D0D18)],
    begin: Alignment.topCenter,
    end: Alignment.bottomCenter,
    stops: [0.55, 0.82, 1.0],
  );

  // Background & Surface
  static const Color lightBackground = Color(0xFFF8F9FA);
  static const Color lightSurface = Color(0xFFFFFFFF);
  
  static const Color darkBackground = Color(0xFF161622);
  static const Color darkSurface = Color(0xFF1E1E2D);
  static const Color darkSurfaceVariant = Color(0xFF2B2B3D);

  // Neutral Shades
  static const Color textPrimary = Color(0xFF1A1A24);
  static const Color textSecondary = Color(0xFF718096);
  static const Color textDarkPrimary = Color(0xFFF7FAFC);
  static const Color textDarkSecondary = Color(0xFFA0AEC0);

  // Action Colors
  static const Color passRed = Color(0xFFFF5252);
  static const Color likeGreen = Color(0xFF00E676);
  static const Color superLikeBlue = Color(0xFF29B6F6);
  static const Color undoYellow = Color(0xFFFFB300);
}
