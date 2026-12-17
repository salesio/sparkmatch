class PaySuiteConfig {
  PaySuiteConfig._();

  /// PaySuite Production REST API Base URL
  static const String baseUrl = 'https://paysuite.tech/api/v1';

  /// PaySuite API Bearer Token.
  /// 
  /// Insira aqui o Token de API obtido no painel PaySuite (Settings > API Access / Tokens).
  /// Enquanto não inserir uma chave real, o app funcionará no modo Sandbox/Simulação Seguro.
  // SECURITY: keep real tokens server-side (Cloud Functions secrets).
  static String apiKey = 'YOUR_PAYSUITE_API_TOKEN_HERE';

  /// PaySuite Webhook Secret (opcional, para validação de assinatura HMAC no backend)
  static String webhookSecret = '';

  /// Retorna `true` se uma chave de API válida estiver configurada
  static bool get isConfigured {
    return apiKey.isNotEmpty &&
        apiKey != 'YOUR_PAYSUITE_API_TOKEN_HERE' &&
        !apiKey.startsWith('YOUR_');
  }

  /// URL de retorno padrão para o checkout
  static const String defaultReturnUrl = 'https://sparkmatch.app/payment/success';

  /// URL de Webhook opcional
  static const String defaultWebhookUrl = 'https://sparkmatch.app/api/webhooks/paysuite';
}
