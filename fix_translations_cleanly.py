# -*- coding: utf-8 -*-
import os, sys, re

def sanitize_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    new_lines = []
    for line in lines:
        # Match dictionary lines:  'key': 'value',
        m = re.match(r'^(\s*\'[a-zA-Z0-9_]+\':\s*\')(.*)(\',\s*)$', line)
        if m:
            prefix, val, suffix = m.groups()
            # Replace physical newlines if any
            val = val.replace('\n', '\\n').replace('\r', '')
            # Cleanly unescape and re-escape single quotes
            val_clean = val.replace("\\'", "'").replace("'", "\\'")
            new_lines.append(f'{prefix}{val_clean}{suffix}\n')
        else:
            # Also check country maps: 'en': 'val',
            m2 = re.match(r'^(\s*\'[a-z]{2}\':\s*\')(.*)(\',\s*)$', line)
            if m2:
                prefix, val, suffix = m2.groups()
                val = val.replace('\n', '\\n').replace('\r', '')
                val_clean = val.replace("\\'", "'").replace("'", "\\'")
                new_lines.append(f'{prefix}{val_clean}{suffix}\n')
            else:
                new_lines.append(line)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)

    print(f'Successfully sanitized quotes in {filepath}')

sanitize_file('lib/core/localization/app_language_provider.dart')
sanitize_file('build_full_translations.py')
