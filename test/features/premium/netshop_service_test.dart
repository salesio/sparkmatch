import 'package:flutter_test/flutter_test.dart';
import 'package:sparkmatch/core/config/netshop_config.dart';
import 'package:sparkmatch/features/premium/data/services/netshop_service.dart';
import 'package:sparkmatch/features/profile/domain/models/user_profile.dart';
import 'package:sparkmatch/features/premium/domain/models/premium_plan.dart';

void main() {
  group('NetShop Service & Config Tests', () {
    late NetshopService netshopService;
    late UserProfile mockUser;
    late PremiumPlan mockPlan;

    setUp(() {
      netshopService = NetshopService();
      mockUser = UserProfile(
        id: 'usr_netshop_test',
        name: 'Salésio Machava',
        age: 28,
        country: 'Moçambique 🇲🇿',
        city: 'Maputo',
        bio: 'Fundador SparkMatch',
        intention: 'Relacionamento Sério 💍',
        photoUrls: const ['https://example.com/salesio.jpg'],
        createdAt: DateTime.now(),
      );
      mockPlan = PremiumPlan.availablePlans[1]; // 3 Meses 🥈
    });

    test('generateReference generates valid reference with DM prefix', () {
      final ref = netshopService.generateReference(mockUser.id);
      expect(ref.startsWith('DM_'), isTrue);
      expect(ref.length, greaterThan(6));
    });

    test('formatMozPhone correctly standardizes Mozambican numbers', () {
      expect(netshopService.formatMozPhone('841234567'), equals('+258841234567'));
      expect(netshopService.formatMozPhone('861234567'), equals('+258861234567'));
      expect(netshopService.formatMozPhone('821234567'), equals('+258821234567'));
      expect(netshopService.formatMozPhone('+258841234567'), equals('+258841234567'));
      expect(netshopService.formatMozPhone('258841234567'), equals('+258841234567'));
    });

    test('NetshopPaymentStatus parses strings correctly', () {
      expect(NetshopPaymentStatus.fromString('paid'), equals(NetshopPaymentStatus.paid));
      expect(NetshopPaymentStatus.fromString('completed'), equals(NetshopPaymentStatus.paid));
      expect(NetshopPaymentStatus.fromString('success'), equals(NetshopPaymentStatus.paid));
      expect(NetshopPaymentStatus.fromString('failed'), equals(NetshopPaymentStatus.failed));
      expect(NetshopPaymentStatus.fromString('cancelled'), equals(NetshopPaymentStatus.cancelled));
      expect(NetshopPaymentStatus.fromString('pending'), equals(NetshopPaymentStatus.pending));
      expect(NetshopPaymentStatus.fromString('unknown_value'), equals(NetshopPaymentStatus.unknown));
    });

    test('createCharge in sandbox mode returns valid response with reference', () async {
      NetshopConfig.apiKey = 'YOUR_NETSHOP_API_KEY_HERE';
      NetshopConfig.walletIdMpesa = 'YOUR_NETSHOP_WALLET_ID_HERE';
      NetshopConfig.walletIdBank = 'YOUR_NETSHOP_WALLET_ID_HERE';
      expect(NetshopConfig.isConfigured, isFalse);

      expect(NetshopConfig.getWalletId('mpesa'), equals('YOUR_NETSHOP_WALLET_ID_HERE'));
      expect(NetshopConfig.getWalletId('card'), equals('YOUR_NETSHOP_WALLET_ID_HERE'));

      final response = await netshopService.createCharge(
        user: mockUser,
        plan: mockPlan,
        currency: CurrencyCode.mzn,
        method: 'mpesa',
        phoneNumber: '841234567',
      );

      expect(response.isSandbox, isTrue);
      expect(response.status, equals(NetshopPaymentStatus.pending));
      expect(response.method, equals('mpesa'));
      expect(response.reference.startsWith('DM_'), isTrue);
    });

    test('checkChargeStatus in sandbox returns paid status with transaction ID', () async {
      final status = await netshopService.checkChargeStatus('ch_SIM_123456');
      expect(status.status, equals(NetshopPaymentStatus.paid));
      expect(status.transactionId, isNotNull);
      expect(status.transactionId!.startsWith('TX_NETSHOP_SIM_'), isTrue);
    });
  });
}
