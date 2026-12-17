import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import '../widgets/desktop_sidebar.dart';

class ResponsiveLayout extends StatelessWidget {
  final Widget child;
  final double maxWidth;

  const ResponsiveLayout({
    super.key,
    required this.child,
    this.maxWidth = 480.0,
  });

  @override
  Widget build(BuildContext context) {
    final screenWidth = MediaQuery.of(context).size.width;
    final currentPath = GoRouterState.of(context).uri.toString();
    final isDark = Theme.of(context).brightness == Brightness.dark;

    final isAuthOrRegistrationRoute = currentPath.startsWith('/welcome') ||
        currentPath.startsWith('/auth') ||
        currentPath.startsWith('/signin') ||
        currentPath.startsWith('/signup') ||
        currentPath.startsWith('/onboarding');

    // Mobile View (< 600px)
    if (screenWidth < 600) {
      return child;
    }

    // Laptop & Desktop View (> 800px) for Registration & Auth Routes: 3-Column Centered Layout
    if (screenWidth > 800 && isAuthOrRegistrationRoute) {
      return Scaffold(
        body: Container(
          color: isDark ? const Color(0xFF0F0F1A) : const Color(0xFFF4F6F9),
          child: Row(
            children: [
              // Left Column (Flex 1 - Blank)
              const Expanded(flex: 1, child: SizedBox.expand()),

              // Middle Main Column (Flex 2 - Larger, max 640px)
              Expanded(
                flex: 2,
                child: Center(
                  child: ConstrainedBox(
                    constraints: const BoxConstraints(maxWidth: 640),
                    child: Container(
                      margin: const EdgeInsets.symmetric(vertical: 24, horizontal: 16),
                      decoration: BoxDecoration(
                        color: Theme.of(context).scaffoldBackgroundColor,
                        borderRadius: BorderRadius.circular(24),
                        boxShadow: [
                          BoxShadow(
                            color: Colors.black.withValues(alpha: 0.15),
                            blurRadius: 24,
                            offset: const Offset(0, 8),
                          ),
                        ],
                      ),
                      child: ClipRRect(
                        borderRadius: BorderRadius.circular(24),
                        child: child,
                      ),
                    ),
                  ),
                ),
              ),

              // Right Column (Flex 1 - Blank)
              const Expanded(flex: 1, child: SizedBox.expand()),
            ],
          ),
        ),
      );
    }

    // Laptop & Desktop View (> 800px) for Authenticated In-App Routes: Dual-Pane Dashboard
    if (screenWidth > 800 && !isAuthOrRegistrationRoute) {
      return Scaffold(
        body: Container(
          color: isDark ? const Color(0xFF0F0F1A) : const Color(0xFFF4F6F9),
          child: Row(
            children: [
              // Left Desktop Navigation & Conversations Sidebar (360px)
              DesktopSidebar(activePath: currentPath),

              // Main Expanded Desktop Stage
              Expanded(
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: child,
                ),
              ),
            ],
          ),
        ),
      );
    }

    // Tablet View (600px - 800px): Centered Mobile Container
    return Container(
      color: isDark ? const Color(0xFF0F0F1A) : const Color(0xFFEBF0F6),
      child: Center(
        child: Container(
          width: maxWidth,
          decoration: BoxDecoration(
            color: Theme.of(context).scaffoldBackgroundColor,
            boxShadow: [
              BoxShadow(
                color: Colors.black.withValues(alpha: 0.15),
                blurRadius: 30,
                spreadRadius: 5,
                offset: const Offset(0, 10),
              ),
            ],
          ),
          child: ClipRect(
            child: child,
          ),
        ),
      ),
    );
  }
}
