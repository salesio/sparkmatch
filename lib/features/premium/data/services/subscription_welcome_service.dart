import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:gap/gap.dart';
import 'package:intl/intl.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../profile/domain/models/user_profile.dart';

class SubscriptionWelcomeService {
  static String getTierName(int months) {
    switch (months) {
      case 1:
        return 'Pro Bronze 🥉 (1 Mês)';
      case 3:
        return 'Pro Prata 🥈 (3 Meses)';
      case 6:
        return 'Pro Ouro 🥇 (6 Meses)';
      case 12:
        return 'Pro Diamante VIP 💎 (12 Meses)';
      default:
        return 'Pro $months Meses 👑';
    }
  }

  static String generateWelcomeEmail({
    required UserProfile user,
    required int durationMonths,
    required DateTime expiresAt,
  }) {
    final dateFormat = DateFormat('dd/MM/yyyy');
    final tierName = getTierName(durationMonths);
    final formattedDate = dateFormat.format(expiresAt);

    return '''
Assunto: 🎉 Bem-vindo(a) ao SparkMatch Pro, ${user.name}! A tua assinatura está ativa.

Olá ${user.name},

Parabéns! O teu plano $tierName foi ativado com sucesso na plataforma SparkMatch.

Detalhes da tua Assinatura:
----------------------------------------
• Titular da Conta: ${user.name}
• E-mail: ${user.displayEmail}
• ID de Utilizador: ${user.id}
• Plano: $tierName
• Válido até: $formattedDate
• Estado: Ativo 👑
----------------------------------------

Vantagens Imediatas no teu perfil:
✨ Swipes ilimitados diários
✨ Sem anúncios nem interrupções
✨ Destaque prioritário para novos matches
✨ Ver quem visitou e gostou do teu perfil
✨ Suporte VIP prioritário

Caso precises de assistência, contacta o nosso suporte VIP pelo WhatsApp: +258 84 594 2760.

Desejamos-te excelentes conexões!
Equipa SparkMatch 💖
''';
  }

  static String generateWelcomeSms({
    required UserProfile user,
    required int durationMonths,
    required DateTime expiresAt,
  }) {
    final dateFormat = DateFormat('dd/MM/yyyy');
    final formattedDate = dateFormat.format(expiresAt);
    final tierName = getTierName(durationMonths);

    return 'SparkMatch: Parabéns ${user.name}! O teu plano $tierName foi ativado com sucesso e é válido até $formattedDate. Aproveita swipes ilimitados e sem anúncios!';
  }

  static String generateWelcomeWhatsApp({
    required UserProfile user,
    required int durationMonths,
    required DateTime expiresAt,
  }) {
    final dateFormat = DateFormat('dd/MM/yyyy');
    final formattedDate = dateFormat.format(expiresAt);
    final tierName = getTierName(durationMonths);

    return Uri.encodeComponent(
      '🎉 Olá ${user.name}! A tua assinatura *$tierName* no *SparkMatch* foi ativada com sucesso!\n\n'
      '• *Validade:* $formattedDate\n'
      '• *Benefícios:* Swipes ilimitados, sem anúncios, super likes diários e visibilidade máxima.\n\n'
      'Abre agora o app SparkMatch e desfruta das tuas vantagens Pro! 👑💖',
    );
  }

  static void showWelcomeReceiptModal(
    BuildContext context, {
    required UserProfile user,
    required int durationMonths,
    required DateTime expiresAt,
  }) {
    final emailText = generateWelcomeEmail(user: user, durationMonths: durationMonths, expiresAt: expiresAt);
    final smsText = generateWelcomeSms(user: user, durationMonths: durationMonths, expiresAt: expiresAt);
    final tierName = getTierName(durationMonths);
    final dateFormat = DateFormat('dd/MM/yyyy');
    final formattedDate = dateFormat.format(expiresAt);

    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      shape: const RoundedRectangleBorder(
        borderRadius: BorderRadius.vertical(top: Radius.circular(28)),
      ),
      builder: (ctx) {
        final isDark = Theme.of(ctx).brightness == Brightness.dark;

        return DraggableScrollableSheet(
          initialChildSize: 0.75,
          maxChildSize: 0.95,
          minChildSize: 0.5,
          expand: false,
          builder: (sheetCtx, scrollController) {
            return Container(
              padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
              decoration: BoxDecoration(
                color: isDark ? AppColors.darkSurface : Colors.white,
                borderRadius: const BorderRadius.vertical(top: Radius.circular(28)),
              ),
              child: ListView(
                controller: scrollController,
                children: [
                  Center(
                    child: Container(
                      width: 44,
                      height: 5,
                      decoration: BoxDecoration(
                        color: Colors.grey.shade400,
                        borderRadius: BorderRadius.circular(10),
                      ),
                    ),
                  ),
                  const Gap(16),
                  Row(
                    children: [
                      const Icon(Icons.celebration_rounded, color: Colors.amber, size: 28),
                      const Gap(10),
                      Expanded(
                        child: Text(
                          'Ativação Pro Confirmada! 👑',
                          style: Theme.of(ctx).textTheme.titleLarge?.copyWith(fontWeight: FontWeight.bold),
                        ),
                      ),
                      IconButton(
                        icon: const Icon(Icons.close_rounded),
                        onPressed: () => Navigator.pop(ctx),
                      ),
                    ],
                  ),
                  const Divider(),
                  const Gap(12),
                  Container(
                    padding: const EdgeInsets.all(16),
                    decoration: BoxDecoration(
                      color: AppColors.accent.withValues(alpha: 0.12),
                      borderRadius: BorderRadius.circular(18),
                      border: Border.all(color: AppColors.accent.withValues(alpha: 0.3)),
                    ),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text('Utilizador: ${user.name} (${user.displayEmail})', style: const TextStyle(fontWeight: FontWeight.bold)),
                        const Gap(4),
                        Text('Plano Ativado: $tierName', style: const TextStyle(color: AppColors.accent, fontWeight: FontWeight.bold)),
                        const Gap(4),
                        Text('Validade: Até $formattedDate', style: const TextStyle(fontWeight: FontWeight.bold)),
                      ],
                    ),
                  ),
                  const Gap(20),
                  Text('Mensagem de Boas-Vindas por SMS:', style: Theme.of(ctx).textTheme.titleSmall?.copyWith(fontWeight: FontWeight.bold)),
                  const Gap(6),
                  Container(
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: isDark ? Colors.black26 : Colors.grey.shade100,
                      borderRadius: BorderRadius.circular(12),
                      border: Border.all(color: Colors.grey.withValues(alpha: 0.3)),
                    ),
                    child: SelectableText(smsText, style: const TextStyle(fontSize: 12)),
                  ),
                  const Gap(6),
                  ElevatedButton.icon(
                    onPressed: () {
                      Clipboard.setData(ClipboardData(text: smsText));
                      ScaffoldMessenger.of(context).showSnackBar(
                        const SnackBar(content: Text('Texto do SMS copiado para a Área de Transferência! 📋')),
                      );
                    },
                    icon: const Icon(Icons.copy_rounded, size: 16),
                    label: const Text('Copiar Texto para SMS'),
                    style: ElevatedButton.styleFrom(backgroundColor: AppColors.primary, foregroundColor: Colors.white),
                  ),
                  const Gap(20),
                  Text('E-mail Oficial de Boas-Vindas:', style: Theme.of(ctx).textTheme.titleSmall?.copyWith(fontWeight: FontWeight.bold)),
                  const Gap(6),
                  Container(
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: isDark ? Colors.black26 : Colors.grey.shade100,
                      borderRadius: BorderRadius.circular(12),
                      border: Border.all(color: Colors.grey.withValues(alpha: 0.3)),
                    ),
                    child: SelectableText(emailText, style: const TextStyle(fontSize: 12)),
                  ),
                  const Gap(6),
                  ElevatedButton.icon(
                    onPressed: () {
                      Clipboard.setData(ClipboardData(text: emailText));
                      ScaffoldMessenger.of(context).showSnackBar(
                        const SnackBar(content: Text('E-mail copiado para a Área de Transferência! 📋')),
                      );
                    },
                    icon: const Icon(Icons.copy_rounded, size: 16),
                    label: const Text('Copiar E-mail de Boas-Vindas'),
                    style: ElevatedButton.styleFrom(backgroundColor: Colors.teal.shade700, foregroundColor: Colors.white),
                  ),
                  const Gap(20),
                ],
              ),
            );
          },
        );
      },
    );
  }
}
