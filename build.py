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
# index.html (link principal): abre como cliente; a equipe desbloqueia com a senha (rodapé 'Equipe') e vê tudo
mas = src.replace('const CLIENTE = false;', "const CLIENTE = (() => { try { return localStorage.getItem('nx_team') !== '1'; } catch (e) { return true; } })();", 1)
open('index.html', 'w', encoding='utf-8').write(mas)
print('gerados cliente.html (cliente) e index.html (principal, desbloqueio da equipe) a partir de', src_name)
