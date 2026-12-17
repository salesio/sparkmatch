# -*- coding: utf-8 -*-
with open('lib/core/localization/app_language_provider.dart', 'r', encoding='utf-8') as f:
    lines = f.readlines()

errors = 0
for idx, line in enumerate(lines, 1):
    # Check if a line has unmatched single quotes (ignoring escaped quotes)
    stripped = line.replace("\\'", "")
    if stripped.count("'") % 2 != 0:
        print(f"Unmatched quote at line {idx}: {line.strip()}")
        errors += 1

if errors == 0:
    print("ALL lines have balanced quotes! 0 syntax issues.")
else:
    print(f"Total lines with issues: {errors}")
