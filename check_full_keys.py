import re

code = open('build_full_translations.py', 'r', encoding='utf-8').read()

# Match each language dictionary inside _localizedValues
langs = ['en', 'pt', 'fr', 'es', 'zu', 'xh', 'af', 'sn', 'sw', 'zh']
for lang in langs:
    pos = code.find(f"'{lang}': {{")
    if pos != -1:
        # Find closing brace
        # Count braces
        start = pos + len(lang) + 4
        brace_count = 1
        end = start
        while end < len(code) and brace_count > 0:
            if code[end] == '{':
                brace_count += 1
            elif code[end] == '}':
                brace_count -= 1
            end += 1
        block = code[start:end-1]
        keys = re.findall(r"'([a-zA-Z0-9_]+)':\s*(?:'|\")", block)
        print(f"Language {lang}: {len(keys)} keys found")
