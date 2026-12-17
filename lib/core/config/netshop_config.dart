// ============================================================================
// 💳 NETSHOP MOÇAMBIQUE — CONFIGURAÇÃO DA GATEWAY DE PAGAMENTOS
// ============================================================================
// Documentação Oficial: https://www.netshop.co.mz/docs
// Painel do Comerciante: https://www.netshop.co.mz/app/definicoes
// ============================================================================

class NetshopConfig {
  NetshopConfig._();

  // ==========================================================================
  // 👇 INSIRA AS SUAS CREDENCIAIS NETSHOP ABAIXO:
  // ==========================================================================

  /// 🔑 1. API KEY DA NETSHOP
  /// Copie a sua chave que começa com "ns_live_" (produção) ou "ns_test_" (teste)
  /// e cole entre as aspas abaixo:
  // SECURITY: gateway secrets live ONLY in Cloud Functions secrets.
  // The previously committed live key must be ROTATED in the NetShop
  // dashboard (it shipped in the client). See DEPLOYMENT.md.
  static String apiKey = 'YOUR_NETSHOP_API_KEY_SERVER_SIDE_ONLY';

  /// 📱 2. WALLET ID PARA M-PESA / MOBILE MONEY (6 dígitos)
  /// Digite aqui o Wallet ID associado à sua conta M-Pesa / Carteira Móvel:
  static String walletIdMpesa = 'YOUR_NETSHOP_WALLET_ID_HERE';

  /// 🏦 3. WALLET ID PARA STANDARD BANK / CARTÃO (6 dígitos)
  /// Digite aqui o Wallet ID associado ao Standard Bank / Cartões Visa/Mastercard:
  static String walletIdBank = 'YOUR_NETSHOP_WALLET_ID_HERE';

  /// 🛡️ 4. WEBHOOK SECRET (Opcional)
  /// Segredo para validação de segurança HMAC nos Webhooks (se ativado no painel):
  static String webhookSecret = '';

  // ==========================================================================
  // ⚙️ SELETOR AUTOMÁTICO DE WALLET ID & CONFIGURAÇÕES DA API
  // ==========================================================================

  /// Retorna o Wallet ID correto dependendo do método de pagamento
  static String getWalletId(String method) {
    final cleanMpesa = walletIdMpesa.trim();
    final cleanBank = walletIdBank.trim();

    final isMpesaValid = cleanMpesa.isNotEmpty && !cleanMpesa.startsWith('COLE_') && !cleanMpesa.startsWith('YOUR_');
    final isBankValid = cleanBank.isNotEmpty && !cleanBank.startsWith('COLE_') && !cleanBank.startsWith('YOUR_');

    if (method.toLowerCase() == 'card') {
      if (isBankValid) return cleanBank;
      if (isMpesaValid) return cleanMpesa;
    } else {
      if (isMpesaValid) return cleanMpesa;
      if (isBankValid) return cleanBank;
    }

    return cleanMpesa.isNotEmpty ? cleanMpesa : cleanBank;
  }

  /// Base URL oficial da NetShop Moçambique
  static const String baseUrl = 'https://www.netshop.co.mz/api/v1';

  /// URL de retorno padrão após checkout
  static const String defaultReturnUrl = 'https://sparkmatch.app/payment/return';

  /// Verifica se a API Key e pelo menos um Wallet ID foram preenchidos
  static bool get isConfigured {
    final cleanKey = apiKey.trim();
    final isKeyValid = cleanKey.isNotEmpty && !cleanKey.startsWith('COLE_') && !cleanKey.startsWith('YOUR_');
    final isAnyWalletValid = getWalletId('mpesa').isNotEmpty && !getWalletId('mpesa').startsWith('COLE_') && !getWalletId('mpesa').startsWith('YOUR_');

    return isKeyValid && isAnyWalletValid;
  }
}
