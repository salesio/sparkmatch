import 'dart:async';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import '../localization/app_language_provider.dart';
import '../providers/notification_provider.dart';
import '../services/notification_service.dart';
import '../theme/app_colors.dart';
import '../router/app_router.dart';

class InAppNotificationBanner extends ConsumerStatefulWidget {
  final Widget child;

  const InAppNotificationBanner({super.key, required this.child});

  @override
  ConsumerState<InAppNotificationBanner> createState() => _InAppNotificationBannerState();
}

class _InAppNotificationBannerState extends ConsumerState<InAppNotificationBanner>
    with SingleTickerProviderStateMixin {
  StreamSubscription<PushNotificationPayload>? _subscription;
  PushNotificationPayload? _currentPayload;
  late AnimationController _animController;
  late Animation<Offset> _offsetAnimation;
  Timer? _dismissTimer;

  @override
  void initState() {
    super.initState();
    _animController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 400),
    );

    _offsetAnimation = Tween<Offset>(
      begin: const Offset(0, -1.5),
      end: Offset.zero,
    ).animate(CurvedAnimation(
      parent: _animController,
      curve: Curves.easeOutBack,
    ));

    WidgetsBinding.instance.addPostFrameCallback((_) {
      _listenToNotifications();
    });
  }

  void _listenToNotifications() {
    final notificationService = ref.read(notificationServiceProvider);
    _subscription = notificationService.notificationStream.listen((payload) {
      _showNotification(payload);
    });
  }

  void _showNotification(PushNotificationPayload payload) {
    _dismissTimer?.cancel();
    setState(() {
      _currentPayload = payload;
    });

    _animController.forward(from: 0.0);

    _dismissTimer = Timer(const Duration(seconds: 4), () {
      _dismissNotification();
    });
  }

  void _dismissNotification() {
    _animController.reverse().then((_) {
      if (mounted) {
        setState(() {
          _currentPayload = null;
        });
      }
    });
  }

  @override
  void dispose() {
    _subscription?.cancel();
    _dismissTimer?.cancel();
    _animController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final tr = ref.watch(appTranslationsProvider);

    return Stack(
      children: [
        widget.child,
        if (_currentPayload != null)
          Positioned(
            top: 0,
            left: 0,
            right: 0,
            child: SlideTransition(
              position: _offsetAnimation,
              child: SafeArea(
                child: Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 16.0, vertical: 8.0),
                  child: Material(
                    elevation: 10,
                    borderRadius: BorderRadius.circular(16),
                    shadowColor: AppColors.primary.withValues(alpha: 0.3),
                    color: Colors.grey.shade900,
                    child: InkWell(
                      onTap: () {
                        final payload = _currentPayload;
                        _dismissNotification();
                        if (payload != null) {
                          final data = payload.data;
                          final matchId = data?['matchId'];
                          if (matchId != null && matchId.isNotEmpty) {
                            appRouter.push('/chat/$matchId');
                          } else {
                            appRouter.push('/notifications');
                          }
                        }
                      },
                      borderRadius: BorderRadius.circular(16),
                      child: Container(
                        padding: const EdgeInsets.all(14),
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(16),
                          border: Border.all(
                            color: AppColors.primary.withValues(alpha: 0.5),
                            width: 1.5,
                          ),
                          gradient: const LinearGradient(
                            colors: [
                              Color(0xFF1F1F1F),
                              Color(0xFF2A2A2A),
                            ],
                          ),
                        ),
                        child: Row(
                          children: [
                            Container(
                              padding: const EdgeInsets.all(10),
                              decoration: BoxDecoration(
                                shape: BoxShape.circle,
                                gradient: AppColors.primaryGradient,
                              ),
                              child: const Icon(
                                Icons.notifications_active_rounded,
                                color: Colors.white,
                                size: 22,
                              ),
                            ),
                            const Gap(12),
                            Expanded(
                              child: Column(
                                mainAxisSize: MainAxisSize.min,
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Text(
                                    tr.localizeNotificationTitle(
                                      _currentPayload!.title,
                                      type: _currentPayload!.data?['type'],
                                      userName: _currentPayload!.data?['userName'],
                                    ),
                                    style: const TextStyle(
                                      color: Colors.white,
                                      fontWeight: FontWeight.bold,
                                      fontSize: 14,
                                    ),
                                  ),
                                  const Gap(2),
                                  Text(
                                    tr.localizeNotificationBody(
                                      _currentPayload!.body,
                                      data: _currentPayload!.data,
                                    ),
                                    style: TextStyle(
                                      color: Colors.grey.shade300,
                                      fontSize: 13,
                                      height: 1.2,
                                    ),
                                    maxLines: 2,
                                    overflow: TextOverflow.ellipsis,
                                  ),
                                ],
                              ),
                            ),
                            IconButton(
                              icon: const Icon(Icons.close_rounded, color: Colors.white70, size: 20),
                              onPressed: _dismissNotification,
                            ),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),
              ),
            ),
          ),
      ],
    );
  }
}
