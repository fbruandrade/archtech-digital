---
name: archtech-digital
description: Transforma um blueprint ou desenho funcional em arquitetura técnica de solução digital - diagrama no estilo de nuvem (ícones, fronteiras de rede, gateway, mensageria, microsserviços, bancos, passos numerados), diagramas de sequência e catálogo de contratos - enriquecido com a documentação oficial dos fornecedores (ex. Pismo). Use sempre que o usuário pedir para "propor o desenho técnico", "sair do funcional para o técnico", "desenhar a arquitetura", "mostrar onde roda cada peça", detalhar fluxos ou ajustar um desenho desse tipo no Excalidraw, mesmo sem citar a skill. Para um documento Word de HLD/RFC use architecture-doc; para registrar uma decisão, adr-writer.
---

# archtech-digital

Leva um desenho funcional (capacidades, jornadas, domínios) a uma arquitetura técnica que um time consegue construir e um comitê consegue avaliar.

O erro mais comum é redesenhar o funcional com nomes de tecnologia. O blueprint se organiza por **capacidade**; o desenho técnico se organiza por **onde cada peça roda e como a chamada atravessa a rede**. Se as caixas ficaram na mesma ordem do blueprint, recomece o layout.

## Entregas

1. Diagrama de arquitetura técnica, com legenda de passos numerados.
2. Diagramas de sequência dos fluxos críticos (normalmente dois a quatro).
3. Lista de premissas e pontos `[A CONFIRMAR]`.
4. Se o usuário quiser: catálogo de contratos (APIs, tópicos, tabelas).

Entregue o diagrama antes do resto. É ele que faz o usuário lembrar das restrições que faltam.

## Fluxo de trabalho

### 1. Ler o que já existe

- Leia o blueprint inteiro, por texto e por imagem. Leia também os desenhos vizinhos da mesma pasta: um desenho de infraestrutura já revela a stack da casa (gateway, bancos, nuvem, rede).
- Consulte a memória do projeto e reaproveite decisões registradas.
- Extraia: capacidades, sistemas citados, fornecedores, regras com número (tempo limite, volume), o que está fora de escopo e siglas. Sigla sem definição no material: pergunte ou diga que não está definida; não invente o significado.
- Anote contradições entre desenhos. Elas costumam ser a primeira decisão a pedir.

Nunca altere os desenhos originais do usuário. Crie cenas novas e versionadas (`... (v1)`).

### 2. Pesquisar o fornecedor

Quando a solução depende de um produto externo, a documentação dele define metade da arquitetura: quem é dono do saldo, qual o tempo limite, qual a chave do evento. Siga [references/pesquisa-fornecedor.md](references/pesquisa-fornecedor.md), que inclui as fontes da Pismo.

Pesquise também um ou dois diagramas de referência públicos do domínio, para conferir se falta alguma peça.

### 3. Fechar as decisões que mudam o desenho

Pergunte só o que muda a topologia e que o material não responde. Verifique cada item:

| Tema | Pergunta | Por que importa |
|---|---|---|
| Modelo do fornecedor | Quem é dono do dado mestre, do saldo e da liquidação? | Define quais serviços e réplicas existem |
| Hospedagem | O que roda na nuvem, no OpenShift e fora dos dois? | Define as fronteiras. "Legado" e "OpenShift" não são sinônimos |
| Sistemas próprios | Há motor ou plataforma interna para isso (antifraude, HSM, cofre de segredos)? | Evita desenhar serviço de nuvem que a casa não usa |
| Dados sensíveis | Onde ficam e quem pode vê-los? | Define isolamento, HSM e escopo regulatório |
| Desenvolvimento | O que o time constrói e o que já existe? | Define o que é marcado como microsserviço novo |
| Estilo | Há um exemplo de desenho que agrada? | Um exemplo vale mais que uma descrição |

Faça no máximo três perguntas por vez. Para o resto, assuma o mais provável, marque `[A CONFIRMAR]` no desenho e siga: um desenho com premissas visíveis rende respostas melhores que um questionário.

### 4. Definir as peças

- Agrupe os microsserviços por domínio, com dois a quatro por grupo, sem criar serviço só para completar a linha, e dê a cada grupo o próprio banco. Todo serviço que grava dados precisa de banco visível no desenho.
- Isole o fornecedor em uma camada de abstração (adaptador para comandos, webhook para chamadas recebidas, consumidor para eventos). Assim ele pode ser trocado sem mexer nos domínios.
- Escolha a mensageria pelo uso: Kafka para eventos com vários consumidores e releitura; RabbitMQ para tarefas com retry. Se só há um dos usos, use só um.
- Marque o caminho crítico: some os tempos de cada salto, inclusive o link entre nuvem e data center, e compare com o limite do fornecedor.
- Diga o que acontece quando cada dependência falha.

### 5. Desenhar

Leia [references/desenho-excalidraw.md](references/desenho-excalidraw.md) antes de gerar qualquer elemento: ele tem a gramática visual, as armadilhas da ferramenta e o uso de `scripts/cena.py`, que calcula posições, verifica sobreposições e gera uma prévia local.

### 6. Diagramas de sequência

Siga [references/diagramas-sequencia.md](references/diagramas-sequencia.md). Os participantes devem ter os mesmos nomes do diagrama de arquitetura.

### 7. Conferir e entregar

Olhe a imagem final antes de dizer que está pronto. Depois confira:

- [ ] Cada peça está dentro de uma fronteira (nuvem, OpenShift, legado, parceiro).
- [ ] Cada serviço que grava tem banco, e cada dependência externa tem um caminho de rede.
- [ ] Toda seta tem origem, destino e sentido claros; os números batem com a legenda.
- [ ] Nenhuma tecnologia aparece sem ter vindo do material, do usuário ou de uma premissa marcada.
- [ ] Os diagramas de sequência contam a mesma história do desenho.

Na resposta, entregue o link e diga, em poucas linhas: como ler, o que mudou, o que é fato do fornecedor, o que é proposta e o que falta confirmar.

### 8. Iterar

Correções do usuário são decisões de arquitetura. A cada uma:

1. Corrija o desenho **e** tudo que o acompanha: legenda, subtítulo, diagramas de sequência e contratos. Se algum ficar para depois, avise.
2. Registre a decisão na memória do projeto, com o motivo.
3. Se a correção trouxer risco, faça o que foi pedido e explique o risco de forma direta. Exemplo: o PCI DSS também vale para emissores, então mover dados de cartão para um cluster compartilhado é possível, mas pede isolamento e validação de Segurança.
4. Mudou a organização do desenho? Crie uma nova versão. É só um ajuste? Edite a atual.

## Catálogo de contratos (opcional)

Escrever os contratos revela falhas que o desenho esconde, como serviço sem banco ou evento sem consumidor. Para cada serviço: APIs, tópicos que publica e consome, tabelas e chamadas ao fornecedor. Mantenha os dados em um arquivo estruturado e gere o Markdown a partir dele, para poder verificar por script que:

- todo tópico consumido tem produtor, e tem só um;
- todo endpoint do fornecedor existe na especificação oficial (`scripts/listar_openapi.py`) **e** aceita o campo que você precisa mudar. O caminho existir não basta: confira o corpo da requisição.

## Segurança

- Não digite nem grave chaves de API. Se o usuário colar uma no chat, não a use e recomende revogá-la; prefira o login OAuth do MCP.
- Não envie nomes de sistemas internos ou dados do usuário em buscas na internet. Pesquise pelo produto do fornecedor.
