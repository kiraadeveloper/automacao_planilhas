import streamlit as st

from processamento import ler_arquivo, para_excel, preparar, reais

st.set_page_config(page_title="Controle Financeiro", layout="centered")
st.title("💰 Sistema de Controle Financeiro")

arquivo = st.file_uploader("Envie um arquivo (.txt ou .xlsx)", type=["txt", "xlsx"])

if not arquivo:
    st.info("O arquivo precisa ter uma coluna 'Valor'. Veja o exemplo em anotações.txt.")
    st.stop()

try:
    df = preparar(ler_arquivo(arquivo, arquivo.name))
except Exception as erro:
    st.error(f"Não foi possível ler o arquivo: {erro}")
    st.stop()

if "Status" in df.columns:
    opcoes = sorted(df["Status"].dropna().astype(str).unique())
    escolhidos = st.multiselect("Status", opcoes, default=opcoes)
    df = df[df["Status"].isna() | df["Status"].astype(str).isin(escolhidos)]

st.subheader("💰 Resumo")
colunas = st.columns(3)
colunas[0].metric("Total", reais(df["Valor"].sum()))
if "Status" in df.columns:
    colunas[1].metric("Pendente", reais(df.loc[df["Status"] == "Pendente", "Valor"].sum()))
    colunas[2].metric("Pago", reais(df.loc[df["Status"] == "Pago", "Valor"].sum()))

invalidos = int(df["Valor"].isna().sum())
if invalidos:
    st.warning(f"{invalidos} linha(s) sem valor válido ficaram fora do total.")

st.subheader("📊 Dados")
st.dataframe(df, hide_index=True)

if "Fornecedor" in df.columns:
    st.subheader("Gastos por fornecedor")
    st.bar_chart(df.groupby("Fornecedor")["Valor"].sum())

st.download_button("📥 Baixar CSV", df.to_csv(index=False).encode("utf-8-sig"), "relatorio.csv", "text/csv")
st.download_button(
    "📥 Baixar Excel",
    para_excel(df),
    "relatorio.xlsx",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)
