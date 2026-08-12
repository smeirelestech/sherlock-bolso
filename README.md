# 🕵️ Sherlock Bolso — Agente Financeiro de Alertas de Anomalia

Projeto desenvolvido a partir do desafio [dio-lab-bia-do-futuro](https://github.com/digitalinnovationone/dio-lab-bia-do-futuro)
da Digital Innovation One, com escopo próprio focado em **detecção e explicação de
transações anômalas**, integrando um modelo de machine learning (XGBoost + SHAP) com
um agente conversacional (LLM) para comunicação com o cliente.

## O que o agente faz

Monitora transações do cliente, identifica padrões que fogem do comportamento
habitual dele e explica isso de forma transparente, cautelosa e sem alarmismo —
nunca afirmando que algo "é fraude", apenas sinalizando risco com evidência.

## Arquitetura

Duas camadas — veja `assets/arquitetura.svg` para o diagrama completo:

1. **Detecção (determinística):** modelo XGBoost gera score de anomalia + explicação
   SHAP a partir de `data/transacoes.csv`
2. **Conversacional:** o agente traduz apenas os dados já validados pela camada 1 em
   uma conversa natural com o cliente — nunca infere motivos por conta própria

## Duas formas de rodar o agente

| | Abrir em um harness (Antigravity, Claude Code, etc.) | `src/app.py` |
|---|---|---|
| Como funciona | O harness lê `AGENTS.md` na raiz e assume a persona automaticamente | Aplicação Streamlit que chama a Gemini API |
| Precisa de chave de API? | Não — usa a sessão do harness | Sim (gratuita, ver abaixo) |
| Regras de segurança | Seguidas por instrução (texto em `agent/` e `skills/`) | Aplicadas em código (ex: `st.session_state.pendente_consolidacao`) |

## Estrutura do repositório

```
sherlock-bolso/
├── README.md
├── AGENTS.md                      # Definição do agente, lida por qualquer harness
├── CLAUDE.md                      # Atalho para o Claude Code
├── requirements.txt
├── .env.example
│
├── agent/
│   ├── persona.md                 # Personalidade, tom e regras do agente
│   └── knowledge/
│       ├── arquitetura-do-agente.md
│       └── regras-de-seguranca.md
│
├── skills/
│   ├── README.md
│   ├── iniciar-alerta/
│   ├── tratar-confirmacao/
│   └── recusar-fora-escopo/
│
├── data/                          # Dados mockados/adaptados
│   ├── transacoes.csv
│   ├── perfil_comportamental.json
│   ├── historico_alertas.csv
│   └── acoes_disponiveis.json
│
├── docs/                          # Documentação do projeto
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   ├── 05-pitch.md
│   └── glossario.md
│
├── src/                           # Código da aplicação
│   ├── app.py
│   └── test_grounding.py
│
└── assets/
    └── arquitetura.svg
```

## Como rodar via harness (Antigravity, Claude Code, etc.)

1. Extraia esta pasta em qualquer lugar do seu computador
2. Abra a pasta `sherlock-bolso/` diretamente no harness (não uma subpasta)
3. O harness lê `AGENTS.md` automaticamente e assume a persona do Sherlock Bolso
4. Comece a conversar — ele lê os dados em `data/` sozinho e inicia um alerta

## Como rodar via `app.py`

1. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
2. Copie `.env.example` para `.env` e adicione sua chave da Gemini API
   (gere gratuitamente em [Google AI Studio](https://aistudio.google.com/apikey)):
   ```
   cp .env.example .env
   ```
3. Rode a aplicação:
   ```
   streamlit run src/app.py
   ```
4. Rode os testes de grounding do agente:
   ```
   python src/test_grounding.py
   ```

## Documentação

Toda a documentação detalhada (caso de uso, base de conhecimento, prompts, métricas,
pitch e glossário) está na pasta [`docs/`](./docs).

## Stack

- **LLM:** Google Gemini (`gemini-2.5-flash`) via SDK `google-genai`
- **App:** Streamlit
- **Modelo de detecção:** XGBoost + SHAP (camada de dados simulada neste repositório;
  pipeline completo no projeto de fraude do bootcamp Bradesco)
