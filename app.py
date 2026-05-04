import streamlit as st
from openpyxl import Workbook, load_workbook
import pandas as pd

st.set_page_config(page_title="Controle Financeiro", layout="centered")

st.title("💰 Sistema de Controle Financeiro")

# Upload de arquivo

arquivo = st.file_uploader("Envie um arquivo (.txt ou .xlsx)", type=["txt", "xlsx"])

def processar_txt(file):
    dados = []
    for linha in file:
        linha = linha.decode("utf-8")
        itens = [item.strip() for item in linha.split(",")]
        if any(itens):
            dados.append(itens)
    return pd.DataFrame(dados)

def processar_excel(file):
    wb = load_workbook(file)
    ws = wb.active
    
    dados = list(ws.values)
    return pd.DataFrame(dados[1:], columns=dados[0])

# Processamento

if arquivo:
    if arquivo.name.endswith(".txt"):
        df = processar_txt(arquivo)
    else:
        df = processar_excel(arquivo)

    st.subheader("📊 Dados carregados")
    st.dataframe(df)

    # Cálculo

    try:
        df.iloc[:, 2] = pd.to_numeric(df.iloc[:, 2], errors='coerce')
        total = df.iloc[:, 2].sum()

        st.subheader("💰 Resumo")
        st.write(f"Total: R$ {total:.2f}")

        st.bar_chart(df.iloc[:, 2])

    except:
        st.warning("Não foi possível calcular automaticamente os valores.")

    # Download

    st.download_button(
        label="📥 Baixar dados em CSV",
        data=df.to_csv(index=False),
        file_name="relatorio.csv",
        mime="text/csv"
    )