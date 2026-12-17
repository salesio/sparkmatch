import 'dart:async';
import 'dart:convert';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import '../../../../core/config/payment_server_config.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../domain/models/premium_plan.dart';

enum NetshopPaymentStatus {
  pending,
  paid,
  failed,
  cancelled,
  unknown;

  static NetshopPaymentStatus fromString(String? val) {
    switch (val?.toLowerCase()) {
      case 'paid':
      case 'completed':
      case 'success':
        return NetshopPaymentStatus.paid;
      case 'failed':
      case 'error':
        return NetshopPaymentStatus.failed;
      case 'cancelled':
      case 'canceled':
        return NetshopPaymentStatus.cancelled;
      case 'pending':
      case 'processing':
        return NetshopPaymentStatus.pending;
      default:
        return NetshopPaymentStatus.unknown;
    }
  }
}

class NetshopChargeResponse {
  final String id;
  final double amount;
  final String reference;
  final NetshopPaymentStatus status;
  final String method;
  final String? hostedUrl;
  final String? transactionId;
  final String? failedReason;
  final bool isSandbox;

  const NetshopChargeResponse({
    required this.id,
    required this.amount,
    required this.reference,
    required this.status,
    required this.method,
    this.hostedUrl,
    this.transactionId,
    this.failedReason,
    this.isSandbox = false,
  });

  factory NetshopChargeResponse.fromJson(Map<String, dynamic> json, {bool isSandbox = false}) {
    String? txId;
    if (json['provider'] != null && json['provider'] is Map) {
      txId = json['provider']['transactionID']?.toString();
    }

    String? hostedCheckoutUrl;
    if (json['checkout'] != null && json['checkout'] is Map) {
      hostedCheckoutUrl = json['checkout']['hosted_url']?.toString();
    }

    return NetshopChargeResponse(
      id: (json['id'] ?? '').toString(),
      amount: (json['amount'] is num)
          ? (json['amount'] as num).toDouble()
          : double.tryParse(json['amount']?.toString() ?? '0') ?? 0.0,
      reference: (json['reference'] ?? '').toString(),
      status: NetshopPaymentStatus.fromString(json['status']?.toString()),
      method: (json['method'] ?? 'mpesa').toString(),
      hostedUrl: hostedCheckoutUrl,
      transactionId: txId,
      failedReason: json['failed_reason']?.toString(),
      isSandbox: isSandbox,
    );
  }
}

class NetshopService {
  final http.Client _client;

  NetshopService({http.Client? client}) : _client = client ?? http.Client();

  Future<Map<String, String>> _authHeaders() async {
    final token = await FirebaseAuth.instance.currentUser?.getIdToken();
    return {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      if (token != null) 'Authorization': 'Bearer $token',
    };
  }

  /// Gera uma referência única para a transação no formato: `DM_{USER_ID_PREFIX}_{TIMESTAMP}`
  String generateReference(String userId) {
    final userPrefix = userId.replaceAll(RegExp(r'[^a-zA-Z0-9]'), '').take(6);
    final timestamp = DateTime.now().millisecondsSinceEpoch;
    return 'DM_${userPrefix}_$timestamp';
  }

  /// Normaliza o número de telemóvel para o padrão internacional Moçambicano (+25884xxxxxxx)
  String formatMozPhone(String phone) {
    var digits = phone.replaceAll(RegExp(r'[^0-9]'), '');
    if (digits.startsWith('258')) {
      return '+$digits';
    }
    if (digits.length == 9 && (digits.startsWith('82') || digits.startsWith('83') || digits.startsWith('84') || digits.startsWith('85') || digits.startsWith('86') || digits.startsWith('87'))) {
      return '+258$digits';
    }
    return '+$digits';
  }

  /// Cria uma cobrança na NetShop via Cloud Function (server-side secrets).
  ///
  /// Falls back to a simulated sandbox ONLY in debug builds when no
  /// PAYMENT_FUNCTIONS_BASE_URL is configured. Release builds fail closed.
  Future<NetshopChargeResponse> createCharge({
    required UserProfile user,
    required PremiumPlan plan,
    required CurrencyCode currency,
    required String method, // 'mpesa', 'emola', 'mkesh', 'card'
    String? phoneNumber,
  }) async {
    final pricing = plan.pricing[currency]!;
    final reference = generateReference(user.id);

    if (!PaymentServerConfig.isConfigured) {
      if (kReleaseMode) {
        throw Exception(
            'Pagamentos não configurados nesta build. Configure PAYMENT_FUNCTIONS_BASE_URL.');
      }
      debugPrint('NetShop em modo Sandbox (debug). Gerando cobrança simulada.');
      await Future.delayed(const Duration(milliseconds: 1200));
      final isCard = method == 'card';
      return NetshopChargeResponse(
        id: 'ch_SIM_${DateTime.now().millisecondsSinceEpoch}',
        amount: pricing.monthlyPrice,
        reference: reference,
        status: NetshopPaymentStatus.pending,
        method: method,
        hostedUrl: isCard ? 'https://www.netshop.co.mz/pay/card/SIM_CHECKOUT' : null,
        isSandbox: true,
      );
    }

    final formattedMsisdn = phoneNumber != null && phoneNumber.trim().isNotEmpty
        ? formatMozPhone(phoneNumber.trim())
        : null;
    final response = await _client.post(
      PaymentServerConfig.createNetshopChargeUri(),
      headers: await _authHeaders(),
      body: jsonEncode({
        'amount': pricing.monthlyPrice,
        'currency': currency.name.toUpperCase(),
        'method': method,
        if (method != 'card' && formattedMsisdn != null) 'msisdn': formattedMsisdn,
        'reference': reference,
        'planId': plan.id,
        'durationMonths': plan.durationMonths,
      }),
    );
    if (response.statusCode == 200 || response.statusCode == 201) {
      final Map<String, dynamic> json = jsonDecode(response.body);
      final inner = json['charge'] is Map<String, dynamic>
          ? json['charge'] as Map<String, dynamic>
          : json;
      return NetshopChargeResponse.fromJson(inner, isSandbox: false);
    }
    throw Exception(
        'Falha ao criar cobrança (${response.statusCode}): ${response.body}');
  }

  /// Consulta o estado via Cloud Function (or debug sandbox for SIM ids).
  Future<NetshopChargeResponse> checkChargeStatus(String chargeIdOrRef, [String method = 'mpesa']) async {
    if (!PaymentServerConfig.isConfigured || chargeIdOrRef.startsWith('ch_SIM_')) {
      if (PaymentServerConfig.isConfigured && !chargeIdOrRef.startsWith('ch_SIM_')) {
        // fall through to server check below
      } else {
        await Future.delayed(const Duration(milliseconds: 800));
        return NetshopChargeResponse(
          id: chargeIdOrRef,
          amount: 0.0,
          reference: 'SIM_REF',
          status: NetshopPaymentStatus.paid,
          method: method,
          transactionId: 'TX_NETSHOP_SIM_${DateTime.now().millisecondsSinceEpoch}',
          isSandbox: true,
        );
      }
    }

    final response = await _client.get(
      PaymentServerConfig.netshopChargeStatusUri(chargeIdOrRef),
      headers: await _authHeaders(),
    );
    if (response.statusCode == 200) {
      final Map<String, dynamic> json = jsonDecode(response.body);
      final inner = json['charge'] is Map<String, dynamic>
          ? json['charge'] as Map<String, dynamic>
          : json;
      return NetshopChargeResponse.fromJson(inner, isSandbox: false);
    }
    throw Exception('Falha ao consultar estado da cobrança ($chargeIdOrRef): ${response.statusCode}');
  }

  /// Monitoriza a cobrança por polling em tempo real até ser paga ou cancelada
  Stream<NetshopChargeResponse> pollChargeStatus(
    String chargeIdOrRef, {
    String method = 'mpesa',
    Duration interval = const Duration(seconds: 4),
    Duration timeout = const Duration(minutes: 2),
  }) async* {
    final startTime = DateTime.now();

    while (DateTime.now().difference(startTime) < timeout) {
      try {
        final charge = await checkChargeStatus(chargeIdOrRef, method);
        yield charge;

        if (charge.status == NetshopPaymentStatus.paid ||
            charge.status == NetshopPaymentStatus.failed ||
            charge.status == NetshopPaymentStatus.cancelled) {
          return;
        }
      } catch (e) {
        debugPrint('⚠️ Erro de polling NetShop: $e');
      }

      await Future.delayed(interval);
    }

    yield NetshopChargeResponse(
      id: chargeIdOrRef,
      amount: 0.0,
      reference: '',
      status: NetshopPaymentStatus.failed,
      method: 'unknown',
      failedReason: 'Tempo limite excedido para a autorização do pagamento.',
    );
  }
}

extension on String {
  String take(int n) => length <= n ? this : substring(0, n);
}
