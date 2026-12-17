# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('lib/core/localization/app_language_provider.dart', 'r', encoding='utf-8') as f:
    content = f.read()

# Let's standardize all double quoted strings in map to single quotes with escaped \'
import re
def repl_double(m):
    key = m.group(1)
    val = m.group(2)
    val_clean = val.replace("'", "\\'")
    return f"'{key}': '{val_clean}',"

content = re.sub(r"'([a-zA-Z0-9_]+)':\s*\"([^\"]*)\",", repl_double, content)

with open('lib/core/localization/app_language_provider.dart', 'w', encoding='utf-8') as f:
    f.write(content)

print("Standardized all strings to single quotes in app_language_provider.dart!")
