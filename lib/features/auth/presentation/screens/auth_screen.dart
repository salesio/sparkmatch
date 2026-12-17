import 'package:flutter/material.dart';
import 'package:gap/gap.dart';
import 'package:go_router/go_router.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../../core/utils/responsive_layout.dart';

class AuthScreen extends StatefulWidget {
  const AuthScreen({super.key});

  @override
  State<AuthScreen> createState() => _AuthScreenState();
}

class _AuthScreenState extends State<AuthScreen> {
  final _phoneController = TextEditingController();
  final _otpController = TextEditingController();
  bool _isOtpSent = false;
  String _selectedCountryCode = '+244'; // Default Angola 🇦🇴

  final List<Map<String, String>> _countryCodes = const [
    {'code': '+244', 'country': 'Angola 🇦🇴'},
    {'code': '+351', 'country': 'Portugal 🇵🇹'},
    {'code': '+55', 'country': 'Brasil 🇧🇷'},
    {'code': '+238', 'country': 'Cabo Verde 🇨🇻'},
    {'code': '+258', 'country': 'Moçambique 🇲🇿'},
    {'code': '+245', 'country': 'Guiné-Bissau 🇬🇼'},
    {'code': '+239', 'country': 'São Tomé 🇸🇹'},
    {'code': '+670', 'country': 'Timor-Leste 🇹🇱'},
  ];

  void _sendOtp() {
    if (_phoneController.text.trim().isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Por favor insira um número de telefone válido.')),
      );
      return;
    }
    setState(() => _isOtpSent = true);
  }

  void _verifyOtp() {
    if (_otpController.text.trim().length < 4) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Insira o código SMS de 4 dígitos.')),
      );
      return;
    }
    context.go('/onboarding');
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return ResponsiveLayout(
      child: Scaffold(
        body: SafeArea(
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Spacer(),

                // Branding Header Logo
                Center(
                  child: Image.asset(
                    'assets/images/app_logo.png',
                    height: 110,
                    fit: BoxFit.contain,
                  ),
                ),
                const Gap(16),
                Center(
                  child: ShaderMask(
                    shaderCallback: (bounds) => AppColors.primaryGradient.createShader(bounds),
                    child: const Text(
                      'SparkMatch',
                      style: TextStyle(
                        fontSize: 36,
                        fontWeight: FontWeight.w900,
                        color: Colors.white,
                        letterSpacing: -1,
                      ),
                    ),
                  ),
                ),
                const Gap(6),
                Text(
                  'Conexões autênticas em todo o mundo! 🌍',
                  textAlign: TextAlign.center,
                  style: theme.textTheme.bodyMedium?.copyWith(fontWeight: FontWeight.w600),
                ),

                const Spacer(),

                // Phone Auth Form / OTP Verification Form
                if (!_isOtpSent) ...[
                  Text(
                    'Entrar com número de telemóvel',
                    style: theme.textTheme.titleLarge?.copyWith(fontWeight: FontWeight.bold),
                  ),
                  const Gap(12),
                  Row(
                    children: [
                      // Country Code Selector
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 12),
                        decoration: BoxDecoration(
                          color: theme.cardColor,
                          borderRadius: BorderRadius.circular(16),
                          border: Border.all(color: Colors.grey.shade300),
                        ),
                        child: DropdownButtonHideUnderline(
                          child: DropdownButton<String>(
                            value: _selectedCountryCode,
                            items: _countryCodes.map((item) {
                              return DropdownMenuItem(
                                value: item['code'],
                                child: Text('${item['country']} (${item['code']})'),
                              );
                            }).toList(),
                            onChanged: (val) {
                              if (val != null) setState(() => _selectedCountryCode = val);
                            },
                          ),
                        ),
                      ),
                      const Gap(10),
                      // Phone Number Input
                      Expanded(
                        child: TextField(
                          controller: _phoneController,
                          keyboardType: TextInputType.phone,
                          decoration: InputDecoration(
                            hintText: '9XX XXX XXX',
                            filled: true,
                            border: OutlineInputBorder(
                              borderRadius: BorderRadius.circular(16),
                              borderSide: BorderSide.none,
                            ),
                          ),
                        ),
                      ),
                    ],
                  ),
                  const Gap(16),
                  ElevatedButton.icon(
                    onPressed: _sendOtp,
                    icon: const Icon(Icons.sms_rounded),
                    label: const Text('Enviar Código SMS'),
                  ),
                ] else ...[
                  Text(
                    'Código SMS enviado',
                    style: theme.textTheme.titleLarge?.copyWith(fontWeight: FontWeight.bold),
                  ),
                  const Gap(6),
                  Text(
                    'Enviámos um código para $_selectedCountryCode ${_phoneController.text}',
                    style: theme.textTheme.bodyMedium,
                  ),
                  const Gap(16),
                  TextField(
                    controller: _otpController,
                    keyboardType: TextInputType.number,
                    maxLength: 6,
                    textAlign: TextAlign.center,
                    style: const TextStyle(fontSize: 24, letterSpacing: 8, fontWeight: FontWeight.bold),
                    decoration: InputDecoration(
                      hintText: '• • • •',
                      filled: true,
                      border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(16),
                        borderSide: BorderSide.none,
                      ),
                    ),
                  ),
                  const Gap(12),
                  ElevatedButton(
                    onPressed: _verifyOtp,
                    child: const Text('Confirmar & Entrar'),
                  ),
                  TextButton(
                    onPressed: () => setState(() => _isOtpSent = false),
                    child: const Text('Alterar Número'),
                  ),
                ],

                const Gap(24),
                Row(
                  children: [
                    Expanded(child: Divider(color: Colors.grey.shade300)),
                    const Padding(
                      padding: EdgeInsets.symmetric(horizontal: 12),
                      child: Text('ou continuar com', style: TextStyle(color: Colors.grey)),
                    ),
                    Expanded(child: Divider(color: Colors.grey.shade300)),
                  ],
                ),
                const Gap(20),

                // Google Sign-In Button
                OutlinedButton.icon(
                  style: OutlinedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
                  ),
                  onPressed: () => context.go('/onboarding'),
                  icon: Image.asset(
                    'assets/images/google_logo.png',
                    height: 22,
                    errorBuilder: (context, error, stackTrace) => const Icon(Icons.account_circle, color: AppColors.secondary),
                  ),
                  label: const Text(
                    'Continuar com Google',
                    style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                  ),
                ),

                const Spacer(),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
