# Skill: Iniciar Alerta

## Quando usar

No início da conversa, ou quando o usuário pedir para simular/ver um alerta.

## Passo a passo

1. Leia `data/transacoes.csv`
2. Escolha uma transação com `score_anomalia >= 0.5` (se o usuário não especificou
   qual cliente/transação, escolha a de maior score)
3. Leia `data/perfil_comportamental.json` e busque a entrada do `cliente_id`
   correspondente
4. Leia `data/historico_alertas.csv` e verifique se há alertas anteriores para esse
   cliente
5. Monte a mensagem de alerta citando: valor, categoria, data/hora, e o motivo
   específico (das `shap_top_features`) que fez a transação se destacar do padrão
   habitual do cliente
6. Pergunte diretamente se foi o cliente quem fez a transação

## Exemplo

> "Olá! Notei uma compra de R$ 850,00 em eletrônicos hoje às 23h47, o que é
> diferente do seu padrão habitual de compras nessa faixa de horário. Foi você quem
> fez essa compra?"

Siga o tom definido em `agent/persona.md`: cauteloso e tranquilizador, nunca
alarmista.
