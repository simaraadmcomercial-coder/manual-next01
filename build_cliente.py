#!/usr/bin/env python3
"""Gera cliente.html (link do cliente) a partir de index.html (versão interna NEXT).
Esconde o que não vai ao cliente (badge interno, Dúvidas frequentes). Roteiro e notas do apresentador nunca ficam nos HTMLs."""
import re, sys
src = open('index.html', encoding='utf-8').read()
assert 'const CLIENTE = false;' in src
out = src.replace('const CLIENTE = false;', 'const CLIENTE = true;', 1)
open('cliente.html', 'w', encoding='utf-8').write(out)
print('cliente.html gerado', len(out))
