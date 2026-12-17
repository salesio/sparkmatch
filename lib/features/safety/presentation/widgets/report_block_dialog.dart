import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:gap/gap.dart';
import '../../../../core/theme/app_colors.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../../discovery/presentation/controllers/discovery_controller.dart';

class ReportBlockDialog extends ConsumerStatefulWidget {
  final UserProfile userToReport;

  const ReportBlockDialog({
    super.key,
    required this.userToReport,
  });

  @override
  ConsumerState<ReportBlockDialog> createState() => _ReportBlockDialogState();
}

class _ReportBlockDialogState extends ConsumerState<ReportBlockDialog> {
  String? _selectedReason;
  final List<String> _reasons = const [
    'Perfil Falso / Impostor',
    'Comportamento Ofensivo ou Assédio',
    'Conteúdo Impróprio / Sexual',
    'Spam ou Golfe',
    'Menor de 18 Anos',
    'Outro Motivo',
  ];

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;

    return Container(
      padding: EdgeInsets.only(
        left: 20,
        right: 20,
        top: 20,
        bottom: MediaQuery.of(context).viewInsets.bottom + 24,
      ),
      decoration: BoxDecoration(
        color: isDark ? AppColors.darkSurface : Colors.white,
        borderRadius: const BorderRadius.vertical(top: Radius.circular(28)),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // Drag Handle
          Center(
            child: Container(
              width: 40,
              height: 4,
              decoration: BoxDecoration(
                color: Colors.grey.shade400,
                borderRadius: BorderRadius.circular(2),
              ),
            ),
          ),
          const Gap(16),

          // Header
          Row(
            children: [
              const Icon(Icons.shield_rounded, color: AppColors.primary, size: 24),
              const Gap(10),
              Text(
                'Segurança & Moderacão',
                style: theme.textTheme.titleLarge?.copyWith(fontWeight: FontWeight.bold),
              ),
            ],
          ),
          const Gap(6),
          Text(
            'Denunciar ou bloquear ${widget.userToReport.name}. O teu anonimato está garantido.',
            style: theme.textTheme.bodyMedium,
          ),
          const Gap(20),

          Text(
            'Selecione o motivo:',
            style: theme.textTheme.bodyLarge?.copyWith(fontWeight: FontWeight.bold),
          ),
          const Gap(10),

          // Reason Options
          ..._reasons.map((reason) {
            final isSelected = _selectedReason == reason;
            return InkWell(
              onTap: () => setState(() => _selectedReason = reason),
              borderRadius: BorderRadius.circular(12),
              child: Container(
                margin: const EdgeInsets.only(bottom: 8),
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
                decoration: BoxDecoration(
                  color: isSelected
                      ? AppColors.primary.withValues(alpha: 0.12)
                      : (isDark ? AppColors.darkSurfaceVariant : Colors.grey.shade100),
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(
                    color: isSelected ? AppColors.primary : Colors.transparent,
                    width: 1.5,
                  ),
                ),
                child: Row(
                  children: [
                    Icon(
                      isSelected ? Icons.check_circle_rounded : Icons.circle_outlined,
                      color: isSelected ? AppColors.primary : Colors.grey,
                      size: 20,
                    ),
                    const Gap(12),
                    Expanded(
                      child: Text(
                        reason,
                        style: TextStyle(
                          fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                          color: isSelected ? AppColors.primary : null,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            );
          }),

          const Gap(16),

          // Action Buttons
          Row(
            children: [
              // Block User Button
              Expanded(
                child: OutlinedButton.icon(
                  style: OutlinedButton.styleFrom(
                    foregroundColor: AppColors.passRed,
                    side: const BorderSide(color: AppColors.passRed, width: 1.5),
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  ),
                  onPressed: () {
                    ref.read(discoveryControllerProvider.notifier).blockUser(widget.userToReport.id);
                    Navigator.pop(context);
                    ScaffoldMessenger.of(context).showSnackBar(
                      SnackBar(
                        content: Text('${widget.userToReport.name} foi bloqueado(a).'),
                        backgroundColor: AppColors.passRed,
                      ),
                    );
                  },
                  icon: const Icon(Icons.block_rounded, size: 18),
                  label: const Text('Bloquear', style: TextStyle(fontWeight: FontWeight.bold)),
                ),
              ),
              const Gap(12),

              // Submit Report Button
              Expanded(
                child: ElevatedButton.icon(
                  style: ElevatedButton.styleFrom(
                    backgroundColor: AppColors.primary,
                    foregroundColor: Colors.white,
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  ),
                  onPressed: _selectedReason == null
                      ? null
                      : () {
                          ref.read(discoveryControllerProvider.notifier).blockUser(widget.userToReport.id);
                          Navigator.pop(context);
                          ScaffoldMessenger.of(context).showSnackBar(
                            const SnackBar(
                              content: Text('Denúncia enviada. Obrigado por manter o SparkMatch seguro!'),
                              backgroundColor: AppColors.accent,
                            ),
                          );
                        },
                  icon: const Icon(Icons.send_rounded, size: 18),
                  label: const Text('Denunciar', style: TextStyle(fontWeight: FontWeight.bold)),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
