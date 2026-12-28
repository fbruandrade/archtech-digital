"""Monta um diagrama técnico para o Excalidraw+ e verifica problemas de layout.

Uso: from cena import Cena; veja assets/exemplo.py.
Textos centralizados usam x como centro; setas usam pontos fixos.
"""
import json
import os
from html import escape

AWS = "https://icon.icepanel.io/AWS/svg/"
MARCA = "https://cdn.simpleicons.org/"
ICONES = {
    "eks": AWS + "Containers/Elastic-Kubernetes-Service.svg",
    "rds": AWS + "Database/RDS.svg",
    "s3": AWS + "Storage/Simple-Storage-Service.svg",
    "msk": AWS + "Analytics/Managed-Streaming-for-Apache-Kafka.svg",
    "mq": AWS + "App-Integration/MQ.svg",
    "dx": AWS + "Networking-Content-Delivery/Direct-Connect.svg",
    "elb": AWS + "Networking-Content-Delivery/Elastic-Load-Balancing.svg",
    "vpc": AWS + "Networking-Content-Delivery/Virtual-Private-Cloud.svg",
    "waf": AWS + "Security-Identity-Compliance/WAF.svg",
    "firewall": AWS + "Security-Identity-Compliance/Network-Firewall.svg",
    "kms": AWS + "Security-Identity-Compliance/Key-Management-Service.svg",
    "cloudwatch": AWS + "Management-Governance/CloudWatch.svg",
    "k8s": MARCA + "kubernetes",
    "mongodb": MARCA + "mongodb",
    "openshift": MARCA + "redhatopenshift",
}
PRETO, LARANJA, AZUL = "#1e1e1e", "#e8590c", "#1971c2"
FONTE = 6
LOTE = 60


def generico(nome, cor="495057"):
    """Ícone genérico do conjunto mdi (iconify)."""
    return f"https://api.iconify.design/mdi/{nome}.svg?color=%23{cor}"


class Cena:
    def __init__(self):
        self.formas, self.icones, self.legendas = [], [], []
        self.rotulos, self.passos, self.barras = [], [], []

    # ---- peças ----
    def texto(self, x, y, t, tam=14, cor=PRETO, centro=False):
        e = dict(type="text", x=x, y=y, text=t, fontSize=tam, fontFamily=FONTE, strokeColor=cor)
        if centro:
            e["textAlign"] = "center"
        self.formas.append(e)
        return e

    def painel(self, x, y, w, h, titulo="", cor="#343a40", fundo="#ffffff",
               tracejado=False, icone=None, tam=16):
        e = dict(type="rectangle", x=x, y=y, width=w, height=h, strokeColor=cor,
                 backgroundColor=fundo, fillStyle="solid", roughness=0, strokeWidth=2)
        if tracejado:
            e["strokeStyle"] = "dashed"
        self.formas.append(e)
        if icone:
            self.icone(x + 4, y + 4, icone, 26)
        if titulo:
            self.texto(x + (38 if icone else 14), y + 8, titulo, tam, cor)
        return e

    def barra(self, x, y, w, h, titulo, cor, fundo):
        self.painel(x, y, w, h, cor=cor, fundo=fundo)
        self.barras.append((titulo, (x, y, w, h)))
        self.texto(x + w / 2, y + 8, titulo, 14, cor, centro=True)

    def icone(self, x, y, nome, tam=54):
        self.icones.append(dict(url=ICONES.get(nome, nome), x=x, y=y, width=tam))

    def peca(self, cx, y, rotulo, icone, tam=54, largura=172):
        """Ícone centrado em cx, com rótulo solto embaixo."""
        self.icone(cx - tam / 2, y, icone, tam)
        e = self.texto(cx, y + tam + 7, rotulo, centro=True)
        self.rotulos.append((e, largura))

    def seta(self, *pontos, cor=PRETO, evento=False, dupla=False):
        """Seta pelos pontos absolutos informados. Use só trechos retos."""
        x, y = pontos[0]
        e = dict(type="arrow", x=x, y=y, points=[[a - x, b - y] for a, b in pontos],
                 strokeColor=AZUL if evento else cor, strokeWidth=2, roughness=0,
                 endArrowhead="triangle")
        if evento:
            e["strokeStyle"] = "dashed"
        if dupla:
            e["startArrowhead"] = "triangle"
        self.formas.append(e)

    def passo(self, cx, cy, numero, explicacao):
        """Círculo numerado sobre uma seta, com a frase que vai para a legenda."""
        self.passos.append((numero, explicacao))
        self.formas.append(dict(
            type="ellipse", x=cx - 20, y=cy - 20, width=40, height=40, strokeColor=PRETO,
            backgroundColor=PRETO, fillStyle="solid", roughness=0,
            label=dict(text=str(numero), fontSize=14, fontFamily=FONTE, strokeColor="#ffffff")))

    def legenda(self, x, y, w, notas="", colunas=3):
        """Desenha a legenda dos passos. Chame depois do último passo."""
        linhas = [f"{n}  {t}" for n, t in sorted(self.passos)]
        por_coluna = max(1, -(-len(linhas) // colunas))
        altura = 60 + 24 * max(por_coluna, len(notas.split("\n")) if notas else 0)
        self.painel(x, y, w, altura, "Passo a passo", fundo="#f8f9fa", tam=18)
        larg = w / (colunas + (1 if notas else 0))
        for i, t in enumerate(linhas):
            e = self.texto(x + 20 + (i // por_coluna) * larg, y + 44 + (i % por_coluna) * 24, t, 15)
            self.legendas.append((e, larg - 20))
        if notas:
            for i, t in enumerate(notas.split("\n")):
                e = self.texto(x + 20 + colunas * larg, y + 44 + i * 24, t, 15)
                self.legendas.append((e, larg - 20))

    # ---- verificação ----
    @staticmethod
    def _caixa(e):
        linhas = e["text"].split("\n")
        w = max(map(len, linhas)) * e["fontSize"] * 0.54
        h = len(linhas) * e["fontSize"] * 1.25
        x = e["x"] - w / 2 if e.get("textAlign") == "center" else e["x"]
        return x, e["y"], w, h

    @staticmethod
    def _cruza(a, b, folga=2):
        return (a[0] + folga < b[0] + b[2] and b[0] + folga < a[0] + a[2]
                and a[1] + folga < b[1] + b[3] and b[1] + folga < a[1] + a[3])

    def verificar(self):
        avisos = []
        textos = [(e["text"].replace("\n", " / "), self._caixa(e))
                  for e in self.formas if e["type"] == "text"]
        icones = [(i["url"].split("/")[-1], (i["x"], i["y"], i["width"], i["width"]))
                  for i in self.icones]
        circulos = [(f"passo {e['label']['text']}", (e["x"], e["y"], 40, 40))
                    for e in self.formas if e["type"] == "ellipse"]
        itens = textos + icones + circulos
        for i, (na, a) in enumerate(itens):
            for nb, b in itens[i + 1:]:
                if self._cruza(a, b):
                    avisos.append(f"sobreposição: {na} x {nb}")
        for e in self.formas:
            if e["type"] != "arrow":
                continue
            pts = [(e["x"] + a, e["y"] + b) for a, b in e["points"]]
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                if abs(x1 - x2) > 1 and abs(y1 - y2) > 1:
                    avisos.append(f"seta inclinada em {round(x1)},{round(y1)}")
                trecho = (min(x1, x2), min(y1, y2), abs(x1 - x2) or 1, abs(y1 - y2) or 1)
                for n, c in textos + icones:
                    if self._cruza(trecho, c, 0):
                        avisos.append(f"seta sobre: {n}")
                for n, (bx, by, bw, bh) in self.barras:
                    atravessa_h = min(x1, x2) < bx and max(x1, x2) > bx + bw and by < y1 < by + bh
                    atravessa_v = min(y1, y2) < by and max(y1, y2) > by + bh and bx < x1 < bx + bw
                    if atravessa_h or atravessa_v:
                        avisos.append(f"seta atravessa a barra {n}: contorne por um corredor")
            for n, (cx, cy, _, _) in circulos:
                cx, cy = cx + 20, cy + 20
                for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                    longe = abs(x1 - x2) + abs(y1 - y2)
                    sobre = (min(x1, x2) - 1 <= cx <= max(x1, x2) + 1
                             and min(y1, y2) - 1 <= cy <= max(y1, y2) + 1)
                    if sobre and len(pts) == 2 and longe < 60:
                        avisos.append(f"{n} cobre uma seta curta: alongue a seta ou desloque o passo")
        for e, limite in self.rotulos + self.legendas:
            if self._caixa(e)[2] > limite:
                avisos.append(f"texto largo demais: {e['text'].splitlines()[0]}")
        numeros = sorted(n for n, _ in self.passos)
        if numeros != list(range(1, len(numeros) + 1)):
            avisos.append(f"passos fora de sequência: {numeros}")
        if self.passos and not self.legendas:
            avisos.append("passos sem legenda: chame legenda() depois do último passo")
        return list(dict.fromkeys(avisos))

    # ---- saída ----
    def _svg(self):
        xs, ys = [0], [0]
        for e in self.formas:
            if e["type"] == "text":
                x, y, w, h = self._caixa(e)
                xs.append(x + w), ys.append(y + h)
            elif e["type"] != "arrow":
                xs.append(e["x"] + e["width"]), ys.append(e["y"] + e["height"])
        s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 -20 {max(xs) + 40:.0f} '
             f'{max(ys) + 40:.0f}" font-family="Nunito,Helvetica,Arial,sans-serif">',
             '<rect x="-20" y="-20" width="100%" height="100%" fill="#ffffff"/><defs>']
        cores = sorted({e["strokeColor"] for e in self.formas if e["type"] == "arrow"})
        for c in cores:
            s.append(f'<marker id="p{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
                     f'markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
        s.append("</defs>")

        def traco(e):
            return ' stroke-dasharray="7 5"' if e.get("strokeStyle") == "dashed" else ""

        def escreve(e):
            x, y, _, _ = self._caixa(e)
            ancora = "middle" if e.get("textAlign") == "center" else "start"
            for i, t in enumerate(e["text"].split("\n")):
                yy = y + e["fontSize"] * (1 + 1.25 * i)
                s.append(f'<text x="{e["x"]}" y="{yy:.1f}" font-size="{e["fontSize"]}" '
                         f'text-anchor="{ancora}" fill="{e["strokeColor"]}">{escape(t)}</text>')

        for e in self.formas:
            c = e["strokeColor"]
            if e["type"] == "rectangle":
                s.append(f'<rect x="{e["x"]}" y="{e["y"]}" width="{e["width"]}" height="{e["height"]}" '
                         f'fill="{e["backgroundColor"]}" stroke="{c}" stroke-width="2"{traco(e)}/>')
            elif e["type"] == "text":
                escreve(e)
            elif e["type"] == "arrow":
                p = " ".join(f'{e["x"] + a},{e["y"] + b}' for a, b in e["points"])
                ini = f' marker-start="url(#p{c[1:]})"' if e.get("startArrowhead") else ""
                s.append(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="2"'
                         f'{traco(e)} marker-end="url(#p{c[1:]})"{ini}/>')
            else:
                cx, cy = e["x"] + 20, e["y"] + 20
                s.append(f'<circle cx="{cx}" cy="{cy}" r="20" fill="{PRETO}"/><text x="{cx}" y="{cy + 5}" '
                         f'font-size="14" text-anchor="middle" fill="#fff">{escape(e["label"]["text"])}</text>')
        for i in self.icones:
            s.append(f'<image href="{escape(i["url"])}" x="{i["x"]}" y="{i["y"]}" '
                     f'width="{i["width"]}" height="{i["width"]}"/>')
        return "\n".join(s + ["</svg>"])

    def salvar(self, pasta):
        os.makedirs(pasta, exist_ok=True)
        for antigo in os.listdir(pasta):
            if antigo.startswith("formas-") and antigo.endswith(".json"):
                os.remove(os.path.join(pasta, antigo))
        # molduras e textos primeiro, depois setas, depois passos: a ordem define o que fica por cima
        ordem = dict(rectangle=0, text=0, arrow=1, ellipse=2)
        self.formas.sort(key=lambda e: ordem[e["type"]])
        lotes = [self.formas[i:i + LOTE] for i in range(0, len(self.formas), LOTE)]
        saidas = {f"formas-{n}.json": dict(add=lote) for n, lote in enumerate(lotes, 1)}
        saidas["icones.json"] = self.icones
        for nome, dado in saidas.items():
            with open(os.path.join(pasta, nome), "w", encoding="utf-8") as f:
                json.dump(dado, f, ensure_ascii=False)
        with open(os.path.join(pasta, "previa.svg"), "w", encoding="utf-8") as f:
            f.write(self._svg())
        avisos = self.verificar()
        print(f"{len(self.formas)} formas em {len(lotes)} lote(s), {len(self.icones)} ícones, em {pasta}")
        print("\n".join(f"AVISO {a}" for a in avisos) or "Sem avisos de layout.")
        return avisos
