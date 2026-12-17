import re

def check_file(path):
    print(f"=== Checking {path} ===")
    lines = open(path, 'r', encoding='utf-8').readlines()
    for i, line in enumerate(lines):
        # check for literal strings in Text('...'), hintText: '...', labelText: '...', SnackBar(content: Text('...'))
        matches = re.findall(r"(?:Text|hintText|labelText|title|subtitle|helperText|SnackBar\([^)]*content:\s*Text)\(\s*['\"]([^'\"]+)['\"]", line)
        for m in matches:
            # ignore single emojis, key strings like /discovery, etc.
            if len(m) > 3 and not m.startswith('/') and not m.startswith('assets/') and not m.startswith('http'):
                print(f"Line {i+1}: {m}")

check_file('lib/features/profile/presentation/screens/profile_stepper_screen.dart')
check_file('lib/features/auth/presentation/screens/signin_screen.dart')
check_file('lib/features/auth/presentation/screens/auth_screen.dart')
