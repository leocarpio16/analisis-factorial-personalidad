"""Bloque 6: replicación en SAPA con correlaciones por pares."""

import numpy as np


def es_definida_positiva(r: np.ndarray) -> tuple[bool, float]:
    """Una matriz de correlaciones válida tiene todos sus valores propios positivos."""
    minimo = float(np.linalg.eigvalsh(r).min())
    return minimo > 0, minimo


def suavizar(r: np.ndarray, tol: float = 1e-12, piso: float | None = None) -> np.ndarray:
    """Suavizado por valores propios (como psych::cor.smooth).

    Con correlaciones por pares, cada r sale de personas distintas y la matriz completa
    puede no corresponder a ningún conjunto de datos real (algún valor propio ≤ 0).
    Se suben esos valores propios a un mínimo pequeño, se reescalan para que sigan
    sumando p y se reconstruye la matriz con unos en la diagonal.
    """
    val, vec = np.linalg.eigh(r)
    piso = 100 * tol if piso is None else piso
    val = np.where(val < max(tol, piso), piso, val)
    val = val / val.sum() * len(val)
    m = vec @ np.diag(val) @ vec.T
    d = np.sqrt(np.diag(m))
    m = m / np.outer(d, d)
    return (m + m.T) / 2


def n_armonica(npares: np.ndarray) -> float:
    """Media armónica del número de personas por par: el "n efectivo" para pruebas y simulaciones."""
    fuera = npares[np.triu_indices(npares.shape[0], 1)]
    return float(len(fuera) / np.sum(1 / fuera))
