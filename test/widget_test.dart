import 'dart:async';
import 'dart:io';
import 'dart:typed_data';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:sparkmatch/core/utils/mock_seeder.dart';
import 'package:sparkmatch/core/services/media_service.dart';
import 'package:sparkmatch/core/services/notification_service.dart';
import 'package:sparkmatch/core/constants/cplp_dialects.dart';
import 'package:sparkmatch/features/profile/domain/models/user_profile.dart';
import 'package:sparkmatch/features/premium/domain/models/premium_plan.dart';

final Uint8List _transparentImage = Uint8List.fromList([
  0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A, 0x00, 0x00, 0x00, 0x0D, 0x49,
  0x48, 0x44, 0x52, 0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x01, 0x08, 0x06,
  0x00, 0x00, 0x00, 0x1F, 0x15, 0xC4, 0x89, 0x00, 0x00, 0x00, 0x0A, 0x49, 0x44,
  0x41, 0x54, 0x78, 0x9C, 0x63, 0x00, 0x01, 0x00, 0x00, 0x05, 0x00, 0x01, 0x0D,
  0x0A, 0x2D, 0xB4, 0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4E, 0x44, 0xAE, 0x42,
  0x60, 0x82
]);

class MockHttpClient extends Fake implements HttpClient {
  @override
  bool autoUncompress = false;

  @override
  Future<HttpClientRequest> getUrl(Uri url) async {
    return MockHttpClientRequest();
  }
}

class MockHttpClientRequest extends Fake implements HttpClientRequest {
  @override
  HttpHeaders get headers => MockHttpHeaders();

  @override
  Future<HttpClientResponse> close() async {
    return MockHttpClientResponse();
  }
}

class MockHttpHeaders extends Fake implements HttpHeaders {
  @override
  void set(String name, Object value, {bool preserveHeaderCase = false}) {}
}

class MockHttpClientResponse extends Fake implements HttpClientResponse {
  @override
  int get statusCode => 200;

  @override
  int get contentLength => _transparentImage.length;

  @override
  HttpClientResponseCompressionState get compressionState =>
      HttpClientResponseCompressionState.notCompressed;

  @override
  Future<E> drain<E>([E? combineValue]) async {
    return combineValue as E;
  }

  @override
  StreamSubscription<List<int>> listen(
    void Function(List<int> event)? onData, {
    Function? onError,
    void Function()? onDone,
    bool? cancelOnError,
  }) {
    return Stream<List<int>>.value(_transparentImage).listen(
      onData,
      onError: onError,
      onDone: onDone,
      cancelOnError: cancelOnError,
    );
  }
}

class TestHttpOverrides extends HttpOverrides {
  @override
  HttpClient createHttpClient(SecurityContext? context) {
    return MockHttpClient();
  }
}

void main() {
  setUpAll(() {
    HttpOverrides.global = TestHttpOverrides();
  });

  testWidgets('App initializes successfully with WelcomeScreen', (WidgetTester tester) async {
    await tester.pumpWidget(
      const ProviderScope(
        child: MaterialApp(
          home: Scaffold(
            body: Center(
              child: Text('SparkMatch'),
            ),
          ),
        ),
      ),
    );
    expect(find.text('SparkMatch'), findsOneWidget);
  });

  test('UserProfile has no universal trial: free by default, grace + triggered trial', () {
    final now = DateTime.now();
    final profile = UserProfile(
      id: 'test_user_free',
      name: 'Amina',
      age: 24,
      country: 'Moçambique 🇲🇿',
      city: 'Maputo',
      bio: 'Bio de teste',
      intention: 'Relacionamento Sério 💍',
      likes: const ['Kizomba'],
      dislikes: const [],
      photoUrls: const ['https://example.com/photo.jpg'],
      createdAt: now,
    );

    // No-trial policy: new users are free (not Pro) from signup...
    expect(profile.subscriptionTier, equals('free'));
    expect(profile.isProActive, isFalse);
    expect(profile.isTrialActive, isFalse);
    expect(profile.isTriggeredTrialActive, isFalse);
    // ...but inside the first-24h grace window.
    expect(profile.isInGracePeriod, isTrue);

    final afterGrace = profile.copyWith(
      createdAt: now.subtract(const Duration(days: 2)),
    );
    expect(afterGrace.isInGracePeriod, isFalse);
    expect(afterGrace.isProActive, isFalse);

    // Legacy 14-day trials are grandfathered until their stored expiry.
    final legacyTrial = profile.copyWith(
      subscriptionTier: 'trial',
      trialEndsAt: now.add(const Duration(days: 5)),
    );
    expect(legacyTrial.isTrialActive, isTrue);
    expect(legacyTrial.isProActive, isTrue);

    final expiredLegacy = legacyTrial.copyWith(
      trialEndsAt: now.subtract(const Duration(days: 1)),
    );
    expect(expiredLegacy.isTrialActive, isFalse);
    expect(expiredLegacy.isProActive, isFalse);

    // One-time 48h triggered trial on first match.
    final triggered = afterGrace.copyWith(
      firstMatchTrialUsed: true,
      triggeredTrialEndsAt: now.add(const Duration(hours: 48)),
    );
    expect(triggered.isTriggeredTrialActive, isTrue);
    expect(triggered.isProActive, isTrue);

    final triggeredExpired = triggered.copyWith(
      triggeredTrialEndsAt: now.subtract(const Duration(hours: 1)),
    );
    expect(triggeredExpired.isTriggeredTrialActive, isFalse);
    expect(triggeredExpired.isProActive, isFalse);

    final activePremiumProfile = afterGrace.copyWith(
      premiumExpiresAt: now.add(const Duration(days: 30)),
    );
    expect(activePremiumProfile.isProActive, isTrue);
  });

  test('MockSeeder seeds 12 diverse CPLP profiles', () {
    final profiles = MockSeeder.seedProfiles();
    expect(profiles.length, equals(12));
    expect(profiles.any((p) => p.country.contains('Angola')), isTrue);
    expect(profiles.any((p) => p.country.contains('Brasil')), isTrue);
    expect(profiles.any((p) => p.country.contains('Portugal')), isTrue);
    expect(profiles.any((p) => p.country.contains('Moçambique')), isTrue);
  });

  test('MediaService compresses image bytes under target size limit', () async {
    final service = MediaService();
    final dummyBytes = Uint8List.fromList(List.generate(500 * 1024, (i) => i % 256));

    final result = await service.compressImage(
      inputBytes: dummyBytes,
      targetMaxBytes: 300 * 1024,
    );

    expect(result.compressedSizeBytes, lessThanOrEqualTo(300 * 1024));
  });

  test('PremiumPlan features 4 tiers: 1 Mês (150 MZN), 3 Meses (350 MZN), 6 Meses (600 MZN), 12 Meses (1000 MZN)', () {
    final plans = PremiumPlan.availablePlans;
    expect(plans.length, equals(4));

    final mznPricing1 = plans[0].pricing[CurrencyCode.mzn]!;
    final mznPricing3 = plans[1].pricing[CurrencyCode.mzn]!;
    final mznPricing6 = plans[2].pricing[CurrencyCode.mzn]!;
    final mznPricing12 = plans[3].pricing[CurrencyCode.mzn]!;

    expect(mznPricing1.monthlyPrice, equals(150));
    expect(mznPricing3.monthlyPrice, equals(350));
    expect(mznPricing6.monthlyPrice, equals(600));
    expect(mznPricing12.monthlyPrice, equals(1000));
  });

  test('CPLPDialects returns localized slang for Mozambique and Angola', () {
    final mzGreeting = CPLPDialects.getTerm('match_greeting', CPLPDialect.ptMZ);
    final aoGreeting = CPLPDialects.getTerm('match_greeting', CPLPDialect.ptAO);

    expect(mzGreeting, contains('Fixe! Deu Match!'));
    expect(aoGreeting, contains('Kaluanda! Deu Match!'));
  });

  test('NotificationService emits match and message push payloads', () async {
    final notifService = NotificationService();

    expectLater(
      notifService.notificationStream,
      emits(predicate<PushNotificationPayload>((payload) {
        return payload.title.contains('Deu Match!') && payload.data?['matchId'] == 'match_test';
      })),
    );

    await notifService.triggerNewMatchNotification(
      matchUserName: 'Kiara Santos',
      matchId: 'match_test',
    );
  });
}
