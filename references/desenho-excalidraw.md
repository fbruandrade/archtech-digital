# Desenho técnico no Excalidraw

## Conteúdo

1. Gramática visual
2. Montar com `cena.py`
3. Publicar no Excalidraw+
4. Armadilhas
5. Editar um desenho existente
6. Ícones

## 1. Gramática visual

A leitura vai da esquerda para a direita: quem chama, entrada, serviços, dados, mensageria, camada de abstração, borda, parceiros.

| Peça | Representação |
|---|---|
| Nuvem, VPC, OpenShift | Moldura com ícone e nome no canto superior esquerdo |
| API Gateway, mensageria, bancos, borda | Barra vertical que atravessa as linhas de serviço |
| Grupo de microsserviços | Linha tracejada com dois a quatro serviços e o banco na mesma altura |
| Microsserviço do time | Ícone do Kubernetes, nome técnico e uma função curta |
| Banco | Bloco azul com ícone do tamanho dos demais e uma seta vinda do grupo. Nunca espremido entre serviços |
| Legado e sistemas locais | Área cinza, fora da moldura do OpenShift, salvo confirmação |
| Parceiros | Coluna à direita; o fornecedor principal ganha uma barra |
| Passo | Círculo preto numerado sobre a seta, explicado na legenda |

Cores das setas: preto para comando, laranja para o caminho síncrono crítico, azul tracejado para evento. Explique na legenda.

Bancos e mensageria ficam entre os serviços e a camada de abstração. O comando síncrono não passa por eles, então leve essa seta por um corredor livre acima ou abaixo das barras, como no exemplo.

Cruzar setas em ângulo reto é aceitável; passar por cima de ícone ou texto, não. Se uma ligação cruza meio desenho, mova a peça para perto de quem a usa.

Entre 25 e 45 ícones o desenho ainda se lê em uma tela. Acima disso, separe em outro desenho.

## 2. Montar com `cena.py`

`scripts/cena.py` recebe chamadas simples em Python, calcula as posições, verifica problemas e gera os arquivos para publicar. Veja `assets/exemplo.py`, com uma solução fictícia; copie-o para a pasta temporária e adapte.

```bash
PYTHONPATH=<pasta-da-skill>/scripts python3 exemplo.py saida/
```

Saída:

- `formas-1.json`, `formas-2.json`...: molduras, textos, setas e passos, em lotes de até 60 elementos.
- `icones.json`: um item por ícone, com `url`, `x`, `y` e `width`.
- `previa.svg`: prévia local. Gere a imagem com `python3 -I scripts/previa_png.py saida/previa.svg` e olhe o PNG **antes** de publicar.
- Avisos de sobreposição, seta sobre ícone ou atravessando barra, passo cobrindo seta curta, texto largo demais, passo sem legenda. O script não pega tudo: a imagem ainda precisa ser olhada.

## 3. Publicar no Excalidraw+

1. Confirme que o MCP do Excalidraw+ está conectado (`https://api.excalidraw.com/api/v1/mcp`, login OAuth). Se as ferramentas não estão na sessão, peça ao usuário para conectar e reiniciar a sessão. Um MCP `excalidraw` local é outro produto: não enxerga as pastas do usuário.
2. `list_collections` e `list_collection_scenes` para achar a pasta.
3. `create_collection_scene` com nome e versão.
4. `edit_scene_content` com `add`, um lote por vez, na ordem dos arquivos.
5. `add_image` para cada ícone, depois das formas, para que fiquem por cima.
6. `take_screenshot` (`maxWidth: 1920`) e olhe a imagem. `check_scene_layout` ajuda, mas dois avisos são esperados: `arrow_through_shape` nos círculos de passo, que ficam sobre as setas de propósito, e `unbound_arrow_end`, porque as setas usam pontos fixos.

Sem Excalidraw+, entregue o `previa.svg` e diga que não foi publicado.

## 4. Armadilhas

- **Texto centralizado:** com `textAlign: "center"` e sem `width`, o `x` é o **centro** do texto.
- **Rótulo dentro da forma:** a forma com `label` vira um grupo. Ao mover, o texto pode ficar para trás. Por isso o script usa texto solto abaixo do ícone.
- **Setas presas:** setas ligadas a formas são recalculadas quando a forma se move e ficam tortas. O script usa pontos fixos.
- **Fonte dos passos:** o rótulo do círculo precisa de `fontFamily` explícito, senão sai manuscrito.
- **Círculo pequeno:** abaixo de 40 px o "10" quebra em duas linhas.
- **Ordem:** o que é adicionado depois fica por cima. Uma forma nova cobre ícones antigos na mesma posição.
- **Falha parcial:** se um lote falhar, leia a cena antes de repetir; repetir um lote que entrou duplica tudo.
- **Edições em paralelo na mesma cena** dão conflito. Faça uma por vez.

## 5. Editar um desenho existente

1. Leia a cena atual (`get_scene_content`): o usuário pode ter mexido nela.
2. Calcule posições a partir do que está lá, não do script original.
3. Para deslocar um bloco, mova formas e ícones com `update`; apague e recrie rótulos agrupados e setas presas.
4. Mova também o que depende do bloco: setas, passos, moldura externa, legenda.
5. Confira na captura e compare com a anterior.
6. Preserve mudanças do usuário, mesmo as que você não entende; se parecerem engano, comente.

## 6. Ícones

| Uso | Endereço |
|---|---|
| AWS | `https://icon.icepanel.io/AWS/svg/<Categoria>/<Servico>.svg` |
| Marcas | `https://cdn.simpleicons.org/<nome>` (kubernetes, mongodb, redhatopenshift, visa) |
| Genéricos | `https://api.iconify.design/mdi/<nome>.svg?color=%23495057` |

`cena.py` traz atalhos (`eks`, `rds`, `msk`, `k8s`...). Teste endereços novos com `curl -sI` antes de publicar: um ícone que falha deixa um buraco. Um bom desenho de referência do usuário vale mais que esta tabela.
