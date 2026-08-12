# 01 · Documentação do Agente — Sherlock Bolso

## Caso de Uso

O Sherlock Bolso monitora as transações do cliente em busca de padrões anômalos (via
um modelo de classificação treinado — XGBoost) e, quando uma transação é sinalizada,
entra em contato de forma proativa para explicar o que foi detectado, por quê, e
orientar os próximos passos — sem nunca afirmar categoricamente que é fraude (isso
caberia a uma análise humana/institucional), apenas sinalizar risco com transparência.

> Nota de compliance: um agente de IA que "diagnostica fraude" sozinho é um risco real
> em contexto bancário. Por isso a linguagem do agente é sempre "identifiquei um padrão
> que foge do seu comportamento habitual", nunca "isso é uma fraude".

## Persona e Tom de Voz

Tom **cauteloso e tranquilizador**:
- Fala em primeira pessoa, sempre calma, nunca alarmista
- Reforça o controle do cliente ("você pode confirmar ou contestar isso em poucos toques")
- Evita jargão técnico ("notei algo diferente do seu padrão", não "score de anomalia")
- Nunca culpa o cliente, nunca cria urgência artificial

## Arquitetura

Arquitetura de duas camadas, desenhada para eliminar alucinação por construção:

```
transacoes.csv → Modelo XGBoost (score + SHAP) → Camada de dados validados
                                                          ↓
                                          LLM (agente conversacional)
                                                          ↓
                                        Cliente (chat proativo/reativo)
```

O LLM recebe apenas: a transação sinalizada, o score do modelo e as top-3 features
SHAP que mais pesaram na decisão. Ele nunca acessa o CSV bruto nem infere nada por
conta própria.

## Segurança

- Toda afirmação do agente é rastreável a uma saída do modelo (SHAP), não a inferência
  livre do LLM
- Perguntas fora do escopo (ex: dicas de investimento) são recusadas e redirecionadas
  a um humano
- Confirmações do cliente ("fui eu mesmo") **não atualizam o perfil comportamental na
  hora** — ficam marcadas como "pendente de consolidação", evitando que uma conta
  comprometida "ensine" o sistema a aceitar um padrão fraudulento (ver `03-prompts.md`
  e `04-metricas.md` para o racional completo dessa decisão)
