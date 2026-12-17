import os, re, sys

sys.stdout.reconfigure(encoding='utf-8')

# Find hardcoded string literals inside Text(), SnackBar(), labelText, hintText, title
text_pattern = re.compile(r"""(?:Text\(\s*|labelText:\s*|hintText:\s*|title:\s*Text\(\s*|subtitle:\s*Text\(\s*|content:\s*Text\(\s*)['"]([^'"]{3,})['"]""")

files_to_check = []
for root, dirs, files in os.walk('lib'):
    for file in files:
        if file.endswith('.dart') and file != 'app_language_provider.dart':
            files_to_check.append(os.path.join(root, file))

results = []
for path in files_to_check:
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for idx, line in enumerate(lines):
        if line.strip().startswith('//'): continue
        matches = text_pattern.findall(line)
        for m in matches:
            # Skip if it's already tr.get or contains tr. or is a date format or asset path or URL
            if 'tr.' in line or 'tr.get' in line or m.startswith('assets/') or m.startswith('http') or m.startswith('/') or m.isdigit() or len(m) < 3:
                continue
            # Also ignore purely punctuation / numbers / technical keys
            if re.match(r'^[0-9\s.,:%!+\-_/\\#@]+$', m):
                continue
            results.append((path, idx + 1, m, line.strip()))

print(f"Found {len(results)} potential raw UI strings across {len(files_to_check)} dart files:")
for r in results[:40]:
    print(f"{r[0]}:{r[1]} -> [{r[2]}]")
