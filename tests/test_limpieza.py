"""Pruebas mínimas: escala 1–5, recodificación de inversos y simetría de la matriz.

Con datos sintéticos siempre corren; si existe data/processed/big5_limpio.csv,
también se revisa la base real.
"""

import numpy as np
import pandas as pd
import pytest

from src.config import DATOS_PROCESADOS, INVERSOS_BIG5, ITEMS_BIG5
from src.limpieza import correlaciones, invalidos_a_nan, recodificar_inversos

LIMPIO = DATOS_PROCESADOS / "big5_limpio.csv"


@pytest.fixture
def sinteticos():
    rng = np.random.default_rng(2026)
    datos = rng.integers(0, 6, size=(200, len(ITEMS_BIG5)))  # incluye ceros inválidos
    return pd.DataFrame(datos, columns=ITEMS_BIG5)


def test_items_en_rango(sinteticos):
    limpio = invalidos_a_nan(sinteticos, ITEMS_BIG5)
    valores = limpio[ITEMS_BIG5].stack().dropna()
    assert valores.between(1, 5).all()


def test_inversos_recodificados(sinteticos):
    limpio = invalidos_a_nan(sinteticos, ITEMS_BIG5)
    rec = recodificar_inversos(limpio, INVERSOS_BIG5)
    # 1 <-> 5, 2 <-> 4, 3 se queda igual
    assert ((rec[INVERSOS_BIG5] + limpio[INVERSOS_BIG5]) == 6).where(limpio[INVERSOS_BIG5].notna(), True).all().all()
    otros = [c for c in ITEMS_BIG5 if c not in INVERSOS_BIG5]
    pd.testing.assert_frame_equal(rec[otros], limpio[otros])


def test_correlaciones_simetricas(sinteticos):
    r = correlaciones(invalidos_a_nan(sinteticos, ITEMS_BIG5), ITEMS_BIG5)
    assert np.allclose(r.to_numpy(), r.to_numpy().T)
    assert np.allclose(np.diag(r.to_numpy()), 1.0)


@pytest.mark.skipif(not LIMPIO.exists(), reason="todavía no hay base limpia")
def test_base_real():
    df = pd.read_csv(LIMPIO)
    assert df[ITEMS_BIG5].stack().dropna().between(1, 5).all()
    # Tras recodificar, todos los ítems de un rasgo deben correlacionar positivamente en promedio.
    r = correlaciones(df, ITEMS_BIG5)
    for rasgo in "ENACO":
        cols = [c for c in ITEMS_BIG5 if c.startswith(rasgo)]
        sub = r.loc[cols, cols].to_numpy()
        assert (sub[np.triu_indices(len(cols), 1)] > 0).mean() > 0.9, rasgo


SAPA_LIMPIO = DATOS_PROCESADOS / "sapa_limpio.csv"


@pytest.mark.skipif(not SAPA_LIMPIO.exists(), reason="todavía no hay base limpia de SAPA")
def test_sapa_real():
    df = pd.read_csv(SAPA_LIMPIO)
    assert df[ITEMS_BIG5].stack().dropna().between(1, 6).all()
    # Con neuroticismo alineado, los ítems de cada rasgo correlacionan positivamente entre sí.
    r = correlaciones(df, ITEMS_BIG5)
    for rasgo in "ENACO":
        cols = [c for c in ITEMS_BIG5 if c.startswith(rasgo)]
        sub = r.loc[cols, cols].to_numpy()
        assert (sub[np.triu_indices(len(cols), 1)] > 0).mean() > 0.9, rasgo


def test_suavizado_da_matriz_valida():
    from src.replicacion import es_definida_positiva, suavizar

    # Matriz "imposible": tres variables con correlaciones incompatibles entre sí.
    r = np.array([[1, 0.9, -0.9], [0.9, 1, 0.9], [-0.9, 0.9, 1.0]])
    assert not es_definida_positiva(r)[0]
    s = suavizar(r)
    assert es_definida_positiva(s)[0]
    assert np.allclose(np.diag(s), 1) and np.allclose(s, s.T)
