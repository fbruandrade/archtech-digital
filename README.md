# archtech-digital

Skill do Claude que transforma um blueprint funcional em arquitetura técnica: desenho no estilo de nuvem, diagramas de sequência e, se pedido, catálogo de contratos, com apoio da documentação oficial dos fornecedores.

## Instalar

Escolha **uma** forma por computador, para a skill não aparecer duas vezes. O repositório é privado: o computador precisa de acesso à conta do GitHub.

### Com npx (Claude Code e Codex)

Precisa do Node.js.

```bash
npx skills add git@github.com:fbruandrade/archtech-digital.git -g -a claude-code -a codex --copy
```

Para um só, deixe apenas `-a claude-code` ou `-a codex`. Sem chave SSH, use `https://github.com/fbruandrade/archtech-digital.git`.

Atualizar:

```bash
npx skills update -g
```

### Direto no Claude Code (plugin)

```
/plugin install archtech-digital --marketplace fbruandrade/archtech-digital
```

### Com git

```bash
git clone git@github.com:fbruandrade/archtech-digital.git ~/.claude/skills/archtech-digital
```

Para o Codex, troque o destino por `~/.agents/skills/archtech-digital`. Para atualizar, rode `git pull` na pasta.

Depois de instalar, abra uma sessão nova.

## Conectar o Excalidraw+ (para publicar desenhos)

```bash
claude mcp add --transport http --scope user excalidraw-plus https://api.excalidraw.com/api/v1/mcp
claude mcp login excalidraw-plus
```

No Codex:

```bash
codex mcp add excalidraw-plus --url https://api.excalidraw.com/api/v1/mcp
codex mcp login excalidraw-plus
```

Sem essa conexão, a skill entrega apenas a prévia local.

## Requisitos

- Python 3.8 ou mais novo, sem bibliotecas extras.
- Chrome ou Edge, para gerar a imagem da prévia. No Windows, se o script não achar o navegador, abra o `previa.svg` nele.
- Internet, para os ícones e a documentação dos fornecedores.

## Usar

Peça, por exemplo, "propõe o desenho técnico deste blueprint", ou digite `/archtech-digital` no Claude Code (`$archtech-digital` no Codex).

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `SKILL.md` | Fluxo de trabalho |
| `references/` | Desenho no Excalidraw, pesquisa de fornecedor e diagramas de sequência |
| `scripts/` | Montagem e verificação do desenho, prévia em imagem, lista de endpoints |
| `assets/` | Exemplo fictício |
| `.claude-plugin/` | Permite instalar como plugin do Claude Code |

Não grave aqui chaves, senhas ou dados de projetos.
