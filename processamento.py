"""Leitura e cálculo dos dados financeiros, separados da interface."""
import io

import pandas as pd


def ler_arquivo(arquivo, nome):
    """Lê um .txt separado por vírgulas ou um .xlsx, com cabeçalho na primeira linha."""
    if nome.lower().endswith(".txt"):
        return pd.read_csv(arquivo, skipinitialspace=True, encoding="utf-8-sig")
    return pd.read_excel(arquivo)


def para_numero(valor):
    """Aceita 20.0, "20,50" e "R$ 1.234,56"."""
    if isinstance(valor, str):
        valor = valor.replace("R$", "").strip()
        if "," in valor:
            valor = valor.replace(".", "").replace(",", ".")
    return pd.to_numeric(valor, errors="coerce")


def preparar(df):
    if "Valor" not in df.columns:
        raise ValueError("O arquivo precisa de uma coluna chamada 'Valor'.")
    df = df.copy()
    df["Valor"] = df["Valor"].map(para_numero).astype(float)
    return df


def para_excel(df):
    saida = io.BytesIO()
    df.to_excel(saida, index=False)
    return saida.getvalue()


def reais(valor):
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"
