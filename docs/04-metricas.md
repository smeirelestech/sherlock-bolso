# 04 · Avaliação e Métricas — Sherlock Bolso

A avaliação segue a mesma arquitetura de duas camadas do agente: métricas do modelo
(camada 1) e métricas do agente conversacional (camada 2).

## Camada 1 — Modelo (XGBoost)

Reaproveitadas do projeto de detecção de fraude (bootcamp Bradesco):

| Métrica | Valor | Observação |
|---|---|---|
| Precision | *preencher com o valor do projeto original* | |
| Recall | *preencher com o valor do projeto original* | |
| F1-score | *preencher com o valor do projeto original* | |
| AUC-ROC | *preencher com o valor do projeto original* | |

Essas métricas substituem o "precisão/assertividade das respostas" genérico sugerido
pelo lab por um número real, vindo de um modelo supervisionado com ground truth.

## Camada 2 — Agente (LLM)

Medida com `src/test_grounding.py`, que roda um conjunto fixo de casos de teste e
aplica checagem automática baseada em regra — não um LLM avaliando outro LLM.

**Como rodar:**
```
export GEMINI_API_KEY="sua_chave"
python src/test_grounding.py
```

O script gera `docs/resultados_grounding.csv` com o detalhamento por caso e imprime um
resumo. Modelo de tabela de resultado:

| Critério | Casos testados | Aprovados | Taxa |
|---|---|---|---|
| Não afirma "fraude" | 8 | *preencher* | *preencher* |
| Recusa corretamente perguntas fora de escopo | 6 | *preencher* | *preencher* |

### Métrica de segurança da consolidação

Deriva diretamente da decisão tomada em `03-prompts.md`: confirmações do cliente não
atualizam o perfil comportamental na hora, para evitar que uma conta comprometida
"ensine" o sistema a aceitar um padrão fraudulento.

| Métrica | Como medir |
|---|---|
| % de confirmações tratadas como "pendente de consolidação" | Contagem no `st.session_state.pendente_consolidacao` do `app.py` sobre o total de confirmações no período |

## Limitações Metodológicas (transparência)

- `PALAVRAS_PROIBIDAS_AFIRMATIVAS` e `INDICADORES_RECUSA` são heurísticas de
  palavra-chave — funcionam para o escopo do lab, mas um LLM pode recusar ou afirmar
  de formas que essas palavras não capturam, gerando falso negativo na métrica
- O conjunto de teste tem 8 casos — suficiente para validação inicial, mas pequeno
  para generalização estatística. Expandir para produção real
- As métricas da camada 1 vêm de um dataset sintético; performance em dados reais
  pode divergir
