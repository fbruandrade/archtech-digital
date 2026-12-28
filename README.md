# archtech-digital

Skill do Claude que transforma um blueprint funcional em arquitetura técnica: desenho no estilo de nuvem, diagramas de sequência e, se pedido, catálogo de contratos, com apoio da documentação oficial dos fornecedores.

## Instalar

No macOS ou Linux:

```bash
git clone git@github.com:fbruandrade/archtech-digital.git ~/.claude/skills/archtech-digital
```

No Windows (PowerShell):

```powershell
git clone git@github.com:fbruandrade/archtech-digital.git "$HOME\.claude\skills\archtech-digital"
```

Abra uma sessão nova do Claude Code e confirme que `archtech-digital` aparece entre as skills.

## Conectar o Excalidraw+ (para publicar desenhos)

```bash
claude mcp add --transport http --scope user excalidraw-plus https://api.excalidraw.com/api/v1/mcp
claude mcp login excalidraw-plus
```

Sem essa conexão, a skill entrega apenas a prévia local.

## Requisitos

- Python 3.8 ou mais novo, sem bibliotecas extras.
- Chrome ou Edge, para gerar a imagem da prévia. No Windows, se o script não achar o navegador, abra o `previa.svg` nele.
- Internet, para os ícones e a documentação dos fornecedores.

## Usar

Peça, por exemplo, "propõe o desenho técnico deste blueprint", ou digite `/archtech-digital`.

## Atualizar

```bash
git -C ~/.claude/skills/archtech-digital pull
```

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `SKILL.md` | Fluxo de trabalho |
| `references/` | Desenho no Excalidraw, pesquisa de fornecedor e diagramas de sequência |
| `scripts/` | Montagem e verificação do desenho, prévia em imagem, lista de endpoints |
| `assets/` | Exemplo fictício |

Não grave aqui chaves, senhas ou dados de projetos.
