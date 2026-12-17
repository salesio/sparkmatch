/// Server-side payment endpoints (Cloud Functions, see functions/index.js).
///
/// Build-time configuration:
///   `--dart-define=PAYMENT_FUNCTIONS_BASE_URL=https://example.cloudfunctions.net`
///
/// When empty, the app runs payment gateways in debug-only sandbox mode and
/// FAILS CLOSED in release builds. Gateway API keys/wallet IDs must never
/// be embedded in the client — they live in Cloud Functions secrets.
class PaymentServerConfig {
  PaymentServerConfig._();

  static const String baseUrl =
      String.fromEnvironment('PAYMENT_FUNCTIONS_BASE_URL');

  static bool get isConfigured => baseUrl.trim().isNotEmpty;

  static String get _trimmed => baseUrl.trim().replaceAll(RegExp(r'/+$'), '');

  static Uri createNetshopChargeUri() =>
      Uri.parse('$_trimmed/netshopCreateCharge');
  static Uri netshopChargeStatusUri(String chargeId) =>
      Uri.parse('$_trimmed/netshopChargeStatus/$chargeId');
  static Uri createPaysuitePaymentUri() =>
      Uri.parse('$_trimmed/paysuiteCreatePayment');
  static Uri paysuitePaymentStatusUri(String paymentId) =>
      Uri.parse('$_trimmed/paysuitePaymentStatus/$paymentId');
}
