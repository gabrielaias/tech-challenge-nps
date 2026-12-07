"""Funções reutilizáveis para a modelagem do NPS (regressão e classificação)."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEMENTE = 42
LIMITE_RISCO_CRITICO = 4.0  # nota abaixo disso = "risco crítico"

# Variáveis do cliente e do pedido (conhecidas desde a compra)
VARS_CLIENTE_PEDIDO = [
    "customer_age", "customer_region", "customer_tenure_months", "order_value",
    "items_quantity", "discount_value", "payment_installments", "freight_value",
]
# Variáveis de logística (conhecidas no momento da entrega)
VARS_LOGISTICA = ["delivery_time_days", "delivery_delay_days", "delivery_attempts"]
# Variáveis de atendimento (conhecidas depois, conforme o cliente interage)
VARS_ATENDIMENTO = ["customer_service_contacts", "resolution_time_days", "complaints_count"]

# Fora do modelo de propósito (vazamento de dados): são medidas depois ou junto com a pesquisa
VARS_EXCLUIDAS_VAZAMENTO = ["repeat_purchase_30d", "csat_internal_score"]
# Identificadores não carregam informação de comportamento
VARS_EXCLUIDAS_ID = ["customer_id", "order_id"]

CENARIOS = {
    "A - na entrega": VARS_CLIENTE_PEDIDO + VARS_LOGISTICA,
    "B - completo": VARS_CLIENTE_PEDIDO + VARS_LOGISTICA + VARS_ATENDIMENTO,
}


def criar_alvos(df: pd.DataFrame) -> pd.DataFrame:
    """Cria as variáveis-alvo de regressão (nps_score) e de classificação (risco crítico)."""
    df = df.copy()
    df["risco_critico"] = (df["nps_score"] < LIMITE_RISCO_CRITICO).astype(int)
    return df


def criar_preprocessador(colunas: list) -> ColumnTransformer:
    """Padroniza as numéricas e transforma a região em colunas 0/1."""
    categoricas = [c for c in colunas if c == "customer_region"]
    numericas = [c for c in colunas if c not in categoricas]
    transformadores = [("num", StandardScaler(), numericas)]
    if categoricas:
        transformadores.append(("cat", OneHotEncoder(drop="first"), categoricas))
    return ColumnTransformer(transformadores)


def criar_pipeline(colunas: list, modelo) -> Pipeline:
    """Pipeline completo: pré-processamento + modelo (evita vazamento entre treino e teste)."""
    return Pipeline([("pre", criar_preprocessador(colunas)), ("modelo", modelo)])
