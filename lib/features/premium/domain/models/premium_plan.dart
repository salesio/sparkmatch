import 'package:equatable/equatable.dart';

enum CurrencyCode { mzn, zar, usd, eur, gbp, aoa, ngn, kes, brl }

class CurrencyPricing extends Equatable {
  final CurrencyCode currency;
  final String symbol;
  final double monthlyPrice;

  const CurrencyPricing({
    required this.currency,
    required this.symbol,
    required this.monthlyPrice,
  });

  String formatPrice() {
    switch (currency) {
      case CurrencyCode.mzn:
        return '${monthlyPrice.toStringAsFixed(0)} $symbol';
      case CurrencyCode.zar:
        return '$symbol${monthlyPrice.toStringAsFixed(0)}';
      case CurrencyCode.usd:
        return '$symbol${monthlyPrice.toStringAsFixed(2)}';
      case CurrencyCode.eur:
        return '$symbol${monthlyPrice.toStringAsFixed(2)}';
      case CurrencyCode.gbp:
        return '$symbol${monthlyPrice.toStringAsFixed(2)}';
      case CurrencyCode.aoa:
        return '${monthlyPrice.toStringAsFixed(0)} $symbol';
      case CurrencyCode.ngn:
        return '$symbol${monthlyPrice.toStringAsFixed(0)}';
      case CurrencyCode.kes:
        return '$symbol ${monthlyPrice.toStringAsFixed(0)}';
      case CurrencyCode.brl:
        return '$symbol ${monthlyPrice.toStringAsFixed(2)}';
    }
  }

  @override
  List<Object?> get props => [currency, symbol, monthlyPrice];
}

class PremiumPlan extends Equatable {
  final String id;
  final String title;
  final String subtitle;
  final Map<CurrencyCode, CurrencyPricing> pricing;
  final List<String> perks;
  final bool isPopular;
  final int durationMonths;

  const PremiumPlan({
    required this.id,
    required this.title,
    required this.subtitle,
    required this.pricing,
    required this.perks,
    this.isPopular = false,
    required this.durationMonths,
  });

  static CurrencyCode getCurrencyForCountry(String? country) {
    if (country == null) return CurrencyCode.usd;
    final c = country.toLowerCase();
    if (c.contains('south africa') || c.contains('áfrica do sul')) return CurrencyCode.zar;
    if (c.contains('mozambique') || c.contains('moçambique')) return CurrencyCode.mzn;
    if (c.contains('angola')) return CurrencyCode.aoa;
    if (c.contains('nigeria')) return CurrencyCode.ngn;
    if (c.contains('kenya') || c.contains('quénia')) return CurrencyCode.kes;
    if (c.contains('portugal') || c.contains('spain') || c.contains('france') || c.contains('germany') || c.contains('italy') || c.contains('europe')) return CurrencyCode.eur;
    if (c.contains('united kingdom') || c.contains('uk') || c.contains('reino unido') || c.contains('england') || c.contains('london')) return CurrencyCode.gbp;
    if (c.contains('brazil') || c.contains('brasil')) return CurrencyCode.brl;
    return CurrencyCode.usd;
  }

  static List<PremiumPlan> get availablePlans => [
        const PremiumPlan(
          id: 'tier_monthly',
          title: 'SparkMatch Pro 1 Mês 🥉',
          subtitle: 'Bronze Plan • 30 full days of SparkMatch Pro access',
          durationMonths: 1,
          isPopular: false,
          perks: [
            'Unlimited Daily Swipes ♾️',
            '5 Super Sparks / Likes daily ⭐',
            'Rewind last swipe anytime ↩️',
            'See who liked your profile 👀',
          ],
          pricing: {
            CurrencyCode.usd: CurrencyPricing(currency: CurrencyCode.usd, symbol: r'$', monthlyPrice: 2.99),
            CurrencyCode.zar: CurrencyPricing(currency: CurrencyCode.zar, symbol: 'R', monthlyPrice: 49),
            CurrencyCode.mzn: CurrencyPricing(currency: CurrencyCode.mzn, symbol: 'MZN', monthlyPrice: 150),
            CurrencyCode.eur: CurrencyPricing(currency: CurrencyCode.eur, symbol: '€', monthlyPrice: 2.75),
            CurrencyCode.gbp: CurrencyPricing(currency: CurrencyCode.gbp, symbol: '£', monthlyPrice: 2.49),
            CurrencyCode.aoa: CurrencyPricing(currency: CurrencyCode.aoa, symbol: 'Kz', monthlyPrice: 2500),
            CurrencyCode.ngn: CurrencyPricing(currency: CurrencyCode.ngn, symbol: '₦', monthlyPrice: 4000),
            CurrencyCode.kes: CurrencyPricing(currency: CurrencyCode.kes, symbol: 'KSh', monthlyPrice: 380),
            CurrencyCode.brl: CurrencyPricing(currency: CurrencyCode.brl, symbol: 'R\$', monthlyPrice: 15.00),
          },
        ),
        const PremiumPlan(
          id: 'tier_quarterly',
          title: 'SparkMatch Pro 3 Meses 🥈',
          subtitle: 'Silver Plan • Quarterly with special discount (Most Popular)',
          durationMonths: 3,
          isPopular: true,
          perks: [
            'Everything in Bronze Plan 🥉',
            'Quarterly Special Savings 💰',
            'Global Passport: Change city/country 🌍',
            '1 Free Profile Boost per month 🚀',
          ],
          pricing: {
            CurrencyCode.usd: CurrencyPricing(currency: CurrencyCode.usd, symbol: r'$', monthlyPrice: 6.99),
            CurrencyCode.zar: CurrencyPricing(currency: CurrencyCode.zar, symbol: 'R', monthlyPrice: 119),
            CurrencyCode.mzn: CurrencyPricing(currency: CurrencyCode.mzn, symbol: 'MZN', monthlyPrice: 350),
            CurrencyCode.eur: CurrencyPricing(currency: CurrencyCode.eur, symbol: '€', monthlyPrice: 6.50),
            CurrencyCode.gbp: CurrencyPricing(currency: CurrencyCode.gbp, symbol: '£', monthlyPrice: 5.99),
            CurrencyCode.aoa: CurrencyPricing(currency: CurrencyCode.aoa, symbol: 'Kz', monthlyPrice: 6000),
            CurrencyCode.ngn: CurrencyPricing(currency: CurrencyCode.ngn, symbol: '₦', monthlyPrice: 9500),
            CurrencyCode.kes: CurrencyPricing(currency: CurrencyCode.kes, symbol: 'KSh', monthlyPrice: 900),
            CurrencyCode.brl: CurrencyPricing(currency: CurrencyCode.brl, symbol: 'R\$', monthlyPrice: 35.00),
          },
        ),
        const PremiumPlan(
          id: 'tier_semiannual',
          title: 'SparkMatch Pro 6 Meses 🥇',
          subtitle: 'Gold Plan • Semi-annual with over 35% savings',
          durationMonths: 6,
          isPopular: false,
          perks: [
            'Everything in Silver Plan 🥈',
            'Save over 35% on subscription 🎯',
            'VIP Gold Badge on your Profile ⭐',
            'Priority direct customer support 📲',
          ],
          pricing: {
            CurrencyCode.usd: CurrencyPricing(currency: CurrencyCode.usd, symbol: r'$', monthlyPrice: 11.99),
            CurrencyCode.zar: CurrencyPricing(currency: CurrencyCode.zar, symbol: 'R', monthlyPrice: 199),
            CurrencyCode.mzn: CurrencyPricing(currency: CurrencyCode.mzn, symbol: 'MZN', monthlyPrice: 600),
            CurrencyCode.eur: CurrencyPricing(currency: CurrencyCode.eur, symbol: '€', monthlyPrice: 11.00),
            CurrencyCode.gbp: CurrencyPricing(currency: CurrencyCode.gbp, symbol: '£', monthlyPrice: 9.99),
            CurrencyCode.aoa: CurrencyPricing(currency: CurrencyCode.aoa, symbol: 'Kz', monthlyPrice: 10000),
            CurrencyCode.ngn: CurrencyPricing(currency: CurrencyCode.ngn, symbol: '₦', monthlyPrice: 16000),
            CurrencyCode.kes: CurrencyPricing(currency: CurrencyCode.kes, symbol: 'KSh', monthlyPrice: 1550),
            CurrencyCode.brl: CurrencyPricing(currency: CurrencyCode.brl, symbol: 'R\$', monthlyPrice: 60.00),
          },
        ),
        const PremiumPlan(
          id: 'tier_annual',
          title: 'SparkMatch Pro 12 Meses 💎',
          subtitle: 'Diamond VIP Plan • Annual with Maximum Discount',
          durationMonths: 12,
          isPopular: false,
          perks: [
            'Everything in previous plans 🥇',
            'Massive 50% Annual Discount 💎',
            'Permanent Global VIP Spotlight 🚀',
            'Early access to new features 🌟',
          ],
          pricing: {
            CurrencyCode.usd: CurrencyPricing(currency: CurrencyCode.usd, symbol: r'$', monthlyPrice: 19.99),
            CurrencyCode.zar: CurrencyPricing(currency: CurrencyCode.zar, symbol: 'R', monthlyPrice: 349),
            CurrencyCode.mzn: CurrencyPricing(currency: CurrencyCode.mzn, symbol: 'MZN', monthlyPrice: 1000),
            CurrencyCode.eur: CurrencyPricing(currency: CurrencyCode.eur, symbol: '€', monthlyPrice: 18.50),
            CurrencyCode.gbp: CurrencyPricing(currency: CurrencyCode.gbp, symbol: '£', monthlyPrice: 16.99),
            CurrencyCode.aoa: CurrencyPricing(currency: CurrencyCode.aoa, symbol: 'Kz', monthlyPrice: 17000),
            CurrencyCode.ngn: CurrencyPricing(currency: CurrencyCode.ngn, symbol: '₦', monthlyPrice: 27000),
            CurrencyCode.kes: CurrencyPricing(currency: CurrencyCode.kes, symbol: 'KSh', monthlyPrice: 2600),
            CurrencyCode.brl: CurrencyPricing(currency: CurrencyCode.brl, symbol: 'R\$', monthlyPrice: 100.00),
          },
        ),
      ];

  @override
  List<Object?> get props => [id, title, subtitle, pricing, perks, isPopular, durationMonths];
}
