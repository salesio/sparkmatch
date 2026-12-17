import 'package:flutter/material.dart';
import 'app_colors.dart';

class AppTheme {
  AppTheme._();

  static const String fontName = 'Helvetica';
  static const List<String> fontFallbacks = ['Helvetica Neue', 'Arial', 'sans-serif'];

  static TextTheme _buildTextTheme(TextTheme base, Color primaryColor, Color secondaryColor) {
    return base.apply(
      fontFamily: fontName,
      fontFamilyFallback: fontFallbacks,
    ).copyWith(
      displayLarge: base.displayLarge?.copyWith(
        fontFamily: fontName,
        fontFamilyFallback: fontFallbacks,
        fontWeight: FontWeight.bold,
        color: primaryColor,
      ),
      titleLarge: base.titleLarge?.copyWith(
        fontFamily: fontName,
        fontFamilyFallback: fontFallbacks,
        fontWeight: FontWeight.w700,
        color: primaryColor,
      ),
      bodyLarge: base.bodyLarge?.copyWith(
        fontFamily: fontName,
        fontFamilyFallback: fontFallbacks,
        color: primaryColor,
      ),
      bodyMedium: base.bodyMedium?.copyWith(
        fontFamily: fontName,
        fontFamilyFallback: fontFallbacks,
        color: secondaryColor,
      ),
    );
  }

  static ThemeData get lightTheme {
    final baseTextTheme = _buildTextTheme(
      ThemeData.light().textTheme,
      AppColors.textPrimary,
      AppColors.textSecondary,
    );

    return ThemeData(
      useMaterial3: true,
      fontFamily: fontName,
      fontFamilyFallback: fontFallbacks,
      brightness: Brightness.light,
      primaryColor: AppColors.primary,
      scaffoldBackgroundColor: AppColors.lightBackground,
      colorScheme: ColorScheme.light(
        primary: AppColors.primary,
        secondary: AppColors.secondary,
        tertiary: AppColors.accent,
        surface: AppColors.lightSurface,
        onPrimary: Colors.white,
        onSecondary: Colors.white,
        onSurface: AppColors.textPrimary,
      ),
      textTheme: baseTextTheme,
      appBarTheme: AppBarTheme(
        backgroundColor: AppColors.lightSurface,
        elevation: 0,
        centerTitle: true,
        iconTheme: const IconThemeData(color: AppColors.textPrimary),
        titleTextStyle: const TextStyle(
          fontFamily: fontName,
          fontFamilyFallback: fontFallbacks,
          fontSize: 20,
          fontWeight: FontWeight.w800,
          color: AppColors.textPrimary,
        ),
      ),
      cardTheme: CardThemeData(
        color: AppColors.lightSurface,
        elevation: 6,
        shadowColor: AppColors.primary.withValues(alpha: 0.12),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
      ),
      elevatedButtonTheme: ElevatedButtonThemeData(
        style: ElevatedButton.styleFrom(
          backgroundColor: AppColors.primary,
          foregroundColor: Colors.white,
          elevation: 4,
          padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 16),
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
          textStyle: const TextStyle(
            fontFamily: fontName,
            fontFamilyFallback: fontFallbacks,
            fontSize: 16,
            fontWeight: FontWeight.bold,
          ),
        ),
      ),
      chipTheme: ChipThemeData(
        backgroundColor: AppColors.lightSurface,
        selectedColor: AppColors.primary.withValues(alpha: 0.25),
        secondarySelectedColor: AppColors.secondary.withValues(alpha: 0.25),
        labelStyle: const TextStyle(
          fontFamily: fontName,
          fontFamilyFallback: fontFallbacks,
          fontSize: 13,
          fontWeight: FontWeight.w600,
          color: AppColors.textPrimary,
        ),
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        side: BorderSide(color: Colors.grey.shade300, width: 1),
      ),
    );
  }

  static ThemeData get darkTheme {
    final baseTextTheme = _buildTextTheme(
      ThemeData.dark().textTheme,
      AppColors.textDarkPrimary,
      AppColors.textDarkSecondary,
    );

    return ThemeData(
      useMaterial3: true,
      fontFamily: fontName,
      fontFamilyFallback: fontFallbacks,
      brightness: Brightness.dark,
      primaryColor: AppColors.primary,
      scaffoldBackgroundColor: AppColors.darkBackground,
      colorScheme: ColorScheme.dark(
        primary: AppColors.primary,
        secondary: AppColors.secondary,
        tertiary: AppColors.accent,
        surface: AppColors.darkSurface,
        onPrimary: Colors.white,
        onSecondary: Colors.white,
        onSurface: AppColors.textDarkPrimary,
      ),
      textTheme: baseTextTheme,
      appBarTheme: AppBarTheme(
        backgroundColor: AppColors.darkSurface,
        elevation: 0,
        centerTitle: true,
        iconTheme: const IconThemeData(color: AppColors.textDarkPrimary),
        titleTextStyle: const TextStyle(
          fontFamily: fontName,
          fontFamilyFallback: fontFallbacks,
          fontSize: 20,
          fontWeight: FontWeight.w800,
          color: AppColors.textDarkPrimary,
        ),
      ),
      cardTheme: CardThemeData(
        color: AppColors.darkSurface,
        elevation: 8,
        shadowColor: Colors.black.withValues(alpha: 0.4),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
      ),
      elevatedButtonTheme: ElevatedButtonThemeData(
        style: ElevatedButton.styleFrom(
          backgroundColor: AppColors.primary,
          foregroundColor: Colors.white,
          elevation: 4,
          padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 16),
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
          textStyle: const TextStyle(
            fontFamily: fontName,
            fontFamilyFallback: fontFallbacks,
            fontSize: 16,
            fontWeight: FontWeight.bold,
          ),
        ),
      ),
      chipTheme: ChipThemeData(
        backgroundColor: AppColors.darkSurfaceVariant,
        selectedColor: AppColors.primary.withValues(alpha: 0.3),
        secondarySelectedColor: AppColors.secondary.withValues(alpha: 0.3),
        labelStyle: const TextStyle(
          fontFamily: fontName,
          fontFamilyFallback: fontFallbacks,
          fontSize: 13,
          fontWeight: FontWeight.w600,
          color: AppColors.textDarkPrimary,
        ),
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        side: BorderSide.none,
      ),
    );
  }
}
