"""Corre el análisis por bloques: python -m src.pipeline 1 2 3 ..."""

import sys

import numpy as np
import pandas as pd

from src import resultados
from src.config import (DATOS_PROCESADOS, INVERSOS_BIG5, ITEMS_BIG5, ITEMS_ES,
                        LIKERT_MAX, LIKERT_MAX_SAPA, RASGOS)
from src.datos import cargar_big5, cargar_sapa, mapa_sapa, textos_codebook
from src.limpieza import invalidos_a_nan, n_por_pares, recodificar_inversos

MAPA = DATOS_PROCESADOS / "mapa_items.csv"
BIG5_LIMPIO = DATOS_PROCESADOS / "big5_limpio.csv"
SAPA_LIMPIO = DATOS_PROCESADOS / "sapa_limpio.csv"


def bloque1():
    """Datos: lectura, mapeo SAPA <-> BIG5 y textos en español."""
    big5 = cargar_big5()
    mapa = mapa_sapa()
    ingles = textos_codebook()
    mapa["rasgo"] = mapa.codigo.str[0].map(RASGOS)
    mapa["inverso"] = mapa.codigo.isin(INVERSOS_BIG5)
    mapa["texto_en"] = mapa.codigo.map(ingles)
    mapa["texto_es"] = mapa.codigo.map(ITEMS_ES)

    # La clave de SAPA debe coincidir con la de BIG5, salvo que SAPA puntúa estabilidad (signo opuesto en N).
    signo_big5 = np.where(mapa.inverso, -1, 1)
    esperado = np.where(mapa.escala_sapa == "IPIP50EmoSt", -signo_big5, signo_big5)
    assert (mapa.signo_sapa.to_numpy() == esperado).all(), "las claves de SAPA y BIG5 no coinciden"
    mapa.to_csv(MAPA, index=False)

    sapa = cargar_sapa(mapa)
    resultados.guardar("datos", {
        "big5_n_crudo": len(big5),
        "big5_columnas": len(big5.columns),
        "sapa_n_crudo": len(sapa),
        "sapa_items_totales": 696,
        "n_items": len(ITEMS_BIG5),
        "n_inversos": len(INVERSOS_BIG5),
        "claves_coinciden": True,
    })
    print(f"BIG5: {big5.shape}; SAPA (50 ítems): {sapa.shape}; mapeo en {MAPA.name}")


def bloque2():
    """Limpieza: inválidos, personas sin variación, recodificación y descriptivos."""
    # --- BIG5 ---
    big5 = cargar_big5()
    n0 = len(big5)
    b = invalidos_a_nan(big5, ITEMS_BIG5, LIKERT_MAX)
    con_faltantes = int(b[ITEMS_BIG5].isna().any(axis=1).sum())
    b = b.dropna(subset=ITEMS_BIG5)
    # Quien contesta lo mismo en los 50 ítems no está leyendo (hay ítems inversos).
    sin_variacion = b[ITEMS_BIG5].std(axis=1) == 0
    n_planos = int(sin_variacion.sum())
    b = b[~sin_variacion]
    crudo_b = b.copy()
    b = recodificar_inversos(b, INVERSOS_BIG5, LIKERT_MAX)
    b.to_csv(BIG5_LIMPIO, index=False)

    edad = b.age.where(b.age.between(13, 100))
    genero = b.gender.map({1: "Hombre", 2: "Mujer", 3: "Otro"}).value_counts(normalize=True)

    # --- SAPA ---
    mapa = pd.read_csv(MAPA)
    sapa = cargar_sapa(mapa)
    s0 = len(sapa)
    s = invalidos_a_nan(sapa, ITEMS_BIG5, LIKERT_MAX_SAPA)
    contestados = s[ITEMS_BIG5].notna().sum(axis=1)
    s = s[contestados >= 2]  # con menos de dos respuestas no aporta a ninguna correlación
    s = recodificar_inversos(s, INVERSOS_BIG5, LIKERT_MAX_SAPA)
    s.to_csv(SAPA_LIMPIO, index=False)
    npares = n_por_pares(s, ITEMS_BIG5).to_numpy()
    fuera = npares[np.triu_indices(len(ITEMS_BIG5), 1)]

    desc = pd.DataFrame({
        "media_big5": b[ITEMS_BIG5].mean(),
        "de_big5": b[ITEMS_BIG5].std(),
        "media_big5_crudo": crudo_b[ITEMS_BIG5].mean(),
        "media_sapa": s[ITEMS_BIG5].mean(),
        "de_sapa": s[ITEMS_BIG5].std(),
        "n_sapa": s[ITEMS_BIG5].notna().sum(),
    }).round(3)
    desc.index.name = "codigo"
    desc.to_csv(DATOS_PROCESADOS / "descriptivos_items.csv")

    resultados.guardar("limpieza", {
        "big5": {
            "n_crudo": n0,
            "con_faltantes": con_faltantes,
            "sin_variacion": n_planos,
            "n_final": len(b),
            "edad_mediana": float(edad.median()),
            "edad_q1": float(edad.quantile(.25)),
            "edad_q3": float(edad.quantile(.75)),
            "pct_mujeres": float(genero.get("Mujer", 0)),
            "pct_hombres": float(genero.get("Hombre", 0)),
            "pct_ee_uu": float((b.country == "US").mean()),
            "n_paises": int(b.country.nunique()),
            "pct_ingles_nativo": float((b.engnat == 1).mean()),
        },
        "sapa": {
            "n_crudo": s0,
            "n_final": len(s),
            "items_por_persona_mediana": float(contestados[contestados >= 2].median()),
            "respuestas_por_item_min": int(s[ITEMS_BIG5].notna().sum().min()),
            "respuestas_por_item_max": int(s[ITEMS_BIG5].notna().sum().max()),
            "n_por_par_min": int(fuera.min()),
            "n_por_par_mediana": float(np.median(fuera)),
            "n_por_par_max": int(fuera.max()),
            "pct_faltante": float(s[ITEMS_BIG5].isna().mean().mean()),
        },
    })
    print(f"BIG5: {n0} -> {len(b)} (faltantes {con_faltantes}, sin variación {n_planos})")
    print(f"SAPA: {s0} -> {len(s)}; n por par {fuera.min()}–{fuera.max()} (mediana {np.median(fuera):.0f})")


def bloque3():
    """Supuestos: matriz de correlaciones, KMO y Bartlett (BIG5)."""
    from src import graficas
    from src.limpieza import correlaciones
    from src.supuestos import bartlett, etiqueta_kmo, kmo

    b = pd.read_csv(BIG5_LIMPIO)
    r = correlaciones(b, ITEMS_BIG5)
    r.to_csv(DATOS_PROCESADOS / "r_big5.csv")
    m = r.to_numpy()
    k, msa = kmo(m)
    chi2, gl, p = bartlett(m, len(b))

    tri = m[np.triu_indices(50, 1)]
    mismo = np.array([[a[0] == c[0] for c in ITEMS_BIG5] for a in ITEMS_BIG5])[np.triu_indices(50, 1)]
    msa_s = pd.Series(msa, index=ITEMS_BIG5)
    resultados.guardar("supuestos_big5", {
        "kmo": k, "kmo_etiqueta": etiqueta_kmo(k),
        "msa_min": float(msa.min()), "msa_min_item": msa_s.idxmin(), "msa_max": float(msa.max()),
        "msa_por_item": msa_s.round(3).to_dict(),
        "bartlett_chi2": chi2, "bartlett_gl": gl, "bartlett_p": p,
        "r_media_mismo_rasgo": float(tri[mismo].mean()),
        "r_media_distinto_rasgo": float(np.abs(tri[~mismo]).mean()),
        "r_max": float(tri.max()), "pct_r_mayor_030": float((np.abs(tri) > 0.3).mean()),
    })
    graficas.correlaciones(m.copy(), k)
    print(f"KMO = {k:.3f} ({etiqueta_kmo(k)}); MSA mínimo {msa.min():.3f} ({msa_s.idxmin()}); "
          f"Bartlett chi2 = {chi2:,.0f}, gl = {gl}, p = {p:.2g}")
    print(f"r media mismo rasgo = {tri[mismo].mean():.3f}; |r| media distinto rasgo = {np.abs(tri[~mismo]).mean():.3f}")


def bloque4():
    """Número de factores: scree plot, Kaiser y análisis paralelo (BIG5)."""
    from src import graficas
    from src.n_factores import cuantos_superan, kaiser, map_velicer, paralelo, reducida, valores_propios

    r = pd.read_csv(DATOS_PROCESADOS / "r_big5.csv", index_col=0).to_numpy()
    n = len(pd.read_csv(BIG5_LIMPIO, usecols=["E1"]))
    vp = valores_propios(r)
    vp_red = valores_propios(reducida(r))
    azar, azar_red = paralelo(n, r.shape[0], iteraciones=100)
    k_kaiser = kaiser(vp)
    k_par = cuantos_superan(vp, azar)
    k_par_fa = cuantos_superan(vp_red, azar_red)
    k_map, promedios_map = map_velicer(r)
    # Codo: el mayor salto relativo entre valores propios consecutivos (después del primero).
    k_codo = int(np.argmax(vp[1:10] / vp[2:11])) + 2
    resultados.guardar("n_factores_big5", {
        "valores_propios": vp[:15].round(4), "valores_propios_reducida": vp_red[:15].round(4),
        "azar_p95": azar[:15].round(4), "azar_p95_reducida": azar_red[:15].round(4),
        "kaiser": k_kaiser, "paralelo_componentes": k_par, "paralelo_factores": k_par_fa,
        "map": k_map, "map_promedios": promedios_map[:12].round(5), "codo": k_codo,
        "var_explicada_5_pc": float(vp[:5].sum() / len(vp)),
        "iteraciones": 100,
    })
    graficas.scree(vp, azar, {"codo del scree": k_codo, "MAP de Velicer": k_map, "paralelo": k_par, "Kaiser": k_kaiser}, 5)
    print(f"Valores propios: {np.round(vp[:8], 2)}")
    print(f"Kaiser: {k_kaiser}; paralelo (componentes): {k_par}; paralelo (factores, SMC): {k_par_fa}; MAP: {k_map}; codo: {k_codo}")


BLOQUES = {"1": bloque1, "2": bloque2, "3": bloque3, "4": bloque4}

if __name__ == "__main__":
    for b in sys.argv[1:] or BLOQUES:
        BLOQUES[b]()
