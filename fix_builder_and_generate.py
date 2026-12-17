# -*- coding: utf-8 -*-
import re

with open('build_full_translations.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace any broken multiline notif_empty_desc with one-line escaped \\n
for match in re.findall(r"'notif_empty_desc':\s*'([^']*\n[^']*)'", content):
    replacement = match.replace('\n', '\\n').replace('\r', '')
    content = content.replace(f"'notif_empty_desc': '{match}'", f"'notif_empty_desc': '{replacement}'")

# Also check any other string with literal newline
for match in re.findall(r"(\s*'[a-zA-Z0-9_]+':\s*')([^']*\n[^']*)(')", content):
    prefix, body, suffix = match
    body_clean = body.replace('\n', '\\n').replace('\r', '')
    content = content.replace(f"{prefix}{body}{suffix}", f"{prefix}{body_clean}{suffix}")

with open('build_full_translations.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed build_full_translations.py successfully!")
