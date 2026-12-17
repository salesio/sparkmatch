# -*- coding: utf-8 -*-
import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open('lib/core/localization/app_language_provider.dart', 'r', encoding='utf-8') as f:
    text = f.read()

bad_keys = []
for line in text.splitlines():
    m = re.match(r"^\s*'([a-zA-Z0-9_]+)':\s*'(.*)',?$", line)
    if m:
        k, v = m.group(1), m.group(2)
        if v.endswith("',") or v.endswith("',") or v.endswith(",'") or v.endswith("',") or v.endswith("'") or '\\n' in v:
            bad_keys.append((k, v))

print(f"Total potentially malformed values: {len(bad_keys)}")
for k, v in bad_keys[:40]:
    print(f"  {k}: {repr(v)}")
