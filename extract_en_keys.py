import re

with open('lib/core/localization/app_language_provider.dart', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract English keys
en_match = re.search(r"'en':\s*\{(.*?)\n\s*\},", content, re.DOTALL)
if en_match:
    lines = en_match.group(1).strip().split('\n')
    en_dict = {}
    for l in lines:
        m = re.search(r"'([a-zA-Z0-9_]+)':\s*'(.*)',?", l)
        if m:
            en_dict[m.group(1)] = m.group(2)
    print(f"Total English Keys in app_language_provider: {len(en_dict)}")
    for k, v in en_dict.items():
        print(f"'{k}': '{v}'")
