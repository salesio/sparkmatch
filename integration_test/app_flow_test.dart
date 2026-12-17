import 'dart:async';
import 'dart:io';
import 'dart:typed_data';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:sparkmatch/app.dart';
import 'package:sparkmatch/core/services/media_service.dart';
import 'package:sparkmatch/core/services/notification_service.dart';
import 'package:sparkmatch/features/premium/domain/models/premium_plan.dart';
import 'package:sparkmatch/features/premium/data/services/netshop_service.dart';
import 'package:sparkmatch/features/profile/domain/models/user_profile.dart';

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

  group('End-to-End App Flow Integration Suite', () {
    testWidgets('Full Journey: Launch -> Discovery -> Swipe -> Match -> Premium Upgrade', (WidgetTester tester) async {
      await tester.pumpWidget(const SparkMatchApp());
      await tester.pumpAndSettle();

      // 1. Verify Discovery Screen Header & Logo
      expect(find.text('SparkMatch'), findsOneWidget);

      // 2. Verify Swiping Buttons
      final likeButton = find.byIcon(Icons.favorite_rounded);
      expect(likeButton, findsWidgets);

      // 3. Perform Swipe Right Action
      await tester.tap(likeButton.first);
      await tester.pumpAndSettle();

      // 4. Test M-Pesa Payment Simulation (debug sandbox via NetShop service;
      // production activation only happens via server webhook confirmation)
      final plan = PremiumPlan.availablePlans.last;
      final netshop = NetshopService();
      final testUser = UserProfile(
        id: 'usr_integration',
        name: 'Integration Test',
        age: 26,
        country: 'Moçambique 🇲🇿',
        city: 'Maputo',
        bio: 'test',
        intention: 'Relacionamento Sério 💍',
        photoUrls: const ['https://example.com/p.jpg'],
        createdAt: DateTime.now(),
      );
      final charge = await netshop.createCharge(
        user: testUser,
        plan: plan,
        currency: CurrencyCode.mzn,
        method: 'mpesa',
        phoneNumber: '841234567',
      );
      expect(charge.isSandbox, isTrue);
      final paidStatus = await netshop.checkChargeStatus(charge.id);
      expect(paidStatus.status, equals(NetshopPaymentStatus.paid));

      // 5. Test Media Service Compression
      final mediaService = MediaService();
      final dummyImageBytes = Uint8List.fromList(List.generate(400 * 1024, (i) => i % 256));
      final compressionResult = await mediaService.compressImage(inputBytes: dummyImageBytes);
      expect(compressionResult.compressedSizeBytes, lessThanOrEqualTo(300 * 1024));

      // 6. Test Notification Trigger
      final notificationService = NotificationService();
      await notificationService.triggerNewMatchNotification(
        matchUserName: 'Kiara Santos',
        matchId: 'match_kiara',
      );
    });
  });
}
