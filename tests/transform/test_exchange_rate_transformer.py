import datetime

import pandas as pd
import pytest

from src.transform.exchange_rates.exchange_rate_transformer import (
    ExchangeRateTransformer
)


@pytest.fixture
def df_crudo():
    """
    DataFrame de entrada estándar para los tests.
    """
    return pd.DataFrame(
        {
            "fecha": ["2026-06-18T04:00:00.000Z"],
            "valor": [883.46]
        }
    )


@pytest.fixture
def df_desordenado():
    """
    DataFrame con fechas en orden inverso.
    """
    return pd.DataFrame(
        {
            "fecha": [
                "2026-06-19T04:00:00.000Z",
                "2026-06-18T04:00:00.000Z"
            ],
            "valor": [
                884.10,
                883.46
            ]
        }
    )


def test_fecha_se_convierte_a_date(df_crudo):
    """
    Verifica que la columna fecha se convierte a datetime.date.
    """

    # Arrange
    transformer = ExchangeRateTransformer()

    # Act
    df_resultado = transformer.transform(df_crudo)

    # Assert
    assert isinstance(
        df_resultado["fecha"].iloc[0],
        datetime.date
    )


def test_columna_se_renombra_a_valor_usd_clp(df_crudo):
    """
    Verifica que la columna valor se renombra a valor_usd_clp.
    """

    # Arrange
    transformer = ExchangeRateTransformer()

    # Act
    df_resultado = transformer.transform(df_crudo)

    # Assert
    assert "valor_usd_clp" in df_resultado.columns
    assert "valor" not in df_resultado.columns


def test_registros_ordenados_por_fecha(df_desordenado):
    """
    Verifica que los registros quedan ordenados por fecha ascendente.
    """

    # Arrange
    transformer = ExchangeRateTransformer()

    # Act
    df_resultado = transformer.transform(df_desordenado)

    # Assert
    assert (
        df_resultado["fecha"].iloc[0]
        == datetime.date(2026, 6, 18)
    )