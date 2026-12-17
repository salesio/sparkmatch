# -*- coding: utf-8 -*-
import os, sys
sys.stdout.reconfigure(encoding='utf-8')

for root, dirs, files in os.walk('lib'):
    for f in files:
        if f.endswith('.dart'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8') as fh:
                c = fh.read()
                if 'Connecting...' in c or 'Ignite Genuine Sparks' in c or 'appTagline' in c or 'Looking for profiles' in c:
                    print(f"Found in: {p}")
                    for i, line in enumerate(c.splitlines(), 1):
                        if any(k in line for k in ['Connecting', 'appTagline', 'Ignite', 'Looking for profiles', 'loading_profiles', 'Pulsing', 'Pulse']):
                            print(f"  Line {i}: {line.strip()}")
