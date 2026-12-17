import os, re, sys

sys.stdout.reconfigure(encoding='utf-8')

patterns = [
    r"'(A procurar[^']*)'",
    r"'(Conversa[^']*)'",
    r"'(Nenhum[^']*)'",
    r"'(Guardar[^']*)'",
    r"'(Definições[^']*)'",
    r"'(Gostam de Ti[^']*)'",
    r"'(Sobre Mim[^']*)'",
    r"'(O que procuro[^']*)'",
    r"'(Procura:[^']*)'",
    r"'(Teclas:[^']*)'",
    r"'(Terminar Sessão[^']*)'",
    r"'(Eliminar Conta[^']*)'",
    r"'(Ainda não[^']*)'",
    r"'(Continua a explorar[^']*)'",
    r"'(A Minha Bio[^']*)'",
    r"'(Escolher no Mapa[^']*)'",
    r"'(Nova foto[^']*)'",
    r"'(O nome não[^']*)'",
    r"'(Perfil atualizado[^']*)'",
    r"'(Conversas[^']*)'",
    r"'(Mensagens[^']*)'",
    r"'(Notificações[^']*)'",
    r"'(Conta Super Admin[^']*)'",
    r"'(Modo Teste[^']*)'",
    r"'(Conta Gratuita[^']*)'",
    r"'(Descoberta[^']*)'",
]

findings = []
for root, dirs, files in os.walk('lib'):
    for file in files:
        if file.endswith('.dart') and file != 'app_language_provider.dart':
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            for idx, line in enumerate(lines):
                if line.strip().startswith('//') or 'assets/' in line: continue
                for p in patterns:
                    if re.search(p, line, re.IGNORECASE):
                        findings.append((path, idx + 1, line.strip()))

for f in findings:
    print(f"{f[0]}:{f[1]} -> {f[2]}")
print(f"Total hardcoded findings: {len(findings)}")
