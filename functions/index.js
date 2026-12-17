/**
 * SparkMatch Cloud Functions (Gen 2).
 *
 * Secrets (Firebase Secret Manager — never in client code):
 *   NETSHOP_API_KEY, NETSHOP_WEBHOOK_SECRET,
 *   NETSHOP_WALLET_MPESA / NETSHOP_WALLET_EMOLA / NETSHOP_WALLET_MKESH / NETSHOP_WALLET_CARD
 *   PAYSUITE_API_KEY, PAYSUITE_WEBHOOK_SECRET
 *   GOOGLE_VISION_API_KEY (optional — photo SafeSearch; without it photos
 *                            stay `pending_review`)
 *
 * Deploy:  firebase deploy --only functions
 * Local:   firebase emulators:start --only functions  (+ .secret.local)
 */
const { onRequest, onCall, HttpsError } = require('firebase-functions/v2/https');
const { defineSecret } = require('firebase-functions/params');
const admin = require('firebase-admin');

if (!admin.apps.length) {
  admin.initializeApp();
}
const db = admin.firestore();

const netshopApiKey = defineSecret('NETSHOP_API_KEY');
const netshopWebhookSecret = defineSecret('NETSHOP_WEBHOOK_SECRET');
const paysuiteApiKey = defineSecret('PAYSUITE_API_KEY');
const paysuiteWebhookSecret = defineSecret('PAYSUITE_WEBHOOK_SECRET');
const googleVisionApiKey = defineSecret('GOOGLE_VISION_API_KEY');

const { handleNetshopWebhook } = require('./netshop_webhook');
const { handlePaySuiteWebhook } = require('./paysuite_webhook');

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

async function requireUid(req) {
  const header = req.headers.authorization || '';
  const match = header.match(/^Bearer (.+)$/);
  if (!match) throw new HttpsError('unauthenticated', 'Missing bearer token');
  const decoded = await admin.auth().verifyIdToken(match[1]);
  return decoded.uid;
}

function secretsToEnv() {
  // Webhook handlers read process.env at request time (fail-closed when unset).
  try { process.env.NETSHOP_WEBHOOK_SECRET = netshopWebhookSecret.value(); } catch (_) {}
  try { process.env.PAYSUITE_WEBHOOK_SECRET = paysuiteWebhookSecret.value(); } catch (_) {}
}

async function gatewayFetch(url, { method = 'GET', apiKey, walletId, body } = {}) {
  const res = await fetch(url, {
    method,
    headers: {
      Authorization: `Bearer ${apiKey}`,
      'Content-Type': 'application/json',
      Accept: 'application/json',
      ...(walletId ? { 'X-Wallet-ID': walletId } : {}),
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  let json = {};
  try { json = JSON.parse(text); } catch (_) {}
  return { status: res.status, json };
}

// ---------------------------------------------------------------------------
// Webhooks (entitlement truth — activated ONLY here, server-side)
// ---------------------------------------------------------------------------

exports.netshopWebhook = onRequest(
  { secrets: [netshopWebhookSecret] },
  (req, res) => { secretsToEnv(); return handleNetshopWebhook(req, res); },
);

exports.paysuiteWebhook = onRequest(
  { secrets: [paysuiteWebhookSecret] },
  (req, res) => { secretsToEnv(); return handlePaySuiteWebhook(req, res); },
);

// ---------------------------------------------------------------------------
// Charge creation (authenticated; gateway keys never reach the client)
// ---------------------------------------------------------------------------

function walletFor(method) {
  const map = {
    mpesa: process.env.NETSHOP_WALLET_MPESA,
    emola: process.env.NETSHOP_WALLET_EMOLA,
    mkesh: process.env.NETSHOP_WALLET_MKESH,
    card: process.env.NETSHOP_WALLET_CARD,
  };
  return map[method] || '';
}

exports.netshopCreateCharge = onRequest(
  { secrets: [netshopApiKey] },
  async (req, res) => {
    try {
      if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
      const uid = await requireUid(req);
      const { amount, currency, method, msisdn, reference, planId, durationMonths } = req.body || {};
      if (!amount || !method || !reference) {
        return res.status(400).json({ error: 'amount, method and reference are required' });
      }
      const { status, json } = await gatewayFetch('https://www.netshop.co.mz/api/v1/charges', {
        method: 'POST',
        apiKey: netshopApiKey.value(),
        walletId: walletFor(method),
        body: {
          amount,
          currency: currency || 'MZN',
          method,
          ...(method !== 'card' && msisdn ? { msisdn } : {}),
          reference,
          return_url: 'https://sparkmatch.app/payment/return',
          metadata: { userId: uid, planId: planId || 'tier_monthly', durationMonths: durationMonths || 1 },
        },
      });
      if (status !== 200 && status !== 201) {
        return res.status(status || 502).json({ error: 'gateway error', detail: json });
      }
      const chargeId = (json.id || '').toString();
      await db.collection('payments').doc(chargeId).set({
        chargeId,
        reference,
        gateway: 'netshop',
        userId: uid,
        planId: planId || 'tier_monthly',
        durationMonths: durationMonths || 1,
        amount,
        currency: (currency || 'MZN').toUpperCase(),
        method,
        status: 'pending',
        createdAt: admin.firestore.FieldValue.serverTimestamp(),
      }, { merge: true });
      return res.status(201).json({ charge: json });
    } catch (e) {
      console.error('netshopCreateCharge failed:', e);
      return res.status(e.httpError?.statusCode || 500).json({ error: e.message || 'internal' });
    }
  },
);

exports.netshopChargeStatus = onRequest(
  { secrets: [netshopApiKey] },
  async (req, res) => {
    try {
      const uid = await requireUid(req);
      const chargeId = (req.params && req.params[0]) || req.path.split('/').pop();
      // Webhook-confirmed first.
      const paySnap = await db.collection('payments').doc(chargeId).get();
      if (paySnap.exists && paySnap.data()?.status === 'paid' && paySnap.data()?.userId === uid) {
        return res.json({ charge: { id: chargeId, status: 'paid', amount: paySnap.data().amount || 0, method: paySnap.data().method || 'mpesa' } });
      }
      const { status, json } = await gatewayFetch(
        `https://www.netshop.co.mz/api/v1/charges/${encodeURIComponent(chargeId)}`,
        { apiKey: netshopApiKey.value(), walletId: walletFor('mpesa') },
      );
      if (status !== 200) return res.status(status || 502).json({ error: 'gateway error', detail: json });
      return res.json({ charge: json });
    } catch (e) {
      console.error('netshopChargeStatus failed:', e);
      return res.status(e.httpError?.statusCode || 500).json({ error: e.message || 'internal' });
    }
  },
);

exports.paysuiteCreatePayment = onRequest(
  { secrets: [paysuiteApiKey] },
  async (req, res) => {
    try {
      if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
      const uid = await requireUid(req);
      const { amount, currency, reference, description, planId, durationMonths, method } = req.body || {};
      if (!amount || !reference) {
        return res.status(400).json({ error: 'amount and reference are required' });
      }
      const { status, json } = await gatewayFetch('https://paysuite.tech/api/v1/payments', {
        method: 'POST',
        apiKey: paysuiteApiKey.value(),
        body: {
          amount: String(amount),
          currency,
          reference,
          description: description || 'SparkMatch Pro',
          return_url: 'https://sparkmatch.app/payment/success',
          webhook_url: 'https://sparkmatch.app/api/webhooks/paysuite',
          ...(method ? { method } : {}),
          metadata: { userId: uid, planId: planId || 'tier_monthly', durationMonths: durationMonths || 1 },
        },
      });
      if (status !== 200 && status !== 201) {
        return res.status(status || 502).json({ error: 'gateway error', detail: json });
      }
      const data = json.data && typeof json.data === 'object' ? json.data : json;
      const paymentId = (data.id || data.payment_id || '').toString();
      await db.collection('payments').doc(paymentId).set({
        chargeId: paymentId,
        paymentId,
        reference,
        gateway: 'paysuite',
        userId: uid,
        planId: planId || 'tier_monthly',
        durationMonths: durationMonths || 1,
        amount,
        currency: (currency || 'MZN').toUpperCase(),
        method: method || 'card',
        status: 'pending',
        createdAt: admin.firestore.FieldValue.serverTimestamp(),
      }, { merge: true });
      return res.status(201).json(json);
    } catch (e) {
      console.error('paysuiteCreatePayment failed:', e);
      return res.status(e.httpError?.statusCode || 500).json({ error: e.message || 'internal' });
    }
  },
);

exports.paysuitePaymentStatus = onRequest(
  { secrets: [paysuiteApiKey] },
  async (req, res) => {
    try {
      const uid = await requireUid(req);
      const paymentId = (req.params && req.params[0]) || req.path.split('/').pop();
      const paySnap = await db.collection('payments').doc(paymentId).get();
      if (paySnap.exists && paySnap.data()?.status === 'paid' && paySnap.data()?.userId === uid) {
        return res.json({ data: { id: paymentId, status: 'paid', amount: paySnap.data().amount || 0 } });
      }
      const { status, json } = await gatewayFetch(
        `https://paysuite.tech/api/v1/payments/${encodeURIComponent(paymentId)}`,
        { apiKey: paysuiteApiKey.value() },
      );
      if (status !== 200) return res.status(status || 502).json({ error: 'gateway error', detail: json });
      return res.json(json);
    } catch (e) {
      console.error('paysuitePaymentStatus failed:', e);
      return res.status(e.httpError?.statusCode || 500).json({ error: e.message || 'internal' });
    }
  },
);

// ---------------------------------------------------------------------------
// Photo moderation (callable; SafeSearch when GOOGLE_VISION_API_KEY is set)
// ---------------------------------------------------------------------------

exports.moderatePhoto = onCall(
  { secrets: [googleVisionApiKey] },
  async (request) => {
    if (!request.auth) throw new HttpsError('unauthenticated', 'Sign-in required');
    const { userId, photoUrl, storagePath } = request.data || {};
    if (!userId || request.auth.uid !== userId) {
      throw new HttpsError('permission-denied', 'userId mismatch');
    }
    let status = 'pending_review';
    let reason = 'vision-not-configured';
    try {
      const apiKey = googleVisionApiKey.value();
      if (apiKey && storagePath) {
        const bucket = admin.storage().bucket();
        const gcsUri = `gs://${bucket.name}/${storagePath}`;
        const res = await fetch(
          `https://vision.googleapis.com/v1/images:annotate?key=${encodeURIComponent(apiKey)}`,
          {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              requests: [{
                image: { gcsUri },
                features: [{ type: 'SAFE_SEARCH_DETECTION' }],
              }],
            }),
          },
        );
        const json = await res.json();
        const safe = json?.responses?.[0]?.safeSearchAnnotation || {};
        const bad = ['adult', 'racy', 'violence', 'medical'];
        const flagged = bad.filter((k) => ['LIKELY', 'VERY_LIKELY'].includes(safe[k] || ''));
        if (flagged.length > 0) {
          status = 'rejected';
          reason = flagged.join(',');
        } else {
          status = 'approved';
          reason = 'safesearch-clean';
        }
      }
    } catch (e) {
      console.error('moderatePhoto vision check failed:', e);
      reason = 'vision-error-pending-review';
    }
    await db.collection('users').doc(userId).collection('photoModerations').add({
      photoUrl: photoUrl || '',
      storagePath: storagePath || '',
      status,
      reason,
      createdAt: admin.firestore.FieldValue.serverTimestamp(),
    });
    return { status, reason };
  },
);
