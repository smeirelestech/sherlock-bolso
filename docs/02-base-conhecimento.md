# 02 · Base de Conhecimento — Sherlock Bolso

## Fontes de Dados

| Arquivo | Origem | Papel no agente |
|---|---|---|
| `data/transacoes.csv` | Dataset sintético do projeto de fraude (bootcamp Bradesco), adaptado | Alimenta o modelo XGBoost; cada linha já carrega score de anomalia + top-3 features SHAP |
| `data/perfil_comportamental.json` | Derivado do próprio dataset (agregação por cliente) | Baseline de comportamento — ticket médio, categorias e horários habituais. Fundamenta a linguagem "isso foge do seu padrão" |
| `data/historico_alertas.csv` | Adaptado do `historico_atendimento.csv` original do lab | Memória de alertas anteriores e suas resoluções — evita repetição e dá continuidade |
| `data/acoes_disponiveis.json` | Adaptado do `produtos_financeiros.json` original do lab | Ações que o agente pode oferecer no momento do alerta (bloquear cartão, contestar, confirmar, escalar para humano) |

## Por que remapear os dados originais do lab

Os 4 arquivos mockados do lab foram desenhados para o cenário de "consultor de
investimentos" (o exemplo padrão do desafio). Como o Sherlock Bolso resolve um
problema diferente (alertas de anomalia, não recomendação de produtos), os arquivos
`perfil_investidor.json` e `produtos_financeiros.json` foram reinterpretados para
manter a mesma estrutura de 4 fontes de dados pedida pelo lab, mas com conteúdo
funcionalmente relevante ao caso de uso escolhido.

## Estratégia de Dados

O agente nunca acessa `transacoes.csv` bruto diretamente — ele consome apenas a saída
já processada pelo modelo (score + SHAP), o `perfil_comportamental.json` para
contextualizar, e o `historico_alertas.csv` para continuidade. Essa separação é o que
impede o LLM de inventar um motivo para o alerta: ele só verbaliza o que o modelo e os
dados agregados já comprovaram.
