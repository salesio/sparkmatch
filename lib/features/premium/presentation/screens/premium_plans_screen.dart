import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import 'package:intl/intl.dart';

import '../../../../core/config/netshop_config.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';
import '../../../../core/services/analytics_service.dart';
import '../../../../core/services/url_launcher_helper.dart';
import '../../domain/models/premium_plan.dart';
import '../../data/services/subscription_welcome_service.dart';
import '../../data/repositories/payment_repository.dart';
import '../../../profile/data/repositories/profile_repository.dart';
import '../../../discovery/presentation/controllers/discovery_controller.dart';

final selectedCurrencyProvider = StateProvider<CurrencyCode>((ref) {
  final user = ref.watch(currentUserNotifierProvider);
  return PremiumPlan.getCurrencyForCountry(user.country);
});

class PremiumPlansScreen extends ConsumerStatefulWidget {
  const PremiumPlansScreen({super.key});

  @override
  ConsumerState<PremiumPlansScreen> createState() => _PremiumPlansScreenState();
}

class _PremiumPlansScreenState extends ConsumerState<PremiumPlansScreen> {
  late PremiumPlan _selectedPlan;
  String _selectedProviderKey = 'mpesa';
  bool _isProcessing = false;
  final TextEditingController _phoneController = TextEditingController();

  final Map<String, Map<String, dynamic>> _paymentMethods = const {
    'mpesa': {
      'name': 'M-Pesa 🇲🇿',
      'provider': 'Vodacom M-Pesa',
      'logo': 'assets/images/mpesa_logo.png',
      'icon': Icons.phone_android_rounded,
      'description': 'Receba o pedido no telemóvel e confirme com o seu PIN M-Pesa.',
      'methodApi': 'mpesa',
      'phonePrefix': '84 / 85',
      'defaultPhone': '841234567',
    },
    'emola': {
      'name': 'e-Mola 🇲🇿',
      'provider': 'Movitel e-Mola',
      'logo': 'assets/images/emola_logo.png',
      'icon': Icons.account_balance_wallet_rounded,
      'description': 'Receba a notificação no telemóvel e confirme com o seu PIN e-Mola.',
      'methodApi': 'emola',
      'phonePrefix': '86 / 87',
      'defaultPhone': '861234567',
    },
    'mkesh': {
      'name': 'mKesh 🇲🇿',
      'provider': 'Tmcel mKesh',
      'logo': 'assets/images/mkesh_logo.png',
      'icon': Icons.phonelink_ring_rounded,
      'description': 'Confirmação instantânea por USSD / Push na carteira mKesh.',
      'methodApi': 'mkesh',
      'phonePrefix': '82 / 83',
      'defaultPhone': '821234567',
    },
    'card': {
      'name': 'Visa / Card 💳',
      'provider': 'Cartão Débito / Crédito',
      'logo': 'assets/images/paypal_logo.png',
      'icon': Icons.credit_card_rounded,
      'description': 'Checkout seguro hospedado NetShop para cartões Visa e Mastercard.',
      'methodApi': 'card',
      'phonePrefix': null,
      'defaultPhone': null,
    },
  };

  @override
  void initState() {
    super.initState();
    _selectedPlan = PremiumPlan.availablePlans[1]; // Default 3 Meses (Trimestral)
    WidgetsBinding.instance.addPostFrameCallback((_) {
      ref.read(analyticsServiceProvider).logPaywallView('premium_plans');
    });
  }

  @override
  void dispose() {
    _phoneController.dispose();
    super.dispose();
  }

  void _startNetshopCheckout() async {
    if (_isProcessing) return;

    final currentUser = ref.read(currentUserNotifierProvider);
    final currency = ref.read(selectedCurrencyProvider);
    final paymentRepo = ref.read(paymentRepositoryProvider);
    final methodInfo = _paymentMethods[_selectedProviderKey]!;
    final methodApi = methodInfo['methodApi']! as String;
    final isMobileMoney = methodApi != 'card';

    // Validação de número de telefone para M-Pesa, e-Mola e mKesh
    String? phoneToSend;
    if (isMobileMoney) {
      final inputPhone = _phoneController.text.trim();
      if (inputPhone.isNotEmpty) {
        phoneToSend = inputPhone;
      } else {
        // Fallback rápido ou aviso
        phoneToSend = methodInfo['defaultPhone'] as String?;
      }
    }

    setState(() => _isProcessing = true);

    try {
      // 1. Criar cobrança na NetShop
      final chargeResponse = await paymentRepo.initiateNetshopPayment(
        user: currentUser,
        plan: _selectedPlan,
        currency: currency,
        method: methodApi,
        phoneNumber: phoneToSend,
      );

      if (!mounted) return;

      // 2. Se houver hostedUrl (Cartão de Crédito), abrir no navegador
      if (chargeResponse.hostedUrl != null && chargeResponse.hostedUrl!.isNotEmpty) {
        await openExternalUrl(chargeResponse.hostedUrl!);
      }

      // 3. Exibir Modal de Verificação em Tempo Real
      _showPaymentStatusModal(chargeResponse.id);
    } catch (e) {
      if (mounted) {
        String msg = e.toString().replaceAll('Exception: ', '');
        if (msg.contains('method_disabled')) {
          msg = 'O método selecionado está desativado na carteira NetShop. Ative o canal no painel netshop.co.mz ou use a assistência via WhatsApp.';
        }
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('Aviso NetShop: $msg'),
            backgroundColor: Colors.redAccent,
            duration: const Duration(seconds: 6),
            action: SnackBarAction(
              label: 'WhatsApp',
              textColor: Colors.white,
              onPressed: _openWhatsAppSupport,
            ),
          ),
        );
      }
    } finally {
      if (mounted) {
        setState(() => _isProcessing = false);
      }
    }
  }

  void _showPaymentStatusModal(String chargeId) {
    final paymentRepo = ref.read(paymentRepositoryProvider);
    final currentUser = ref.read(currentUserNotifierProvider);
    final currency = ref.read(selectedCurrencyProvider);
    final methodInfo = _paymentMethods[_selectedProviderKey]!;

    showModalBottomSheet(
      context: context,
      isDismissible: false,
      enableDrag: false,
      shape: const RoundedRectangleBorder(
        borderRadius: BorderRadius.vertical(top: Radius.circular(28)),
      ),
      builder: (modalCtx) {
        return StreamBuilder<PaymentResult>(
          stream: paymentRepo.listenAndActivatePayment(
            chargeId: chargeId,
            user: currentUser,
            plan: _selectedPlan,
            currency: currency,
            method: methodInfo['name']! as String,
          ),
          builder: (context, snapshot) {
            final isDark = Theme.of(context).brightness == Brightness.dark;
            final result = snapshot.data;
            final isSuccess = result?.isSuccess == true;
            final isFinished = snapshot.connectionState == ConnectionState.done || isSuccess;

            return Container(
              padding: const EdgeInsets.all(24),
              decoration: BoxDecoration(
                color: isDark ? AppColors.darkSurface : Colors.white,
                borderRadius: const BorderRadius.vertical(top: Radius.circular(28)),
              ),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Container(
                    width: 44,
                    height: 5,
                    decoration: BoxDecoration(
                      color: Colors.grey.shade400,
                      borderRadius: BorderRadius.circular(10),
                    ),
                  ),
                  const Gap(20),
                  if (!isFinished && !isSuccess) ...[
                    const SizedBox(
                      height: 54,
                      width: 54,
                      child: CircularProgressIndicator(strokeWidth: 3.5, color: AppColors.primary),
                    ),
                    const Gap(18),
                    Text(
                      'A processar via NetShop Gateway (${methodInfo['name']}) 🔒',
                      style: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold),
                      textAlign: TextAlign.center,
                    ),
                    const Gap(8),
                    Text(
                      _selectedProviderKey == 'card'
                          ? 'Conclua a autorização na página segura de pagamento.\nNão feche esta janela.'
                          : 'Por favor, confirme a notificação / PIN no seu telemóvel para autorizar a transação.\nNão feche esta tela.',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 13, color: Colors.grey.shade600),
                    ),
                    const Gap(24),
                    OutlinedButton(
                      onPressed: () => Navigator.pop(modalCtx),
                      child: const Text('Cancelar / Verificar Mais Tarde'),
                    ),
                  ] else if (isSuccess) ...[
                    const Icon(Icons.check_circle_rounded, color: AppColors.accent, size: 64),
                    const Gap(14),
                    const Text(
                      '🎉 Pagamento Confirmado!',
                      style: TextStyle(fontSize: 22, fontWeight: FontWeight.w900),
                      textAlign: TextAlign.center,
                    ),
                    const Gap(6),
                    Text(
                      result?.message ?? 'O teu SparkMatch Pro foi ativado com sucesso!',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 14, color: Colors.grey.shade700),
                    ),
                    const Gap(20),
                    SizedBox(
                      width: double.infinity,
                      height: 50,
                      child: ElevatedButton.icon(
                        style: ElevatedButton.styleFrom(
                          backgroundColor: AppColors.primary,
                          foregroundColor: Colors.white,
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(25)),
                        ),
                        onPressed: () {
                          Navigator.pop(modalCtx);
                          ref.read(discoveryControllerProvider.notifier).unlockPremiumSubscription();
                          
                          if (result?.expiresAt != null) {
                            SubscriptionWelcomeService.showWelcomeReceiptModal(
                              context,
                              user: currentUser,
                              durationMonths: _selectedPlan.durationMonths,
                              expiresAt: result!.expiresAt!,
                            );
                          }
                        },
                        icon: const Icon(Icons.stars_rounded, color: Colors.amber),
                        label: const Text('Aproveitar o SparkMatch Pro 👑', style: TextStyle(fontWeight: FontWeight.bold)),
                      ),
                    ),
                  ] else ...[
                    const Icon(Icons.error_outline_rounded, color: Colors.redAccent, size: 64),
                    const Gap(14),
                    const Text(
                      'Pagamento Não Concluído',
                      style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
                    ),
                    const Gap(6),
                    Text(
                      result?.message ?? 'Não foi possível confirmar o pagamento. Tente novamente.',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 13, color: Colors.grey.shade600),
                    ),
                    const Gap(20),
                    ElevatedButton(
                      onPressed: () => Navigator.pop(modalCtx),
                      child: const Text('Fechar e Tentar de Novo'),
                    ),
                  ],
                ],
              ),
            );
          },
        );
      },
    );
  }

  void _openWhatsAppSupport() async {
    final currentUser = ref.read(currentUserNotifierProvider);
    final message = Uri.encodeComponent(
      'Olá Salésio! Preciso de assistência com a ativação do meu SparkMatch Pro via NetShop.\n'
      '• ID do Utilizador: ${currentUser.id}\n'
      '• Nome: ${currentUser.name}\n'
      '• Plano Desejado: ${_selectedPlan.title}',
    );
    final url = 'https://wa.me/258845942760?text=$message';
    await openExternalUrl(url);
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final selectedCurrency = ref.watch(selectedCurrencyProvider);
    final currentUser = ref.watch(currentUserNotifierProvider);
    final plans = PremiumPlan.availablePlans;
    final screenWidth = MediaQuery.of(context).size.width;
    final isDesktop = screenWidth > 900;
    final activeMethod = _paymentMethods[_selectedProviderKey]!;
    final pricing = _selectedPlan.pricing[selectedCurrency]!;
    final dateFormat = DateFormat('dd/MM/yyyy');
    final isMobileMoney = _selectedProviderKey != 'card';

    return ResponsiveLayout(
      child: Scaffold(
        appBar: AppBar(
          automaticallyImplyLeading: false,
          centerTitle: true,
          title: const Text('SparkMatch Pro 👑'),
          leading: IconButton(
            icon: const Icon(Icons.arrow_back_ios_new_rounded),
            tooltip: 'Voltar à Descoberta',
            onPressed: () {
              if (context.canPop()) {
                context.pop();
              } else {
                context.go('/discovery');
              }
            },
          ),
          actions: [
            IconButton(
              icon: const Icon(Icons.close_rounded),
              tooltip: 'Fechar',
              onPressed: () {
                if (context.canPop()) {
                  context.pop();
                } else {
                  context.go('/discovery');
                }
              },
            ),
          ],
        ),
        body: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              // Header Banner
              Container(
                padding: const EdgeInsets.all(24),
                decoration: BoxDecoration(
                  gradient: AppColors.primaryGradient,
                  borderRadius: BorderRadius.circular(24),
                  boxShadow: [
                    BoxShadow(
                      color: AppColors.primary.withValues(alpha: 0.3),
                      blurRadius: 16,
                      offset: const Offset(0, 8),
                    ),
                  ],
                ),
                child: Column(
                  children: [
                    const Icon(Icons.workspace_premium_rounded, color: Colors.white, size: 48),
                    const Gap(8),
                    const Text(
                      'SparkMatch Pro 👑',
                      style: TextStyle(color: Colors.white, fontSize: 28, fontWeight: FontWeight.w900),
                    ),
                    const Gap(4),
                    Text(
                      currentUser.isPaidPro
                          ? 'Tens uma assinatura Pro Ativa (Válida até ${currentUser.premiumExpiresAt != null ? dateFormat.format(currentUser.premiumExpiresAt!) : 'Vitalício'})! Podes renovar ou fazer upgrade abaixo.'
                          : 'Desbloqueia swipes ilimitados, sem anúncios e com ativação automática instantânea!',
                      textAlign: TextAlign.center,
                      style: TextStyle(color: Colors.white.withValues(alpha: 0.9), fontSize: 14),
                    ),
                  ],
                ),
              ),
              const Gap(24),

              // Currency Selector Wrap
              Wrap(
                alignment: WrapAlignment.spaceBetween,
                crossAxisAlignment: WrapCrossAlignment.center,
                spacing: 12,
                runSpacing: 10,
                children: [
                  Text(
                    'Moeda de Pagamento:',
                    style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold),
                  ),
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 12),
                    decoration: BoxDecoration(
                      color: isDark ? AppColors.darkSurface : Colors.white,
                      borderRadius: BorderRadius.circular(16),
                      border: Border.all(color: Colors.grey.shade300),
                    ),
                    child: DropdownButtonHideUnderline(
                      child: DropdownButton<CurrencyCode>(
                        value: selectedCurrency,
                        isDense: true,
                        items: const [
                          DropdownMenuItem(value: CurrencyCode.usd, child: Text('USD 🌐 (\$)', style: TextStyle(fontSize: 13))),
                          DropdownMenuItem(value: CurrencyCode.zar, child: Text('ZAR 🇿🇦 (Rand R)', style: TextStyle(fontSize: 13))),
                          DropdownMenuItem(value: CurrencyCode.eur, child: Text('EUR 🇪🇺 (€)', style: TextStyle(fontSize: 13))),
                          DropdownMenuItem(value: CurrencyCode.gbp, child: Text('GBP 🇬🇧 (£)', style: TextStyle(fontSize: 13))),
                          DropdownMenuItem(value: CurrencyCode.mzn, child: Text('MZN 🇲🇿 (Metical)', style: TextStyle(fontSize: 13))),
                          DropdownMenuItem(value: CurrencyCode.aoa, child: Text('AOA 🇦🇴 (Kwanza)', style: TextStyle(fontSize: 13))),
                          DropdownMenuItem(value: CurrencyCode.ngn, child: Text('NGN 🇳🇬 (Naira ₦)', style: TextStyle(fontSize: 13))),
                          DropdownMenuItem(value: CurrencyCode.kes, child: Text('KES 🇰🇪 (KSh)', style: TextStyle(fontSize: 13))),
                          DropdownMenuItem(value: CurrencyCode.brl, child: Text('BRL 🇧🇷 (R\$)', style: TextStyle(fontSize: 13))),
                        ],
                        onChanged: (val) {
                          if (val != null) ref.read(selectedCurrencyProvider.notifier).state = val;
                        },
                      ),
                    ),
                  ),
                ],
              ),
              const Gap(20),

              // 4 Side-by-Side Pricing Cards on Desktop
              if (isDesktop)
                Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: plans.map((plan) {
                    final isSelected = _selectedPlan.id == plan.id;
                    final isRecommended = plan.isPopular;
                    final p = plan.pricing[selectedCurrency]!;

                    return Expanded(
                      child: GestureDetector(
                        onTap: () => setState(() => _selectedPlan = plan),
                        child: Container(
                          margin: const EdgeInsets.symmetric(horizontal: 6),
                          decoration: BoxDecoration(
                            color: isSelected
                                ? AppColors.primary.withValues(alpha: 0.1)
                                : (isDark ? AppColors.darkSurface : Colors.white),
                            borderRadius: BorderRadius.circular(24),
                            border: Border.all(
                              color: isRecommended
                                  ? AppColors.secondary
                                  : (isSelected ? AppColors.primary : Colors.grey.shade300),
                              width: isRecommended || isSelected ? 2.5 : 1,
                            ),
                          ),
                          child: ClipRRect(
                            borderRadius: BorderRadius.circular(24),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.stretch,
                              children: [
                                if (isRecommended)
                                  Container(
                                    padding: const EdgeInsets.symmetric(vertical: 6),
                                    color: AppColors.secondary,
                                    child: const Text(
                                      '⭐ MAIS POPULAR',
                                      textAlign: TextAlign.center,
                                      style: TextStyle(
                                        color: Colors.white,
                                        fontSize: 10,
                                        fontWeight: FontWeight.bold,
                                      ),
                                    ),
                                  ),
                                Padding(
                                  padding: const EdgeInsets.all(16),
                                  child: Column(
                                    crossAxisAlignment: CrossAxisAlignment.start,
                                    children: [
                                      Text(
                                        plan.title,
                                        style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                                      ),
                                      const Gap(4),
                                      Text(
                                        plan.subtitle,
                                        style: TextStyle(fontSize: 11, color: Colors.grey.shade600),
                                      ),
                                      const Gap(14),
                                      Text(
                                        p.formatPrice(),
                                        style: const TextStyle(
                                          fontSize: 22,
                                          fontWeight: FontWeight.w900,
                                          color: AppColors.primary,
                                        ),
                                      ),
                                      const Gap(14),
                                      const Divider(),
                                      const Gap(10),
                                      ...plan.perks.map((perk) {
                                        return Padding(
                                          padding: const EdgeInsets.only(bottom: 8),
                                          child: Row(
                                            children: [
                                              const Icon(Icons.check_circle_rounded, color: AppColors.accent, size: 14),
                                              const Gap(6),
                                              Expanded(
                                                child: Text(
                                                  perk,
                                                  style: const TextStyle(fontSize: 11),
                                                ),
                                              ),
                                            ],
                                          ),
                                        );
                                      }),
                                    ],
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ),
                      ),
                    );
                  }).toList(),
                )
              else
                // Mobile Vertical Plan Cards (4 Tiers)
                ...plans.map((plan) {
                  final isSelected = _selectedPlan.id == plan.id;
                  final p = plan.pricing[selectedCurrency]!;

                  return GestureDetector(
                    onTap: () => setState(() => _selectedPlan = plan),
                    child: Container(
                      margin: const EdgeInsets.only(bottom: 14),
                      padding: const EdgeInsets.all(18),
                      decoration: BoxDecoration(
                        color: isSelected
                            ? AppColors.primary.withValues(alpha: 0.12)
                            : (isDark ? AppColors.darkSurfaceVariant : Colors.white),
                        borderRadius: BorderRadius.circular(20),
                        border: Border.all(
                          color: isSelected ? AppColors.primary : Colors.grey.shade300,
                          width: isSelected ? 2 : 1,
                        ),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            mainAxisAlignment: MainAxisAlignment.spaceBetween,
                            children: [
                              Text(
                                plan.title,
                                style: TextStyle(
                                  fontSize: 17,
                                  fontWeight: FontWeight.bold,
                                  color: isSelected ? AppColors.primary : null,
                                ),
                              ),
                              Text(
                                p.formatPrice(),
                                style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: AppColors.primary),
                              ),
                            ],
                          ),
                          const Gap(4),
                          Text(plan.subtitle, style: theme.textTheme.bodyMedium),
                          const Gap(10),
                          ...plan.perks.map((perk) {
                            return Padding(
                              padding: const EdgeInsets.only(bottom: 4),
                              child: Row(
                                children: [
                                  const Icon(Icons.check_circle_rounded, color: AppColors.accent, size: 16),
                                  const Gap(8),
                                  Expanded(child: Text(perk, style: const TextStyle(fontSize: 13))),
                                ],
                              ),
                            );
                          }),
                        ],
                      ),
                    ),
                  );
                }),

              const Gap(24),

              // 4 Payment Methods (NetShop)
              Text(
                'Método de Pagamento Automatizado (NetShop 🇲🇿):',
                style: theme.textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold),
              ),
              const Gap(12),

              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: _paymentMethods.keys.map((key) {
                  final isSelected = _selectedProviderKey == key;
                  final info = _paymentMethods[key]!;

                  return ChoiceChip(
                    padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 10),
                    avatar: Image.asset(
                      info['logo']! as String,
                      height: 20,
                      fit: BoxFit.contain,
                      errorBuilder: (context, error, stackTrace) =>
                          Icon(info['icon'] as IconData, size: 18, color: isSelected ? AppColors.primary : Colors.grey),
                    ),
                    label: Text(
                      info['name']! as String,
                      style: TextStyle(
                        fontSize: 12,
                        fontWeight: FontWeight.bold,
                        color: isSelected ? AppColors.primary : null,
                      ),
                    ),
                    selected: isSelected,
                    selectedColor: AppColors.primary.withValues(alpha: 0.18),
                    onSelected: (selected) {
                      if (selected) setState(() => _selectedProviderKey = key);
                    },
                  );
                }).toList(),
              ),
              const Gap(16),

              // Payment Details Container & Phone Number Input
              Container(
                padding: const EdgeInsets.all(18),
                decoration: BoxDecoration(
                  color: isDark ? AppColors.darkSurface : Colors.grey.shade100,
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: AppColors.primary.withValues(alpha: 0.4), width: 1.5),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Image.asset(
                          activeMethod['logo']! as String,
                          height: 36,
                          fit: BoxFit.contain,
                          errorBuilder: (context, error, stackTrace) =>
                              Icon(activeMethod['icon'] as IconData, size: 32, color: AppColors.primary),
                        ),
                        const Gap(12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                activeMethod['provider']! as String,
                                style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                              ),
                              Text(
                                NetshopConfig.isConfigured ? 'Gateway NetShop Ativa 🔒' : 'Modo Seguro NetShop ⚡',
                                style: const TextStyle(fontSize: 12, color: AppColors.accent, fontWeight: FontWeight.w600),
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                    const Gap(10),
                    Text(
                      activeMethod['description']! as String,
                      style: TextStyle(fontSize: 13, color: Colors.grey.shade600),
                    ),

                    // Phone input for mobile money wallets
                    if (isMobileMoney) ...[
                      const Gap(14),
                      Text(
                        'Número para receber o pedido de PIN (${activeMethod['phonePrefix']}):',
                        style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w700),
                      ),
                      const Gap(6),
                      TextField(
                        controller: _phoneController,
                        keyboardType: TextInputType.phone,
                        decoration: InputDecoration(
                          hintText: 'Ex: ${activeMethod['defaultPhone']}',
                          prefixIcon: const Icon(Icons.phone_iphone_rounded, size: 20),
                          prefixText: '+258 ',
                          isDense: true,
                          filled: true,
                          fillColor: isDark ? Colors.black26 : Colors.white,
                          border: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(14),
                            borderSide: BorderSide(color: Colors.grey.shade400),
                          ),
                          focusedBorder: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(14),
                            borderSide: const BorderSide(color: AppColors.primary, width: 2),
                          ),
                        ),
                      ),
                    ],

                    const Gap(12),
                    const Divider(),
                    const Gap(8),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        const Text('Total a Pagar:', style: TextStyle(fontWeight: FontWeight.w600)),
                        Text(
                          pricing.formatPrice(),
                          style: const TextStyle(
                            fontWeight: FontWeight.w900,
                            fontSize: 18,
                            color: AppColors.primary,
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
              const Gap(24),

              // Automated Pay Button
              SizedBox(
                height: 56,
                child: ElevatedButton.icon(
                  style: ElevatedButton.styleFrom(
                    backgroundColor: AppColors.primary,
                    foregroundColor: Colors.white,
                    elevation: 4,
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
                  ),
                  onPressed: _isProcessing ? null : _startNetshopCheckout,
                  icon: _isProcessing
                      ? const SizedBox(
                          height: 20,
                          width: 20,
                          child: CircularProgressIndicator(strokeWidth: 2, color: Colors.white),
                        )
                      : const Icon(Icons.bolt_rounded, color: Colors.amber, size: 24),
                  label: Text(
                    _isProcessing
                        ? 'A Iniciar Cobrança...'
                        : 'Pagar ${pricing.formatPrice()} via ${(activeMethod['name'] as String).split(' ').first} ⚡',
                    style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                  ),
                ),
              ),

              const Gap(16),

              // Fallback WhatsApp Support Button
              Center(
                child: TextButton.icon(
                  onPressed: _openWhatsAppSupport,
                  icon: const Icon(Icons.chat_rounded, color: Color(0xFF25D366), size: 18),
                  label: const Text(
                    'Dúvidas ou Suporte? Falar no WhatsApp',
                    style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
