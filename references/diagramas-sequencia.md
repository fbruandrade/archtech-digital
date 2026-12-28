# Diagramas de sequência

O diagrama de arquitetura mostra onde as peças estão. O de sequência mostra a ordem, os tempos e o que acontece quando algo falha. Escolha os fluxos em que errar custa mais: o síncrono com tempo limite, a entrada de eventos e o fechamento do dia. Evite um diagrama por API.

## Regras

- Um diagrama por fluxo, com até nove participantes. Passou disso, divida.
- Participantes com o mesmo nome do diagrama de arquitetura.
- Use `autonumber`. Setas `->>` para chamada e `-->>` para resposta.
- Todo limite de tempo vira `Note over`, com o número e a fonte.
- Todo fluxo crítico tem `alt` com pelo menos três caminhos: sucesso, dependência lenta ou fora, e estouro do limite total.
- Mostre onde o dado é gravado e onde o duplicado é descartado.
- Frases curtas nas setas. O detalhe de campo vai no contrato.

## Modelo: decisão síncrona com limite de tempo

```mermaid
sequenceDiagram
  autonumber
  participant F as Fornecedor
  participant G as API Gateway
  participant W as ms-webhook
  participant P as Perfil em cache
  participant M as Motor de decisão
  F->>G: Webhook (mTLS)
  Note over F,M: Fornecedor espera no máximo 2 s
  G->>W: Encaminha
  W->>P: Lê perfil e bloqueios
  W->>M: Pede score (timeout curto)
  alt Motor responde a tempo
    M-->>W: Score
    W-->>G: Decisão
    G-->>F: Resposta
  else Motor lento ou circuito aberto
    W->>W: Aplica regras locais
    W-->>G: Decisão pelas regras locais
    G-->>F: Resposta
  else Webhook não responde no limite
    F->>F: Vale a decisão do fornecedor
  end
```

## Modelo: eventos com fechamento diário

```mermaid
sequenceDiagram
  autonumber
  participant F as Fornecedor
  participant R as Kafka (tópico bruto)
  participant C as ms-eventos
  participant D as Kafka (domínio)
  participant S as Serviço de domínio
  participant K as ms-conciliacao
  F->>R: Evento (ao menos uma vez)
  R->>C: Consome
  C->>C: Descarta duplicado pelo id do evento
  alt Evento válido
    C->>D: Evento canônico
    D->>S: Atualiza a réplica
  else Evento inválido
    C->>R: Envia à DLQ
  end
  Note over F,K: Uma vez por dia
  F->>K: Arquivo consolidado
  K->>S: Compara com a réplica
```

## Gerar no Excalidraw

Use `create_mermaid_diagram` do Excalidraw+, com o Mermaid, `style: "clean"`, `title` e uma cena nova na mesma coleção. A ferramenta posiciona tudo. Tire uma captura e confira acentos, textos cortados e blocos `alt`.

Sem Excalidraw, entregue o bloco Mermaid em Markdown.
