import 'package:flutter_test/flutter_test.dart';
import 'package:sparkmatch/core/config/paysuite_config.dart';
import 'package:sparkmatch/features/premium/data/services/paysuite_service.dart';
import 'package:sparkmatch/features/profile/domain/models/user_profile.dart';
import 'package:sparkmatch/features/premium/domain/models/premium_plan.dart';

void main() {
  group('PaySuite Service & Config Tests', () {
    late PaySuiteService paySuiteService;
    late UserProfile mockUser;
    late PremiumPlan mockPlan;

    setUp(() {
      paySuiteService = PaySuiteService();
      mockUser = UserProfile(
        id: 'usr_test_123',
        name: 'Carlos Alberto',
        age: 27,
        country: 'Moçambique 🇲🇿',
        city: 'Maputo',
        bio: 'Test bio',
        intention: 'Relacionamento Sério 💍',
        photoUrls: const ['https://example.com/photo.jpg'],
        createdAt: DateTime.now(),
      );
      mockPlan = PremiumPlan.availablePlans[0]; // 1 Mês (tier_monthly)
    });

    test('generateReference generates valid reference with prefix and timestamp', () {
      final ref = paySuiteService.generateReference(mockUser.id);
      expect(ref.startsWith('DM_'), isTrue);
      expect(ref.length, greaterThan(6));
    });

    test('PaySuitePaymentStatus parses strings correctly', () {
      expect(PaySuitePaymentStatus.fromString('paid'), equals(PaySuitePaymentStatus.paid));
      expect(PaySuitePaymentStatus.fromString('completed'), equals(PaySuitePaymentStatus.paid));
      expect(PaySuitePaymentStatus.fromString('success'), equals(PaySuitePaymentStatus.paid));
      expect(PaySuitePaymentStatus.fromString('failed'), equals(PaySuitePaymentStatus.failed));
      expect(PaySuitePaymentStatus.fromString('cancelled'), equals(PaySuitePaymentStatus.cancelled));
      expect(PaySuitePaymentStatus.fromString('pending'), equals(PaySuitePaymentStatus.pending));
      expect(PaySuitePaymentStatus.fromString('unknown_value'), equals(PaySuitePaymentStatus.unknown));
    });

    test('createPayment in sandbox mode returns valid response with checkoutUrl', () async {
      PaySuiteConfig.apiKey = 'YOUR_PAYSUITE_API_TOKEN_HERE';
      expect(PaySuiteConfig.isConfigured, isFalse);

      final response = await paySuiteService.createPayment(
        user: mockUser,
        plan: mockPlan,
        currency: CurrencyCode.mzn,
        paymentMethod: 'mpesa',
      );

      expect(response.isSandbox, isTrue);
      expect(response.status, equals(PaySuitePaymentStatus.pending));
      expect(response.checkoutUrl, isNotNull);
      expect(response.reference.startsWith('DM_'), isTrue);
    });

    test('checkPaymentStatus in sandbox returns paid status with transaction ID', () async {
      final status = await paySuiteService.checkPaymentStatus('SIM_123456');
      expect(status.status, equals(PaySuitePaymentStatus.paid));
      expect(status.transactionId, isNotNull);
      expect(status.transactionId!.startsWith('TX_SIM_'), isTrue);
    });
  });
}
