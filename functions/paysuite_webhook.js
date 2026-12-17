/**
 * PaySuite Webhook Handler para Firebase Cloud Functions / Node.js Express
 * 
 * Este endpoint recebe as notificações oficiais da PaySuite em tempo real (ex: payment.success)
 * valida a assinatura HMAC-SHA256 enviada no cabeçalho `X-Signature` e ativa
 * o Modo Pro do utilizador instantaneamente no Firestore.
 */

const crypto = require('crypto');
const admin = require('firebase-admin');

// Inicialize o Firebase Admin se ainda não estiver inicializado
if (!admin.apps.length) {
  admin.initializeApp();
}
const db = admin.firestore();

function paysuiteWebhookSecret() { return process.env.PAYSUITE_WEBHOOK_SECRET || ''; }

/**
 * Handler do Webhook Express / Firebase HTTP Function
 */
async function handlePaySuiteWebhook(req, res) {
  try {
    const signature = req.headers['x-signature'];
    const payload = JSON.stringify(req.body);

    // 1. FAIL CLOSED: sem secret configurado, rejeita. Nunca processa sem HMAC.
    const secret = paysuiteWebhookSecret();
    if (!secret) {
      console.error('PAYSUITE_WEBHOOK_SECRET não configurado — a rejeitar webhook.');
      return res.status(500).json({ status: 'error', message: 'Webhook secret not configured' });
    }
    const calculated = 'sha256=' + crypto.createHmac('sha256', secret).update(payload).digest('hex');
    const provided = signature ? String(signature) : '';
    const a = Buffer.from(calculated);
    const b = Buffer.from(provided);
    if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) {
      console.warn('⚠️ Assinatura de Webhook inválida!');
      return res.status(401).json({ status: 'error', message: 'Assinatura inválida' });
    }

    const event = req.body.event; // 'payment.success' | 'payment.failed'
    const data = req.body.data;

    console.log(`🔔 Evento PaySuite recebido: ${event}`, data);

    if (event === 'payment.success') {
      const paymentId = data.id;
      const reference = data.reference; // ex: DM_usr123_1720000000

      // Procurar pagamento registado no Firestore
      const paymentDoc = await db.collection('payments').doc(paymentId).get();
      
      let userId = null;
      let durationMonths = 1;
      let planId = 'tier_monthly';

      if (paymentDoc.exists) {
        const paymentData = paymentDoc.data();
        userId = paymentData.userId;
        durationMonths = paymentData.durationMonths || 1;
        planId = paymentData.planId || 'tier_monthly';
      } else if (reference && reference.startsWith('DM_')) {
        // Fallback: extrair do prefixo ou buscar na coleção de usuários
        console.log(`Pagamento ${paymentId} recebido diretamente via Webhook com ref: ${reference}`);
      }

      if (userId) {
        const userRef = db.collection('users').doc(userId);
        const userSnap = await userRef.get();
        const userData = userSnap.data() || {};

        const now = new Date();
        let currentExpiry = now;
        if (userData.premiumExpiresAt) {
          const expDate = userData.premiumExpiresAt.toDate ? userData.premiumExpiresAt.toDate() : new Date(userData.premiumExpiresAt);
          if (expDate > now) {
            currentExpiry = expDate;
          }
        }

        // Adicionar dias correspondentes (ex: 30 dias * meses do plano)
        const newExpiry = new Date(currentExpiry.getTime() + durationMonths * 30 * 24 * 60 * 60 * 1000);

        // Atualizar utilizador para Pro Ativo
        await userRef.set({
          subscriptionTier: planId,
          isProActive: true,
          premiumExpiresAt: admin.firestore.Timestamp.fromDate(newExpiry),
          updatedAt: admin.firestore.FieldValue.serverTimestamp(),
        }, { merge: true });

        // Atualizar status do pagamento
        await db.collection('payments').doc(paymentId).set({
          status: 'paid',
          paidAt: admin.firestore.FieldValue.serverTimestamp(),
          webhookProcessed: true,
        }, { merge: true });

        console.log(`✅ Modo Pro ativado com sucesso para o utilizador ${userId} até ${newExpiry.toISOString()}`);
      }
    }

    return res.status(200).json({ status: 'success', message: 'Webhook processado com sucesso' });
  } catch (error) {
    console.error('❌ Erro ao processar webhook PaySuite:', error);
    return res.status(500).json({ status: 'error', message: error.message });
  }
}

module.exports = { handlePaySuiteWebhook };
