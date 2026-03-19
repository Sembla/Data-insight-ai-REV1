import streamlit as st
from insights import carregar_dados, gerar_kpis, responder_pergunta, gerar_resumo

st.set_page_config(page_title="Data Insight AI", layout="wide")

st.title("📊 Data Insight AI")
st.caption("Assistente para análise de dados com explicações em linguagem natural")

df = carregar_dados("data/vendas.csv")

with st.sidebar:
    st.header("Filtros")
    regioes = ["Todas"] + sorted(df["regiao"].unique().tolist())
    categorias = ["Todas"] + sorted(df["categoria"].unique().tolist())

    regiao = st.selectbox("Região", regioes)
    categoria = st.selectbox("Categoria", categorias)
    usar_llm = st.toggle("Usar OpenAI (se configurado)", value=True)

df_filtrado = df.copy()
if regiao != "Todas":
    df_filtrado = df_filtrado[df_filtrado["regiao"] == regiao]
if categoria != "Todas":
    df_filtrado = df_filtrado[df_filtrado["categoria"] == categoria]

kpis = gerar_kpis(df_filtrado)

col1, col2, col3 = st.columns(3)
col1.metric("Faturamento", f"R$ {kpis['faturamento']:,.2f}")
col2.metric("Pedidos", int(kpis["pedidos"]))
col3.metric("Ticket Médio", f"R$ {kpis['ticket_medio']:,.2f}")

st.subheader("📈 Base analisada")
st.dataframe(df_filtrado, use_container_width=True)

st.subheader("🧠 Resumo automático")
st.write(gerar_resumo(df_filtrado))

st.subheader("💬 Pergunte sobre os dados")
pergunta = st.text_input("Ex.: Qual categoria vende mais?")

if pergunta:
    resposta, modo = responder_pergunta(df_filtrado, pergunta, usar_llm=usar_llm)
    st.write(resposta)
    st.caption(f"Modo: {modo}")
