#!/usr/bin/env python3
"""Converte previa.svg em PNG para conferência visual (baixa os ícones e usa Chrome sem janela).

Uso: python3 -I previa_png.py saida/previa.svg [previa.png]
"""
import base64
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

CANDIDATOS = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              "google-chrome", "chromium", "chrome", "msedge"]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    origem = sys.argv[1]
    destino = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(origem)[0] + ".png")
    navegador = next((p for c in CANDIDATOS if (p := shutil.which(c))), None)
    if not navegador:
        sys.exit("Chrome ou Edge não encontrado: abra o SVG em um navegador.")
    svg = open(origem, encoding="utf-8").read()
    for url in set(re.findall(r'<image href="([^"]+)"', svg)):
        r = subprocess.run(["curl", "-sfL", "-m", "15", html.unescape(url)], capture_output=True)
        if b"<svg" not in r.stdout:
            print(f"AVISO ícone não carregou: {url}")
            continue
        svg = svg.replace(f'href="{url}"', 'href="data:image/svg+xml;base64,'
                          + base64.b64encode(r.stdout).decode() + '"')
    _, _, w, h = map(float, re.search(r'viewBox="([^"]+)"', svg)[1].split())
    if os.path.exists(destino):
        os.remove(destino)
    pasta = tempfile.mkdtemp()
    try:
        pagina = os.path.join(pasta, "p.html")
        with open(pagina, "w", encoding="utf-8") as f:
            f.write(f'<meta charset="utf-8"><body style="margin:0">{svg}')
        largura = 1900
        p = subprocess.Popen([navegador, "--headless=new", "--disable-gpu", f"--user-data-dir={pasta}/perfil",
                              f"--window-size={largura},{int(largura * h / w) + 90}",
                              f"--screenshot={destino}", f"file://{pagina}"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(40):  # o Chrome pode não encerrar sozinho depois de gravar
            if os.path.exists(destino) and os.path.getsize(destino):
                time.sleep(0.5)
                break
            time.sleep(0.5)
        p.terminate()
        p.wait()
    finally:
        shutil.rmtree(pasta, ignore_errors=True)
    print(destino if os.path.exists(destino) else "A imagem não foi gerada.")


if __name__ == "__main__":
    main()
