"""Bloque 4: ¿cuántos factores? Valores propios, criterio de Kaiser y análisis paralelo de Horn."""

import numpy as np


def valores_propios(r: np.ndarray) -> np.ndarray:
    return np.sort(np.linalg.eigvalsh(r))[::-1]


def reducida(r: np.ndarray) -> np.ndarray:
    """Matriz reducida de ejes principales: comunalidades iniciales (SMC) en la diagonal."""
    smc = 1 - 1 / np.diag(np.linalg.inv(r))
    rr = r.copy()
    np.fill_diagonal(rr, smc)
    return rr


def kaiser(vp: np.ndarray) -> int:
    """Número de valores propios mayores que 1."""
    return int((vp > 1).sum())


def paralelo(n: int, p: int, iteraciones: int = 100, percentil: float = 95, semilla: int = 2026):
    """Valores propios de datos aleatorios del mismo tamaño (n × p) sin ninguna estructura.

    Regresa el percentil indicado de los valores propios de R y de la matriz reducida.
    Un factor se conserva solo si su valor propio real supera al de puro azar.
    """
    rng = np.random.default_rng(semilla)
    vp_r, vp_red = [], []
    for _ in range(iteraciones):
        x = rng.standard_normal((n, p))
        r = np.corrcoef(x, rowvar=False)
        vp_r.append(valores_propios(r))
        vp_red.append(valores_propios(reducida(r)))
    return np.percentile(vp_r, percentil, axis=0), np.percentile(vp_red, percentil, axis=0)


def cuantos_superan(real: np.ndarray, azar: np.ndarray) -> int:
    """Cuántos valores propios reales consecutivos (desde el primero) superan al azar."""
    supera = real > azar
    return int(np.argmin(supera)) if not supera.all() else len(real)


def map_velicer(r: np.ndarray, maximo: int = 20) -> tuple[int, np.ndarray]:
    """Prueba MAP de Velicer (1976): quita m componentes y promedia las correlaciones parciales al cuadrado.

    El número de factores es el m que deja la menor correlación parcial promedio:
    a partir de ahí, quitar más componentes ya no elimina variación común.
    """
    p = r.shape[0]
    val, vec = np.linalg.eigh(r)
    orden = np.argsort(val)[::-1]
    cargas = vec[:, orden] * np.sqrt(val[orden])
    fuera = ~np.eye(p, dtype=bool)
    promedios = [np.mean(r[fuera] ** 2)]
    for m in range(1, maximo + 1):
        parcial = r - cargas[:, :m] @ cargas[:, :m].T
        d = np.sqrt(np.diag(parcial))
        parcial = parcial / np.outer(d, d)
        promedios.append(np.mean(parcial[fuera] ** 2))
    promedios = np.array(promedios)
    return int(np.argmin(promedios)), promedios
