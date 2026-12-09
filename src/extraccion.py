"""Bloque 5: extracción por ejes principales iterados, rotación y ordenamiento de factores."""

import numpy as np
import pandas as pd
from factor_analyzer.rotator import Rotator
from scipy.optimize import linear_sum_assignment

from src.config import ITEMS_BIG5, RASGOS


def ejes_principales(r: np.ndarray, k: int, tol: float = 1e-6, max_iter: int = 1000):
    """Ejes principales iterados (como psych::fa con fm = "pa").

    1. Pone en la diagonal de R una estimación de la comunalidad (al inicio, la SMC).
    2. Saca los k primeros vectores propios de esa matriz reducida: esas son las cargas.
    3. Recalcula las comunalidades con las cargas y repite hasta que dejan de cambiar.
    """
    h2 = 1 - 1 / np.diag(np.linalg.inv(r))
    for it in range(1, max_iter + 1):
        rr = r.copy()
        np.fill_diagonal(rr, h2)
        val, vec = np.linalg.eigh(rr)
        orden = np.argsort(val)[::-1][:k]
        cargas = vec[:, orden] * np.sqrt(np.clip(val[orden], 0, None))
        nuevo = (cargas**2).sum(axis=1)
        if np.max(np.abs(nuevo - h2)) < tol:
            h2 = nuevo
            break
        h2 = nuevo
    return cargas, h2, it


def rotar(cargas: np.ndarray, metodo: str):
    """Rota las cargas. Con promax (oblicua) también regresa Φ, la correlación entre factores."""
    rot = Rotator(method=metodo)
    patron = rot.fit_transform(cargas)
    phi = getattr(rot, "phi_", None)
    if phi is None:
        phi = np.eye(cargas.shape[1])
    return patron, phi


def ordenar_por_rasgo(patron: np.ndarray, phi: np.ndarray, items=ITEMS_BIG5):
    """Asigna a cada factor el rasgo cuyos ítems cargan más en él, y voltea el signo si hace falta.

    Así el factor 1 siempre es Extraversión, el 2 Neuroticismo, etc., y la mayoría de sus
    cargas son positivas. Los factores que no corresponden a ningún rasgo van al final.
    """
    k = patron.shape[1]
    letras = np.array([c[0] for c in items])
    # Carga absoluta media de los ítems de cada rasgo en cada factor; asignación óptima (húngaro).
    afinidad = np.array([[np.abs(patron[letras == l, j]).mean() for j in range(k)] for l in RASGOS])
    filas, cols = linear_sum_assignment(-afinidad)
    asignado = dict(zip(filas, cols))
    usados = set(cols)
    orden = [asignado[i] for i in range(min(5, k))] + [j for j in range(k) if j not in usados]
    patron, phi = patron[:, orden], phi[np.ix_(orden, orden)]
    nombres = [list(RASGOS.values())[i] for i in range(min(5, k))] + [f"Factor {j + 1}" for j in range(5, k)]
    # Signo: que la suma de las cargas de los ítems de su rasgo sea positiva.
    signos = np.ones(k)
    for j in range(k):
        clave = letras == list(RASGOS)[j] if j < 5 else np.abs(patron[:, j]) == np.abs(patron[:, j]).max()
        signos[j] = np.sign(patron[clave, j].sum()) or 1
    patron = patron * signos
    phi = phi * np.outer(signos, signos)
    return pd.DataFrame(patron, index=items, columns=nombres), pd.DataFrame(phi, index=nombres, columns=nombres)


def congruencia(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Coeficiente de congruencia de Tucker entre columnas correspondientes de dos matrices de cargas."""
    return (a * b).sum(axis=0) / np.sqrt((a**2).sum(axis=0) * (b**2).sum(axis=0))


def resumen_ajuste(r: np.ndarray, cargas: np.ndarray, phi: np.ndarray) -> dict:
    """Residuos: diferencia entre R y la matriz que reproduce el modelo (fuera de la diagonal)."""
    reproducida = cargas @ phi @ cargas.T
    res = (r - reproducida)[np.triu_indices(r.shape[0], 1)]
    return {"rmsr": float(np.sqrt(np.mean(res**2))), "pct_residuos_mayor_005": float((np.abs(res) > 0.05).mean())}
