/**
 * NetShop Moçambique Webhook Handler para Firebase Cloud Functions / Node.js Express
 * 
 * Este endpoint recebe as notificações oficiais da NetShop Gateway em tempo real (`charge.paid`)
 * valida a assinatura HMAC-SHA256 do cabeçalho `X-NetShop-Signature` e ativa
 * o Modo Pro do utilizador instantaneamente no Firestore.
 */

const crypto = require('crypto');
const admin = require('firebase-admin');

if (!admin.apps.length) {
  admin.initializeApp();
}
const db = admin.firestore();

function netshopWebhookSecret() { return process.env.NETSHOP_WEBHOOK_SECRET || ''; }

async function handleNetshopWebhook(req, res) {
  try {
    const signature = req.headers['x-netshop-signature'];
    const payload = JSON.stringify(req.body);

    // 1. FAIL CLOSED: sem secret configurado, rejeita. Nunca processa sem HMAC.
    const secret = netshopWebhookSecret();
    if (!secret) {
      console.error('NETSHOP_WEBHOOK_SECRET não configurado — a rejeitar webhook.');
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

    const event = req.body.event; // 'charge.paid' | 'charge.failed' | 'charge.pending'
    const data = req.body.data || req.body;

    console.log(`🔔 Evento NetShop recebido: ${event}`, data);

    if (event === 'charge.paid' || data.status === 'paid') {
      const chargeId = data.id;
      const reference = data.reference;

      // Procurar pagamento registado no Firestore
      const paymentDoc = await db.collection('payments').doc(chargeId).get();
      
      let userId = null;
      let durationMonths = 1;
      let planId = 'tier_monthly';

      if (paymentDoc.exists) {
        const paymentData = paymentDoc.data();
        userId = paymentData.userId;
        durationMonths = paymentData.durationMonths || 1;
        planId = paymentData.planId || 'tier_monthly';
      } else if (data.metadata && data.metadata.userId) {
        userId = data.metadata.userId;
        durationMonths = data.metadata.durationMonths || 1;
        planId = data.metadata.planId || 'tier_monthly';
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

        const newExpiry = new Date(currentExpiry.getTime() + durationMonths * 30 * 24 * 60 * 60 * 1000);

        // Atualizar utilizador para Pro Ativo
        await userRef.set({
          subscriptionTier: planId,
          isProActive: true,
          premiumExpiresAt: admin.firestore.Timestamp.fromDate(newExpiry),
          updatedAt: admin.firestore.FieldValue.serverTimestamp(),
        }, { merge: true });

        // Atualizar status do pagamento
        await db.collection('payments').doc(chargeId).set({
          status: 'paid',
          gateway: 'netshop',
          paidAt: admin.firestore.FieldValue.serverTimestamp(),
          webhookProcessed: true,
        }, { merge: true });

        console.log(`✅ Modo Pro ativado via NetShop para o utilizador ${userId} até ${newExpiry.toISOString()}`);
      }
    }

    return res.status(200).json({ status: 'success', message: 'Webhook NetShop processado com sucesso' });
  } catch (error) {
    console.error('❌ Erro ao processar webhook NetShop:', error);
    return res.status(500).json({ status: 'error', message: error.message });
  }
}

module.exports = { handleNetshopWebhook };
