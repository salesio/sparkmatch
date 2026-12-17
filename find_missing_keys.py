# -*- coding: utf-8 -*-
import os, re, sys

sys.stdout.reconfigure(encoding='utf-8')

dart_keys = set()
for root, _, files in os.walk('lib'):
    for f in files:
        if f.endswith('.dart'):
            with open(os.path.join(root, f), 'r', encoding='utf-8') as file:
                content = file.read()
                matches = re.findall(r"tr\.get\(\s*['\"]([a-zA-Z0-9_]+)['\"]\s*\)", content)
                dart_keys.update(matches)

# Also check for localizeCountry calls
with open('lib/core/localization/app_language_provider.dart', 'r', encoding='utf-8') as f:
    prov = f.read()

country_keys_in_prov = set(re.findall(r"get\(\s*['\"](country_[a-zA-Z0-9_]+)['\"]\s*\)", prov))
dart_keys.update(country_keys_in_prov)

from update_all_localizations import data, domain_keys
all_known_keys = set(domain_keys.keys())
for lang in data:
    all_known_keys.update(data[lang].keys())

missing = sorted(list(dart_keys - all_known_keys))
print(f"Total keys extracted: {len(dart_keys)}")
print(f"Missing keys count: {len(missing)}")
print("Missing keys:")
for k in missing:
    print(f"  '{k}'")
