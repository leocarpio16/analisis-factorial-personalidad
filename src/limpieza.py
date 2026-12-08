"""Limpieza de respuestas Likert y recodificación de ítems inversos."""

import numpy as np
import pandas as pd

from src.config import LIKERT_MAX, LIKERT_MIN


def invalidos_a_nan(df: pd.DataFrame, items: list[str]) -> pd.DataFrame:
    """Marca como faltante cualquier respuesta fuera de la escala 1–5 (p. ej., el 0 de "sin respuesta")."""
    out = df.copy()
    bloque = out[items]
    out[items] = bloque.where((bloque >= LIKERT_MIN) & (bloque <= LIKERT_MAX))
    return out


def recodificar_inversos(df: pd.DataFrame, inversos: list[str]) -> pd.DataFrame:
    """Invierte la escala de los ítems inversos: x -> (min + max) - x."""
    out = df.copy()
    out[inversos] = (LIKERT_MIN + LIKERT_MAX) - out[inversos]
    return out


def correlaciones(df: pd.DataFrame, items: list[str]) -> pd.DataFrame:
    """Matriz de correlaciones de Pearson por pares (usa todos los casos disponibles en cada par)."""
    r = df[items].corr(method="pearson", min_periods=30)
    # Fuerza simetría exacta (el cálculo por pares puede dejar diferencias de redondeo).
    m = (r.to_numpy() + r.to_numpy().T) / 2
    np.fill_diagonal(m, 1.0)
    return pd.DataFrame(m, index=r.index, columns=r.columns)
