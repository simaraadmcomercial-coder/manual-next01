#!/usr/bin/env python3
"""Gera index.html e cliente.html (versão do cliente) a partir do arquivo interno next-equipe-*.html.
O material do apresentador (bloco APRES) nunca vai para a versão do cliente."""
import re, glob
src_name = glob.glob('next-equipe-*.html')[0]
src = open(src_name, encoding='utf-8').read()
assert 'const CLIENTE = false;' in src
# cliente.html: sempre versão do cliente, sem nenhum material interno
cli = src.replace('const CLIENTE = false;', 'const CLIENTE = true;', 1)
cli, n = re.subn(r'/\*APRES-INI\*/.*?/\*APRES-FIM\*/', 'const APRES = null;', cli, flags=re.S)
assert n == 1
open('cliente.html', 'w', encoding='utf-8').write(cli)
# index.html (link principal / Render master): versão completa da equipe, com todos os botões.
# O PDF do apresentador segue criptografado (só abre com a senha); o link enviado ao cliente é cliente.html.
open('index.html', 'w', encoding='utf-8').write(src)
print('gerados cliente.html (cliente) e index.html (principal, completo) a partir de', src_name)
