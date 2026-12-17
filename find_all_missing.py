import re

content = open('build_clean_provider.py', encoding='utf-8').read()
called_keys = set(re.findall(r"get\('([a-zA-Z0-9_]+)'\)", content))
defined_keys = set(re.findall(r"'([a-zA-Z0-9_]+)':\s*\{\s*'en'", content))

missing = called_keys - defined_keys
print(f"Total called keys: {len(called_keys)}")
print(f"Total defined keys: {len(defined_keys)}")
print(f"Missing called keys ({len(missing)}):")
for k in sorted(missing):
    print(f"  - {k}")
