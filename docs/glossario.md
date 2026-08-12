# Glossário

Termos usados neste projeto, explicados de forma direta.

- **Agente de IA:** vai além de um chatbot que só responde perguntas — lê dados,
  segue regras e conduz uma conversa com um objetivo (aqui: alertar e esclarecer
  transações atípicas).
- **Harness:** o programa onde a conversa com o agente acontece (ex: Antigravity,
  Claude Code, Cursor). O agente é o mesmo, o harness é só a "sala" onde ele roda.
- **AGENTS.md:** arquivo padrão, na raiz do projeto, que qualquer harness lê
  automaticamente para saber quem é o agente e como ele deve se comportar.
- **Skill:** um comportamento específico do agente, descrito passo a passo (ver
  pasta `skills/`).
- **Score de anomalia:** número de 0 a 1 gerado pelo modelo XGBoost, indicando o
  quanto uma transação foge do padrão daquele cliente.
- **SHAP:** técnica que explica *por que* o modelo deu aquele score, apontando quais
  fatores (horário, valor, categoria) mais pesaram na decisão.
- **Pendente de consolidação:** status de uma confirmação do cliente que ainda não
  foi incorporada ao perfil comportamental dele, por segurança (ver
  `agent/knowledge/regras-de-seguranca.md`).
