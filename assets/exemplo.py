"""Exemplo fictício: plataforma de assinaturas com um fornecedor de cobrança.

Copie para a pasta temporária e adapte. Uso:
  PYTHONPATH=<pasta-da-skill>/scripts python3 exemplo.py saida/
"""
import sys

from cena import LARANJA, Cena, generico

c = Cena()
c.texto(0, 0, "Assinaturas — Arquitetura técnica (v1)", 30, "#1e3a5f")
c.texto(0, 44, "Serviços novos na AWS • canais no OpenShift • legado fora do OpenShift", 16)

# Origem: OpenShift e legado
c.painel(0, 90, 260, 330, "OpenShift", "#c92a2a", "#fff8f8", icone="openshift")
c.peca(130, 140, "App e site", generico("cellphone", "c92a2a"))
c.peca(130, 280, "Backoffice", generico("briefcase-outline", "c92a2a"))
c.painel(0, 440, 260, 200, "Legado (fora do OpenShift)", "#495057", "#f8f9fa", tracejado=True)
c.peca(130, 500, "Contábil", generico("calculator-variant-outline"))

# Nuvem: grade de duas linhas, com barras que atravessam as duas
c.painel(340, 90, 1240, 590, "AWS • VPC Assinaturas", "#7c4dff", "#f5fbfc", icone="vpc")
c.barra(370, 140, 130, 500, "API Gateway", "#6741d9", "#f3f0ff")
c.peca(435, 330, "Gateway", generico("api", "6741d9"), largura=120)
grupos = [("Assinaturas", ["ms-assinatura\nciclo de vida", "ms-plano\nofertas e preços"], "SQL Server\nassinaturas"),
          ("Integração", ["ms-contabil\nlançamentos", "ms-aviso\npush e e-mail"], "SQL Server\nintegração")]
for i, (titulo, servicos, banco) in enumerate(grupos):
    y = 140 + i * 260
    c.painel(550, y, 380, 240, titulo, "#1971c2", tracejado=True, icone="eks")
    for k, s in enumerate(servicos):
        c.peca(650 + k * 180, y + 80, s, "k8s")
    c.painel(980, y, 150, 240, cor="#3b48cc", fundo="#eef0ff")
    c.peca(1055, y + 80, banco, "rds", largura=140)
    c.seta((502, y + 190), (546, y + 190))
    c.seta((932, y + 190), (976, y + 190))
c.barra(1180, 140, 140, 500, "Mensageria", "#8c4fff", "#f6f0ff")
c.peca(1250, 330, "Amazon MSK\n(Kafka)", "msk", largura=130)
c.painel(1370, 140, 180, 500, "Abstração", "#099268", tracejado=True, icone="eks")
c.peca(1460, 200, "ms-adaptador\ntraduz comandos", "k8s")
c.peca(1460, 420, "ms-webhook\ndecide em até 2 s", "k8s")

# Fornecedor
c.barra(1680, 140, 170, 500, "Fornecedor", "#f08c00", "#fff3bf")
c.peca(1765, 330, "Cobrança", generico("credit-card-outline", "e67700"))

# Fluxos
c.seta((262, 250), (366, 250))
# comando síncrono: corredor acima das barras, para não atravessar banco e mensageria
c.seta((740, 138), (740, 106), (1520, 106), (1520, 138))
c.seta((1552, 230), (1676, 230))
c.seta((1676, 450), (1552, 450), cor=LARANJA)
c.seta((1132, 300), (1176, 300), evento=True)
c.seta((1250, 642), (1250, 660), (300, 660), (300, 540), (264, 540), evento=True)
c.passo(310, 250, 1, "Canais entram pelo link privado")
c.passo(1625, 230, 2, "Adaptador envia comandos")
c.passo(1625, 450, 3, "Fornecedor consulta em até 2 s")
c.passo(700, 660, 4, "Legado recebe os eventos")
c.legenda(0, 710, 1850, "Preto: comando\nLaranja: síncrono crítico\nAzul tracejado: evento", colunas=2)

sys.exit(1 if c.salvar(sys.argv[1] if len(sys.argv) > 1 else "saida") else 0)
