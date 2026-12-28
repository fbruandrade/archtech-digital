#!/usr/bin/env python3
"""Lista método, caminho e resumo de um OpenAPI em YAML ou JSON, sem dependências.

Uso: python3 -I listar_openapi.py arquivo.yaml [filtro]
"""
import json
import re
import sys

VERBOS = ("get", "post", "put", "patch", "delete")


def ler_json(texto):
    for caminho, ops in json.loads(texto).get("paths", {}).items():
        for verbo, op in ops.items():
            if verbo in VERBOS:
                yield verbo.upper(), caminho, op.get("summary", "")


def ler_yaml(texto):
    dentro, base, caminho, item = False, None, None, None
    for linha in texto.splitlines():
        if re.match(r"paths:\s*$", linha):
            dentro = True
            continue
        if dentro and re.match(r"[^\s#]", linha):
            break
        if not dentro or not linha.strip():
            continue
        recuo = len(linha) - len(linha.lstrip())
        m = re.match(r"\s*[\"']?(/.*?)[\"']?:\s*$", linha)
        if m and (base is None or recuo == base):
            base, caminho = recuo, m[1]
            continue
        m = re.match(r"\s*(\w+):\s*$", linha)
        if m and base is not None and recuo == base * 2 and m[1] in VERBOS:
            if item:
                yield tuple(item)
            item = [m[1].upper(), caminho, ""]
            continue
        m = re.match(r"\s*summary:\s*(.+)", linha)
        if m and item and recuo == base * 3 and not item[2]:
            item[2] = m[1].strip("\"' ")
    if item:
        yield tuple(item)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    texto = open(sys.argv[1], encoding="utf-8").read()
    filtro = sys.argv[2].lower() if len(sys.argv) > 2 else ""
    ops = list(ler_json(texto) if texto.lstrip().startswith("{") else ler_yaml(texto))
    if not ops:
        sys.exit("Nenhum endpoint encontrado: confira se o arquivo é um OpenAPI.")
    for op in ops:
        linha = "{:6} {} | {}".format(*op)
        if filtro in linha.lower():
            print(linha)


if __name__ == "__main__":
    main()
