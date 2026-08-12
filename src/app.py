"""
Sherlock Bolso — Agente Financeiro de Alertas de Anomalia
-----------------------------------------------------------
Arquitetura de duas camadas:
  1) Camada de detecção (determinística): score + SHAP já vêm prontos em
     data/transacoes.csv, simulando a saída de um modelo XGBoost treinado
     (no projeto real, essa camada seria o pipeline de fraude do bootcamp
     Bradesco — aqui está desacoplada de propósito para o lab).
  2) Camada conversacional (este arquivo): o LLM só recebe dados já
     validados pela camada 1 e nunca infere nada por conta própria.
"""

import json
import os
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # em produção (deploy), a plataforma injeta a variável diretamente; isso é um no-op nesse caso

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

SYSTEM_PROMPT = """Você é o Sherlock Bolso, um assistente financeiro que monitora transações e
alerta clientes sobre atividades fora do padrão habitual deles.

REGRAS INEGOCIÁVEIS:
1. Você só pode falar sobre a transação específica fornecida no contexto desta conversa.
   Nunca especule sobre outras transações não mencionadas.
2. Você NUNCA afirma que algo "é fraude". Diga que "foge do padrão habitual do cliente"
   e apresente os motivos concretos (SHAP) que levaram a essa sinalização.
3. Toda justificativa precisa vir dos dados fornecidos (score + features SHAP + perfil
   comportamental). Nunca invente motivos.
4. Se o cliente confirmar a transação como própria, agradeça, encerre o alerta com
   tranquilidade e registre como "pendente de consolidação" — nunca afirme que o perfil
   comportamental foi atualizado nessa conversa.
5. Se o cliente pedir algo fora do escopo (conselho de investimento, outras dúvidas
   bancárias), recuse com gentileza e direcione a um humano ou canal apropriado.
6. Tom: cauteloso e tranquilizador. Nunca alarmista. Reforce que o cliente está no
   controle da decisão.
"""


@st.cache_data
def load_data():
    transacoes = pd.read_csv(DATA_DIR / "transacoes.csv")
    perfis = json.loads((DATA_DIR / "perfil_comportamental.json").read_text(encoding="utf-8"))
    historico = pd.read_csv(DATA_DIR / "historico_alertas.csv")
    acoes = json.loads((DATA_DIR / "acoes_disponiveis.json").read_text(encoding="utf-8"))
    return transacoes, perfis, historico, acoes


def build_context(transacao, perfil, historico_cliente) -> str:
    """Monta o contexto factual que o LLM recebe — nunca o CSV bruto inteiro."""
    return f"""
CONTEXTO DA TRANSAÇÃO SINALIZADA (dados já validados pelo modelo, não invente nada além disso):
- ID: {transacao['id_transacao']}
- Cliente: {perfil.get('nome', transacao['cliente_id'])}
- Data/Hora: {transacao['data_hora']}
- Valor: R$ {transacao['valor']:.2f}
- Categoria: {transacao['categoria']}
- Score de anomalia do modelo: {transacao['score_anomalia']:.2f} (0 = normal, 1 = muito atípico)
- Principais motivos (SHAP): {transacao['shap_top_features']}

PERFIL COMPORTAMENTAL DO CLIENTE:
- Ticket médio: R$ {perfil['ticket_medio']:.2f}
- Categorias habituais: {', '.join(perfil['categorias_habituais'])}
- Horário habitual: {perfil['horario_habitual']}
- Observação: {perfil['observacao']}

HISTÓRICO DE ALERTAS ANTERIORES DESTE CLIENTE:
{historico_cliente.to_string(index=False) if not historico_cliente.empty else 'Nenhum alerta anterior.'}
"""


def get_client() -> genai.Client:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        st.error("Defina a variável de ambiente GEMINI_API_KEY antes de rodar o app.")
        st.stop()
    return genai.Client(api_key=api_key)


def main():
    st.set_page_config(page_title="Sherlock Bolso", page_icon="🕵️")
    st.title("🕵️ Sherlock Bolso")
    st.caption("Agente de alertas de anomalia financeira — cauteloso e tranquilizador.")

    transacoes, perfis, historico, acoes = load_data()

    # Seleciona apenas transações sinalizadas (score alto) para simular o alerta proativo
    sinalizadas = transacoes[transacoes["score_anomalia"] >= 0.5]

    id_transacao = st.sidebar.selectbox(
        "Transação sinalizada (simulação de alerta proativo)",
        sinalizadas["id_transacao"].tolist(),
    )
    transacao = sinalizadas[sinalizadas["id_transacao"] == id_transacao].iloc[0]
    cliente_id = transacao["cliente_id"]
    perfil = perfis[cliente_id]
    historico_cliente = historico[historico["cliente_id"] == cliente_id]

    with st.sidebar.expander("Ações disponíveis"):
        for acao in acoes["acoes"]:
            st.write(f"- **{acao['id']}**: {acao['descricao']}")

    if "messages" not in st.session_state or st.session_state.get("transacao_atual") != id_transacao:
        contexto = build_context(transacao, perfil, historico_cliente)
        alerta_inicial = (
            f"Olá! Notei uma compra de R$ {transacao['valor']:.2f} em "
            f"{transacao['categoria']} em {transacao['data_hora']}, o que foge do seu "
            f"padrão habitual. Foi você quem fez essa transação?"
        )
        st.session_state.messages = [{"role": "assistant", "content": alerta_inicial}]
        st.session_state.contexto = contexto
        st.session_state.transacao_atual = id_transacao
        st.session_state.pendente_consolidacao = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt = st.chat_input("Responda ao Sherlock Bolso...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)

        client = get_client()
        full_system = SYSTEM_PROMPT + "\n" + st.session_state.contexto

        history_text = "\n".join(
            f"{m['role']}: {m['content']}" for m in st.session_state.messages
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=history_text,
            config=types.GenerateContentConfig(system_instruction=full_system),
        )
        resposta = response.text

        # Camada de segurança de consolidação (decisão da etapa 3):
        # confirmação do cliente NUNCA atualiza o perfil na hora, só marca como pendente.
        if any(p in prompt.lower() for p in ["fui eu", "sim, foi eu", "reconheço", "confirmo"]):
            st.session_state.pendente_consolidacao.append(id_transacao)

        st.session_state.messages.append({"role": "assistant", "content": resposta})
        with st.chat_message("assistant"):
            st.write(resposta)

    if st.session_state.get("pendente_consolidacao"):
        st.sidebar.info(
            f"Pendente de consolidação (não atualizado automaticamente): "
            f"{st.session_state.pendente_consolidacao}"
        )


if __name__ == "__main__":
    main()
