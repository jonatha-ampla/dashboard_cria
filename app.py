import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Agências", layout="wide")

# Carregamento dos dados (substitua pelo seu arquivo real)
df = pd.read_excel("shortlist_criape_completo.xlsx")


# ========================
# FILTROS
# ========================
st.sidebar.title("Filtros")
agencias = st.sidebar.multiselect("Agências", df["agencia"].unique())
anunciantes = st.sidebar.multiselect("Anunciantes", df["anunciante"].unique())

df_filtrado = df.copy()

if agencias:
    df_filtrado = df_filtrado[df_filtrado["agencia"].isin(agencias)]

if anunciantes:
    df_filtrado = df_filtrado[df_filtrado["anunciante"].isin(anunciantes)]

# ========================
# MÉTRICAS GERAIS
# ========================
total_agencias = df_filtrado["agencia"].nunique()
total_pecas = df_filtrado.shape[0]
total_anunciantes = df_filtrado["anunciante"].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("Total de Agências", total_agencias)
col2.metric("Total Geral de Peças", total_pecas)
col3.metric("Total de Anunciantes", total_anunciantes)

# ========================
# ANÁLISE POR AGÊNCIA
# ========================
agencias_group = df_filtrado.groupby("agencia").size().reset_index(name="Total Peças")
agencias_group["% Participação"] = (agencias_group["Total Peças"] / total_pecas) * 100

# Gráficos lado a lado
colA, colB = st.columns(2)

# Gráfico de rosca
fig_rosca = px.pie(
    agencias_group,
    names="agencia",
    values="Total Peças",
    hole=0.55,
    title="Participação de Peças por Agência",
)
colA.plotly_chart(fig_rosca, use_container_width=True)

# Gráfico de barras horizontais
fig_bar = px.bar(
    agencias_group.sort_values("Total Peças"),
    x="Total Peças",
    y="agencia",
    orientation="h",
    title="Total de Peças por Agência",
    text="Total Peças"
)
fig_bar.update_traces(textposition="outside")
colB.plotly_chart(fig_bar, use_container_width=True)

# ========================
# TABELA
# ========================
st.subheader("Detalhamento por Agência")
st.dataframe(agencias_group.style.format({"% Participação": "{:.2f}%"}), use_container_width=True)

st.markdown("---")
st.subheader("Análise por Anunciante")

anunciantes_group = df_filtrado.groupby("anunciante").size().reset_index(name="Total Peças")
anunciantes_group["% Participação"] = (anunciantes_group["Total Peças"] / total_pecas) * 100

colC, colD = st.columns(2)

# Gráfico de barras horizontais por anunciante
fig_bar_anunc = px.bar(
    anunciantes_group.sort_values("Total Peças"), 
    x="Total Peças", 
    y="anunciante",
    orientation="h",
    title="Total de Peças por Anunciante",
    text="Total Peças"
)
fig_bar_anunc.update_traces(textposition="outside")
colC.plotly_chart(fig_bar_anunc, use_container_width=True)

# Tabela dos anunciantes
colD.write("Detalhes por Anunciante")
colD.dataframe(
    anunciantes_group.style.format({"% Participação": "{:.2f}%"}),
    use_container_width=True
)
