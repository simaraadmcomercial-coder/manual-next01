#!/usr/bin/env python3
"""Gera index.html e cliente.html (versão do cliente) a partir do arquivo interno next-equipe-*.html.
O material do apresentador (bloco APRES) nunca vai para a versão do cliente."""
import re, glob
src_name = glob.glob('next-equipe-*.html')[0]
src = open(src_name, encoding='utf-8').read()
assert 'const CLIENTE = false;' in src
out = src.replace('const CLIENTE = false;', 'const CLIENTE = true;', 1)
out, n = re.subn(r'/\*APRES-INI\*/.*?/\*APRES-FIM\*/', 'const APRES = null;', out, flags=re.S)
assert n == 1
for f in ('index.html', 'cliente.html'):
    open(f, 'w', encoding='utf-8').write(out)
print('gerados index.html e cliente.html (cliente) a partir de', src_name, len(out))
