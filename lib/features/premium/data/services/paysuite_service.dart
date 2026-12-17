import 'dart:async';
import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:http/http.dart' as http;
import '../../../../core/config/payment_server_config.dart';
import '../../../profile/domain/models/user_profile.dart';
import '../../domain/models/premium_plan.dart';

enum PaySuitePaymentStatus {
  pending,
  paid,
  failed,
  cancelled,
  unknown;

  static PaySuitePaymentStatus fromString(String? val) {
    switch (val?.toLowerCase()) {
      case 'paid':
      case 'completed':
      case 'success':
        return PaySuitePaymentStatus.paid;
      case 'failed':
      case 'error':
        return PaySuitePaymentStatus.failed;
      case 'cancelled':
      case 'canceled':
        return PaySuitePaymentStatus.cancelled;
      case 'pending':
      case 'processing':
        return PaySuitePaymentStatus.pending;
      default:
        return PaySuitePaymentStatus.unknown;
    }
  }
}

class PaySuitePaymentResponse {
  final String id;
  final double amount;
  final String reference;
  final PaySuitePaymentStatus status;
  final String? checkoutUrl;
  final String? transactionId;
  final String? message;
  final bool isSandbox;

  const PaySuitePaymentResponse({
    required this.id,
    required this.amount,
    required this.reference,
    required this.status,
    this.checkoutUrl,
    this.transactionId,
    this.message,
    this.isSandbox = false,
  });

  factory PaySuitePaymentResponse.fromJson(Map<String, dynamic> json, {bool isSandbox = false}) {
    final data = json['data'] is Map<String, dynamic> ? json['data'] as Map<String, dynamic> : json;
    
    String? txId;
    if (data['transaction'] != null && data['transaction'] is Map) {
      txId = data['transaction']['transaction_id']?.toString() ?? data['transaction']['id']?.toString();
    }

    return PaySuitePaymentResponse(
      id: (data['id'] ?? data['payment_id'] ?? '').toString(),
      amount: (data['amount'] is num) ? (data['amount'] as num).toDouble() : double.tryParse(data['amount']?.toString() ?? '0') ?? 0.0,
      reference: (data['reference'] ?? '').toString(),
      status: PaySuitePaymentStatus.fromString(data['status']?.toString()),
      checkoutUrl: data['checkout_url']?.toString(),
      transactionId: txId,
      message: json['message']?.toString(),
      isSandbox: isSandbox,
    );
  }
}

class PaySuiteService {
  final http.Client _client;

  PaySuiteService({http.Client? client}) : _client = client ?? http.Client();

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

  /// Inicia um pedido via Cloud Function (server-side secrets).
  /// Debug-only sandbox when no server URL is configured; release fails closed.
  Future<PaySuitePaymentResponse> createPayment({
    required UserProfile user,
    required PremiumPlan plan,
    required CurrencyCode currency,
    String? paymentMethod, // 'mpesa', 'emola', 'credit_card'
  }) async {
    final pricing = plan.pricing[currency]!;
    final reference = generateReference(user.id);
    final description = 'SparkMatch Pro - ${plan.title} (${plan.durationMonths} Meses)';

    if (!PaymentServerConfig.isConfigured) {
      if (kReleaseMode) {
        throw Exception(
            'Pagamentos não configurados nesta build. Configure PAYMENT_FUNCTIONS_BASE_URL.');
      }
      debugPrint('PaySuite em modo Sandbox (debug). Gerando checkout simulado.');
      await Future.delayed(const Duration(milliseconds: 1200));
      return PaySuitePaymentResponse(
        id: 'SIM_${DateTime.now().millisecondsSinceEpoch}',
        amount: pricing.monthlyPrice,
        reference: reference,
        status: PaySuitePaymentStatus.pending,
        checkoutUrl: 'https://paysuite.tech/checkout/simulation_${DateTime.now().millisecondsSinceEpoch}',
        isSandbox: true,
      );
    }

    final response = await _client.post(
      PaymentServerConfig.createPaysuitePaymentUri(),
      headers: await _authHeaders(),
      body: jsonEncode({
        'amount': pricing.monthlyPrice,
        'currency': currency.name.toUpperCase(),
        'reference': reference,
        'description': description.length > 120 ? description.substring(0, 120) : description,
        'planId': plan.id,
        'durationMonths': plan.durationMonths,
        if (paymentMethod != null && paymentMethod.isNotEmpty) 'method': paymentMethod,
      }),
    );
    if (response.statusCode == 200 || response.statusCode == 201) {
      final Map<String, dynamic> json = jsonDecode(response.body);
      return PaySuitePaymentResponse.fromJson(json, isSandbox: false);
    }
    throw Exception('Falha ao criar pedido PaySuite (${response.statusCode}): ${response.body}');
  }

  /// Consulta o status via Cloud Function (or debug sandbox for SIM ids).
  Future<PaySuitePaymentResponse> checkPaymentStatus(String paymentId) async {
    if (!PaymentServerConfig.isConfigured || paymentId.startsWith('SIM_')) {
      await Future.delayed(const Duration(milliseconds: 800));
      return PaySuitePaymentResponse(
        id: paymentId,
        amount: 0.0,
        reference: 'SIM_REF',
        status: PaySuitePaymentStatus.paid,
        transactionId: 'TX_SIM_${DateTime.now().millisecondsSinceEpoch}',
        isSandbox: true,
      );
    }

    final response = await _client.get(
      PaymentServerConfig.paysuitePaymentStatusUri(paymentId),
      headers: await _authHeaders(),
    );
    if (response.statusCode == 200) {
      final Map<String, dynamic> json = jsonDecode(response.body);
      return PaySuitePaymentResponse.fromJson(json, isSandbox: false);
    }
    throw Exception('Falha ao consultar pagamento ($paymentId): ${response.statusCode}');
  }

  /// Monitoriza a transação até ser paga (`paid`) ou até o tempo limite (timeout) expirar
  Stream<PaySuitePaymentResponse> pollPaymentStatus(
    String paymentId, {
    Duration interval = const Duration(seconds: 3),
    Duration timeout = const Duration(minutes: 2),
  }) async* {
    final startTime = DateTime.now();

    while (DateTime.now().difference(startTime) < timeout) {
      try {
        final status = await checkPaymentStatus(paymentId);
        yield status;

        if (status.status == PaySuitePaymentStatus.paid ||
            status.status == PaySuitePaymentStatus.failed ||
            status.status == PaySuitePaymentStatus.cancelled) {
          return;
        }
      } catch (e) {
        debugPrint('⚠️ Erro ao verificar status durante polling: $e');
      }

      await Future.delayed(interval);
    }

    yield PaySuitePaymentResponse(
      id: paymentId,
      amount: 0.0,
      reference: '',
      status: PaySuitePaymentStatus.failed,
      message: 'Tempo limite excedido para a conclusão do pagamento.',
    );
  }
}

extension on String {
  String take(int n) => length <= n ? this : substring(0, n);
}
