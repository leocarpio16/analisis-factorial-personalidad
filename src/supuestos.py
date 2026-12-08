"""Bloque 3: ¿tiene sentido buscar factores? KMO y prueba de esfericidad de Bartlett.

Ambas se calculan a partir de la matriz de correlaciones, así que sirven igual para
BIG5 (casos completos) que para SAPA (correlaciones por pares).
"""

import numpy as np
from scipy import stats


def correlaciones_parciales(r: np.ndarray) -> np.ndarray:
    """Correlación entre cada par de ítems descontando el efecto de los otros 48."""
    inv = np.linalg.inv(r)
    d = np.sqrt(np.diag(inv))
    p = -inv / np.outer(d, d)
    np.fill_diagonal(p, 1.0)
    return p


def kmo(r: np.ndarray) -> tuple[float, np.ndarray]:
    """KMO global y MSA por ítem (Kaiser, 1970).

    Compara las correlaciones simples con las parciales: si los ítems comparten
    factores comunes, las parciales son pequeñas y el KMO se acerca a 1.
    """
    p = correlaciones_parciales(r)
    r2, p2 = r**2, p**2
    np.fill_diagonal(r2, 0)
    np.fill_diagonal(p2, 0)
    global_ = r2.sum() / (r2.sum() + p2.sum())
    por_item = r2.sum(axis=0) / (r2.sum(axis=0) + p2.sum(axis=0))
    return float(global_), por_item


def bartlett(r: np.ndarray, n: int) -> tuple[float, int, float]:
    """Prueba de esfericidad: H0 dice que R es la identidad (los ítems no se correlacionan)."""
    p = r.shape[0]
    _, logdet = np.linalg.slogdet(r)
    chi2 = -(n - 1 - (2 * p + 5) / 6) * logdet
    gl = p * (p - 1) // 2
    return float(chi2), gl, float(stats.chi2.sf(chi2, gl))


def etiqueta_kmo(valor: float) -> str:
    """Escala de Kaiser (1974) para interpretar el KMO."""
    for corte, nombre in [(0.9, "maravilloso"), (0.8, "meritorio"), (0.7, "mediano"),
                          (0.6, "mediocre"), (0.5, "miserable")]:
        if valor >= corte:
            return nombre
    return "inaceptable"
