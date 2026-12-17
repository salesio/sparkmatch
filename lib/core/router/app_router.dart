import 'package:firebase_analytics/firebase_analytics.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:go_router/go_router.dart';
import '../../features/auth/presentation/screens/splash_screen.dart';
import '../../features/auth/presentation/screens/welcome_screen.dart';
import '../../features/auth/presentation/screens/signin_screen.dart';
import '../../features/profile/presentation/screens/profile_stepper_screen.dart';
import '../../features/profile/presentation/screens/profile_screen.dart';
import '../../features/discovery/presentation/screens/discovery_screen.dart';
import '../../features/chat/presentation/screens/matches_list_screen.dart';
import '../../features/chat/presentation/screens/chat_detail_screen.dart';
import '../../features/premium/presentation/screens/premium_plans_screen.dart';
import '../../features/settings/presentation/screens/settings_screen.dart';
import '../../features/admin/presentation/screens/admin_dashboard_screen.dart';
import '../../features/notifications/presentation/screens/notifications_screen.dart';

FirebaseAnalyticsObserver? _tryAnalyticsObserver() {
  try {
    if (Firebase.apps.isEmpty) return null;
    return FirebaseAnalyticsObserver(analytics: FirebaseAnalytics.instance);
  } catch (_) {
    return null;
  }
}

final appRouter = GoRouter(
  observers: [if (_tryAnalyticsObserver() != null) _tryAnalyticsObserver()!],
  initialLocation: '/splash',
  errorBuilder: (context, state) => const DiscoveryScreen(),
  routes: [
    GoRoute(
      path: '/',
      builder: (context, state) => const SplashScreen(),
    ),
    GoRoute(
      path: '/splash',
      builder: (context, state) => const SplashScreen(),
    ),
    GoRoute(
      path: '/welcome',
      builder: (context, state) => const WelcomeScreen(),
    ),
    GoRoute(
      path: '/signin',
      builder: (context, state) => const SignInScreen(),
    ),
    GoRoute(
      path: '/signup',
      builder: (context, state) => const ProfileStepperScreen(),
    ),
    GoRoute(
      path: '/auth',
      builder: (context, state) => const WelcomeScreen(),
    ),
    GoRoute(
      path: '/onboarding',
      builder: (context, state) => const ProfileStepperScreen(),
    ),
    GoRoute(
      path: '/discovery',
      builder: (context, state) => const DiscoveryScreen(),
    ),
    GoRoute(
      path: '/matches',
      builder: (context, state) => const MatchesListScreen(),
    ),
    GoRoute(
      path: '/chat/:matchId',
      builder: (context, state) {
        final matchId = state.pathParameters['matchId'] ?? '';
        return ChatDetailScreen(matchId: matchId);
      },
    ),
    GoRoute(
      path: '/profile',
      builder: (context, state) => const ProfileScreen(),
    ),
    GoRoute(
      path: '/premium',
      builder: (context, state) => const PremiumPlansScreen(),
    ),
    GoRoute(
      path: '/subscription',
      builder: (context, state) => const PremiumPlansScreen(),
    ),
    GoRoute(
      path: '/settings',
      builder: (context, state) => const SettingsScreen(),
    ),
    GoRoute(
      path: '/admin',
      builder: (context, state) => const AdminDashboardScreen(),
    ),
    GoRoute(
      path: '/notifications',
      builder: (context, state) => const NotificationsScreen(),
    ),
  ],
);
