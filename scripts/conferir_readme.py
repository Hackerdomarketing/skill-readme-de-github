#!/usr/bin/env python3
"""Confere destinos locais simples de um README sem abrir links na rede."""
import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

INLINE = re.compile(r'(!?)\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^()\s]+))(?=\s|\))')
DEFINITION = re.compile(r'^\s{0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))')
HTML_URL = re.compile(r'\b(?:src|href)\s*=\s*["\']([^"\']+)["\']', re.I)

def check(manual, root):
    root = root.resolve()
    manual = manual.resolve()
    issues = []
    local = 0
    fence = None
    for number, raw in enumerate(manual.read_text(encoding="utf-8-sig").splitlines(), 1):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', raw)
        if marker:
            run, rest = marker.groups()
            if fence is None:
                fence = run
                continue
            if run[0] == fence[0] and len(run) >= len(fence) and not rest.strip():
                fence = None
                continue
        if fence:
            continue
        line = re.sub(r'(`+).*?\1', '', raw)
        urls = [m[2] or m[3] for m in INLINE.finditer(line)]
        definition = DEFINITION.match(line)
        if definition:
            urls.append(definition[1] or definition[2])
        urls.extend(HTML_URL.findall(line))
        for target in urls:
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            path = unquote(parts.path)
            base = root if path.startswith('/') else manual.parent
            candidate = (base / path.lstrip('/')).resolve()
            local += 1
            if not candidate.is_relative_to(root) or not candidate.exists():
                issues.append(f'Linha {number}: destino local ausente ou fora do repositório: {target}')
    return local, issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("readme", type=Path)
    parser.add_argument("--raiz", required=True, type=Path)
    args = parser.parse_args()
    root = args.raiz.resolve()
    manual = args.readme.resolve()
    if not manual.is_file() or not manual.is_relative_to(root):
        parser.error("Informe um README existente dentro da raiz indicada.")
    local, issues = check(manual, root)
    print(f'{local} ocorrência(s) de destinos locais simples conferida(s).')
    for issue in issues:
        print(issue)
    return int(bool(issues))

if __name__ == '__main__':
    sys.exit(main())
