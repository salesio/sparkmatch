# Localization audit (app_language_provider.dart)

English reference keys: **444**. Missing keys fall back to English at runtime (`AppTranslations.get`), so gaps degrade UX rather than crash — but untranslated paywall/onboarding strings measurably hurt conversion in that market.

| Language | Keys | Missing vs EN | Coverage |
|---|---|---|---|
| en | 444 | 0 | 100.0% |
| pt | 444 | 0 | 100.0% |
| fr | 443 | 1 | 99.8% |
| es | 443 | 1 | 99.8% |
| zu | 443 | 1 | 99.8% |
| xh | 443 | 1 | 99.8% |
| af | 443 | 1 | 99.8% |
| sn | 443 | 1 | 99.8% |
| sw | 443 | 1 | 99.8% |
| zh | 443 | 1 | 99.8% |

## fr — first missing keys

- `grace_mode_banner`

## es — first missing keys

- `grace_mode_banner`

## zu — first missing keys

- `grace_mode_banner`

## xh — first missing keys

- `grace_mode_banner`

## af — first missing keys

- `grace_mode_banner`

## sn — first missing keys

- `grace_mode_banner`

## sw — first missing keys

- `grace_mode_banner`

## zh — first missing keys

- `grace_mode_banner`

## New keys added in monetization rework

- `grace_mode_banner` — present in EN/PT; other languages fall back to EN until translated.
- `trial_mode_banner` — reworded EN/PT for the triggered first-match trial; other languages keep prior wording (still accurate).

## Recommendation before each expansion wave

1. Translate 100% of paywall, onboarding, auth and AdGate strings for the wave language first.
2. Machine-translate + native review for long-tail strings; keep emoji/brand names untouched.
3. Re-run this audit; target ≥98% coverage before buying paid traffic in that market.
