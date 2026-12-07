"""Funções de leitura e preparação da base de NPS."""
import pandas as pd

CAMINHO_RAW = "data/raw/desafio_nps_fase_1.csv"


def carregar_base(caminho: str = CAMINHO_RAW) -> pd.DataFrame:
    """Lê o CSV bruto."""
    return pd.read_csv(caminho)


def classificar_nps(nota: float) -> str:
    """Converte a nota (0-10) na faixa clássica de NPS."""
    if nota >= 9:
        return "promotor"
    if nota >= 7:
        return "neutro"
    return "detrator"


def preparar_base(df: pd.DataFrame) -> pd.DataFrame:
    """Cria a faixa de NPS e um indicador de atraso."""
    df = df.copy()
    df["faixa_nps"] = df["nps_score"].apply(classificar_nps)
    df["teve_atraso"] = (df["delivery_delay_days"] > 0).astype(int)
    return df
