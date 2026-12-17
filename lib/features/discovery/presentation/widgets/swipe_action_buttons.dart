import 'package:flutter/material.dart';
import '../../../../core/theme/app_colors.dart';

class SwipeActionButtons extends StatelessWidget {
  final VoidCallback onUndo;
  final VoidCallback onPass;
  final VoidCallback onSuperLike;
  final VoidCallback onLike;
  final bool canUndo;

  const SwipeActionButtons({
    super.key,
    required this.onUndo,
    required this.onPass,
    required this.onSuperLike,
    required this.onLike,
    this.canUndo = true,
  });

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 16),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceEvenly,
        children: [
          // Undo Button
          _ActionButton(
            icon: Icons.replay_rounded,
            color: AppColors.undoYellow,
            size: 46,
            iconSize: 22,
            onPressed: canUndo ? onUndo : null,
          ),

          // Pass Button (Red Cross)
          _ActionButton(
            icon: Icons.close_rounded,
            color: AppColors.passRed,
            size: 62,
            iconSize: 32,
            onPressed: onPass,
          ),

          // Super Like Button (Blue Star)
          _ActionButton(
            icon: Icons.star_rounded,
            color: AppColors.superLikeBlue,
            size: 52,
            iconSize: 26,
            onPressed: onSuperLike,
          ),

          // Like Button (Green Heart)
          _ActionButton(
            icon: Icons.favorite_rounded,
            color: AppColors.primary,
            size: 62,
            iconSize: 32,
            onPressed: onLike,
          ),
        ],
      ),
    );
  }
}

class _ActionButton extends StatelessWidget {
  final IconData icon;
  final Color color;
  final double size;
  final double iconSize;
  final VoidCallback? onPressed;

  const _ActionButton({
    required this.icon,
    required this.color,
    required this.size,
    required this.iconSize,
    this.onPressed,
  });

  @override
  Widget build(BuildContext context) {
    final isEnabled = onPressed != null;
    final isDark = Theme.of(context).brightness == Brightness.dark;

    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        color: isDark ? AppColors.darkSurface : Colors.white,
        border: Border.all(
          color: isEnabled
              ? color.withValues(alpha: 0.3)
              : (isDark ? Colors.white12 : Colors.grey.shade200),
          width: 1.5,
        ),
        boxShadow: [
          BoxShadow(
            color: color.withValues(alpha: isEnabled ? 0.25 : 0.05),
            blurRadius: 18,
            spreadRadius: 1,
            offset: const Offset(0, 6),
          ),
        ],
      ),
      child: Material(
        color: Colors.transparent,
        shape: const CircleBorder(),
        clipBehavior: Clip.antiAlias,
        child: IconButton(
          padding: EdgeInsets.zero,
          onPressed: onPressed,
          icon: Icon(
            icon,
            size: iconSize,
            color: isEnabled ? color : Colors.grey.shade400,
          ),
        ),
      ),
    );
  }
}
