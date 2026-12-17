import re, os, sys
sys.stdout.reconfigure(encoding='utf-8')

def scan_dart_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all string literals passed to Text(...), hintText: '...', labelText: '...', helperText: '...', title: Text('...'), etc.
    # Also find all single/double quote strings longer than 4 chars not in tr.get, not import, not asset/url/key
    results = []
    lines = content.splitlines()
    for idx, line in enumerate(lines):
        line_num = idx + 1
        trimmed = line.strip()
        if trimmed.startswith('//') or trimmed.startswith('import ') or trimmed.startswith('export '):
            continue
        
        # Check for Text('literal'), hintText: 'literal', labelText: 'literal'
        for m in re.finditer(r"""(?:Text\(\s*|hintText:\s*|labelText:\s*|helperText:\s*)['"]([^'"$]+)['"]""", line):
            val = m.group(1).strip()
            if len(val) >= 4 and not val.startswith('assets/') and not val.startswith('http') and not val.startswith('/') and not val.endswith('.png') and not val.endswith('.jpg'):
                results.append((line_num, val))
    return results

for root, _, files in os.walk('lib'):
    for file in files:
        if file.endswith('.dart') and not file.endswith('.g.dart'):
            fpath = os.path.join(root, file)
            res = scan_dart_file(fpath)
            if res:
                print(f"\n--- {fpath} ---")
                for l_num, text in res:
                    print(f"  Line {l_num}: {text}")
