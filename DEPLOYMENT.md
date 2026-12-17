# 🚀 SparkMatch — Production Deployment & Launch Guide

Comprehensive guide for deploying **"SparkMatch"** to **Firebase Hosting**, **Google Play Store (Android)**, and **Apple App Store (iOS)**.

---

## 1. 🔥 Firebase Provisioning & Deployment

### Initializing Firebase Project
```bash
# Install Firebase CLI globally
npm install -g firebase-tools

# Login and link project
firebase login
firebase init

# Deploy Firestore Security Rules, Storage Rules & Web Hosting
firebase deploy --only hosting,firestore:rules,storage
```

---

## 2. 🤖 Google Play Store (Android Release Pipeline)

### Step 2.1: Generate Production Keystore
```bash
keytool -genkey -v -keystore android/app/upload-keystore.jks \
  -storetype JKS -keyalg RSA -keysize 2048 -validity 10000 \
  -alias upload
```

### Step 2.2: Configure `android/key.properties`
Create `android/key.properties`:
```properties
storePassword=<YOUR_STORE_PASSWORD>
keyPassword=<YOUR_KEY_PASSWORD>
keyAlias=upload
storeFile=upload-keystore.jks
```

### Step 2.3: Build Android AppBundle (AAB) with ProGuard
```bash
flutter build appbundle --release
```
The output file `build/app/outputs/bundle/release/app-release.aab` is optimized with ProGuard code obfuscation and ready for Google Play Console upload.

---

## 3. 🍎 Apple App Store (iOS Release Pipeline)

### Step 3.1: Build iOS IPA Release
```bash
flutter build ipa --release
```

### Step 3.2: TestFlight Upload via Fastlane
Install Fastlane in `ios/`:
```bash
cd ios
fastlane init
fastlane beta
```

---

## 📋 4. App Store Privacy & Data Safety Compliance Checklist

### Google Play Data Safety (Dating Apps)
- [x] **Location Data:** Collected for proximity distance calculations (Precise/Approximate).
- [x] **User Photos:** Uploaded for profile display, stored in Firebase Storage (`users/{uid}/photos/`).
- [x] **Personal Info:** Name, age ($\ge 18$), relationship intentions.
- [x] **Financial Info:** Mobile Money (M-Pesa / e-Mola) phone numbers processed securely via C2B API.
- [x] **Account Deletion Link:** Provided in app settings (`SettingsScreen`) triggering a full Firestore data purge cascade.

### Apple App Privacy (App Store Connect)
- [x] **Data Linked to You:** User Contact Info, User Content (Photos), Identifiers.
- [x] **Account Deletion Requirement:** In-App account deletion button accessible in Settings.
- [x] **Content Moderation:** Mandatory Report & Block functionality (`ReportBlockDialog`) to comply with App Store Safety Guidelines for UGC (User-Generated Content).

---

## 5. 🔐 Server-Side Payments & Secrets (Phase 0 — REQUIRED before release)

Gateway keys must **never** ship in the client. They live in Firebase Secret
Manager and are used only by Cloud Functions (`functions/index.js`).

> ⚠️ **Rotate the old NetShop key immediately.** A live key was previously
> committed in `netshop_config.dart` and has been removed from the client,
> but it exists in git history / old APKs — treat it as compromised and
> issue a new one in the NetShop dashboard.

```bash
# Set secrets (values never committed)
firebase functions:secrets:set NETSHOP_API_KEY
firebase functions:secrets:set NETSHOP_WEBHOOK_SECRET
firebase functions:secrets:set PAYSUITE_API_KEY
firebase functions:secrets:set PAYSUITE_WEBHOOK_SECRET
firebase functions:secrets:set GOOGLE_VISION_API_KEY   # optional (photo SafeSearch)

# Optional wallet IDs per method (server env via .env / parameters)
# NETSHOP_WALLET_MPESA, NETSHOP_WALLET_EMOLA, NETSHOP_WALLET_MKESH, NETSHOP_WALLET_CARD

# Deploy functions + rules
cd functions && npm install && cd ..
firebase deploy --only functions,firestore:rules,storage
```

Then point the gateway dashboards' webhook URLs at the deployed functions
(`netshopWebhook`, `paysuiteWebhook`) and pass the functions base URL to
release builds:

```bash
flutter build appbundle --release \
  --dart-define=PAYMENT_FUNCTIONS_BASE_URL=https://<region>-da-match-cplp.cloudfunctions.net \
  --dart-define=FCM_VAPID_KEY=<web push key>  # web only
```

Without `PAYMENT_FUNCTIONS_BASE_URL`, release builds **fail closed**
(no simulated payments); debug builds use a clearly-flagged sandbox.

Entitlement is authoritative **server-side only**: webhooks (HMAC-verified,
fail-closed) write `subscriptionTier`/`premiumExpiresAt`; Firestore rules
forbid clients from changing those fields. Sandbox activation exists only
in debug builds.

---

## 6. 💰 Monetization policy (no universal trial)

- New users start **free** — there is no automatic 14-day Pro trial.
  Legacy `trial` accounts are grandfathered until their stored expiry.
- **Grace (first 24h):** higher free swipe allowance, no interstitials.
- **Triggered trial:** 48h of Pro granted once, on the user's first match.
- **Free tier:** Remote-Config-tuned daily swipes (default 15; grace 25),
  3 free messages/day, then rewarded-ad gates. Pro is ad-free.
- Tune everything via Remote Config keys in
  `lib/core/services/remote_config_service.dart` — no app update needed.

---

## 7. 📢 AdMob — test IDs until release (do NOT activate early)

The app ships with Google **test** ad unit IDs (in code defaults and
Remote Config defaults) on purpose: clicking real ads on your own devices
gets the AdMob account banned for invalid traffic.

At release only:
1. Create production AdMob app + units (banner/interstitial/rewarded/native).
2. Set Remote Config keys `admob_interstitial_id`, `admob_rewarded_id`,
   `admob_banner_id` to the production IDs.
3. Set the AndroidManifest `APPLICATION_ID` meta-data to the production
   AdMob app ID, enable mediation (Meta Audience Network etc.), publish
   `ads.txt`, and complete the UMP consent flow for EEA traffic.
4. Never click your own ads; use test devices declared in AdMob panel.

---

## 8. 🛒 Store billing (Play Billing / Apple IAP + RevenueCat)

Store-distributed builds must sell digital subscriptions through Play
Billing / Apple IAP. Intended wiring: RevenueCat
(`--dart-define=REVENUECAT_API_KEY=...`, see
`lib/core/services/subscription_service.dart` stub), with M-Pesa/e-Mola
kept for the web build. Move plan pricing to store products with
localized pricing; keep the 4-tier ladder defined in `premium_plan.dart`
as the product catalogue reference.

---

## 9. 🌍 Acquisition & landing

- WhatsApp/Facebook/TikTok/Google links should point at **`/get`**
  (static landing page, `web/landing/index.html`) which forwards `utm_*`
  params to the stores (Play `referrer=`) — first-touch attribution is
  captured by `AttributionService` and mirrored to Analytics properties
  `acquisition_source/medium/campaign`.
- Funnel events to watch: `sign_up_complete` → `profile_complete` →
  `first_swipe` → `first_match` → `first_message` → `paywall_view` →
  `purchase_complete`, plus `ad_shown`/`ad_no_fill` for AdMob yield.
- Localization coverage audit: `docs/LOCALIZATION_AUDIT.md` (re-run before
  buying traffic in a new language; target ≥98% key coverage).

---

## 10. 🍎 iOS notes

The `ios/` project is scaffolded (bundle ID `com.sparkmatch.app`, display
name SparkMatch) but **cannot be built on Windows**. Remaining steps:
1. Register the iOS app in Firebase Console (bundle `com.sparkmatch.app`),
   drop `GoogleService-Info.plist` into `ios/Runner/`, re-run
   `flutterfire configure`.
2. Enable Push Notifications (APNs key) + Sign in with Apple capabilities.
3. Build on a Mac or CI macOS runner (Codemagic / GitHub Actions) —
   `flutter build ipa --release`.
