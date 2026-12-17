import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'core/services/attribution_service.dart';
import 'core/services/presence_service.dart';
import 'core/services/remote_config_service.dart';
import 'core/services/subscription_service.dart';
import 'core/theme/app_theme.dart';
import 'core/router/app_router.dart';
import 'core/widgets/in_app_notification_banner.dart';

class SparkMatchApp extends ConsumerStatefulWidget {
  const SparkMatchApp({super.key});

  @override
  ConsumerState<SparkMatchApp> createState() => _SparkMatchAppState();
}

class _SparkMatchAppState extends ConsumerState<SparkMatchApp> {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      // Fire-and-forget service bring-up; all are internally guarded.
      ref.read(remoteConfigServiceProvider).init();
      ref.read(attributionServiceProvider).init();
      ref.read(subscriptionServiceProvider).init();
      ref.read(presenceServiceProvider); // instantiates heartbeat listener
    });
  }

  @override
  Widget build(BuildContext context) {
    return ProviderScope(
      child: MaterialApp.router(
        title: 'SparkMatch',
        debugShowCheckedModeBanner: false,
        theme: AppTheme.lightTheme,
        darkTheme: AppTheme.darkTheme,
        themeMode: ThemeMode.system,
        routerConfig: appRouter,
        builder: (context, child) {
          return InAppNotificationBanner(
            child: child ?? const SizedBox.shrink(),
          );
        },
      ),
    );
  }
}
