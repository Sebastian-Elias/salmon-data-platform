import datetime

import pandas as pd
import pytest

from src.transform.salmon_prices.salmon_price_transformer import (
    SalmonPriceTransformer,
)


@pytest.fixture
def df_crudo():
    return pd.DataFrame({
        "week": ["2026U20", "2026U21", "2026U22"],
        "price_nok": [77.29, 73.94, 76.29]
    })


@pytest.fixture
def df_con_nulos():
    return pd.DataFrame({
        "week": ["2026U20", "2026U21", "2026U22"],
        "price_nok": [77.29, None, 76.29]
    })


@pytest.fixture
def df_desordenado():
    return pd.DataFrame({
        "week": ["2026U22", "2026U20", "2026U21"],
        "price_nok": [76.29, 77.29, 73.94]
    })


def test_nulos_son_eliminados(df_con_nulos):
    transformer = SalmonPriceTransformer()
    df_resultado = transformer.transform(df_con_nulos)
    assert len(df_resultado) == 2


def test_week_se_convierte_a_fecha(df_crudo):
    transformer = SalmonPriceTransformer()
    df_resultado = transformer.transform(df_crudo)
    assert isinstance(df_resultado["week_start"].iloc[0], datetime.date)


def test_columna_week_es_eliminada(df_crudo):
    transformer = SalmonPriceTransformer()
    df_resultado = transformer.transform(df_crudo)
    assert "week" not in df_resultado.columns
    assert "week_start" in df_resultado.columns


def test_registros_ordenados_por_week_start(df_desordenado):
    transformer = SalmonPriceTransformer()
    df_resultado = transformer.transform(df_desordenado)
    fechas = df_resultado["week_start"].tolist()
    assert fechas == sorted(fechas)


def test_price_nok_es_numerico(df_crudo):
    transformer = SalmonPriceTransformer()
    df_resultado = transformer.transform(df_crudo)
    assert pd.api.types.is_numeric_dtype(df_resultado["price_nok"])
