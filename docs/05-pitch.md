# 05 · Pitch — Sherlock Bolso

Roteiro para um pitch de ~3 minutos (elevator pitch). Marcações de tempo são um guia,
ajuste ao seu ritmo de fala.

---

**[0:00 – 0:30] O problema**

> "Hoje, quando um banco detecta uma transação suspeita, o cliente recebe uma
> mensagem genérica de alerta — sem contexto, sem explicação, e às vezes com um tom
> que gera mais pânico do que segurança. Ao mesmo tempo, sistemas de detecção de
> fraude por IA são caixas-pretas: eles apontam um risco, mas não explicam por quê —
> o que é perigoso num setor onde confiança é tudo."

**[0:30 – 1:30] Como funciona**

> "O Sherlock Bolso resolve isso com uma arquitetura de duas camadas. Primeiro, um
> modelo de machine learning — XGBoost, treinado sobre dados de transações — calcula
> um score de anomalia e, com SHAP, explica exatamente quais fatores levaram àquele
> score: horário incomum, valor acima da média, categoria rara para aquele cliente.
>
> Só então entra a segunda camada: um agente conversacional que traduz esses dados
> técnicos em uma conversa natural e tranquilizadora com o cliente. Ele nunca afirma
> 'isso é fraude' — ele explica o padrão detectado, com transparência, e devolve a
> decisão para o cliente confirmar ou contestar.
>
> Um detalhe importante de segurança: quando o cliente confirma que a transação é
> dele, o sistema não atualiza o perfil de comportamento na hora. Isso evita que, numa
> conta comprometida, seja o próprio fraudador confirmando e 'ensinando' o sistema a
> aceitar aquele padrão como normal."

**[1:30 – 2:15] Por que é inovador**

> "A diferença central do Sherlock Bolso é que ele nunca alucina o motivo de um
> alerta — toda explicação vem de um dado real e auditável (SHAP), não de uma
> inferência livre do LLM. Isso resolve o maior risco de agentes de IA generativa no
> setor financeiro: dar uma explicação plausível, mas falsa.
>
> E ao mesmo tempo, ele traz o que os alertas bancários tradicionais não têm: uma
> conversa de verdade, no tom certo, que trata o cliente como alguém no controle — não
> como um suspeito."

**[2:15 – 3:00] Fechamento**

> "O Sherlock Bolso não substitui o time de segurança do banco — ele é a ponte entre
> um modelo estatístico confiável e uma experiência de cliente humana. É segurança
> com empatia, e transparência em cada alerta."

---

## Checklist antes de gravar

- [ ] Testar o app ao vivo (ou gravar tela) mostrando um alerta real do `app.py`
- [ ] Ter o diagrama de arquitetura (`assets/arquitetura.svg`) visível em algum
      momento da gravação
- [ ] Cronometrar pelo menos um ensaio antes da gravação final
