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


def _resolver(r, k, metodo="promax"):
    from src.extraccion import ejes_principales, ordenar_por_rasgo, rotar
    cargas0, h2, it = ejes_principales(r, k)
    patron, phi = rotar(cargas0, metodo)
    patron, phi = ordenar_por_rasgo(patron, phi)
    return patron, phi, h2, it


def _resumen_cargas(patron, corte=0.40):
    """Para cada ítem: su factor principal, si es el de su rasgo y si carga >= corte."""
    letras = [c[0] for c in patron.index]
    nombres = list(patron.columns)
    propio = [nombres[list(RASGOS).index(l)] for l in letras]
    carga_propia = np.array([patron.loc[i, f] for i, f in zip(patron.index, propio)])
    principal = patron.abs().idxmax(axis=1)
    cruzadas = (patron.abs() >= 0.30).sum(axis=1) - (np.abs(carga_propia) >= 0.30)
    return pd.DataFrame({"factor_propio": propio, "carga_propia": carga_propia,
                         "factor_principal": principal, "en_su_rasgo": principal.to_numpy() == np.array(propio),
                         "ok": (principal.to_numpy() == np.array(propio)) & (carga_propia >= corte),
                         "cruzadas_030": cruzadas}, index=patron.index)


def bloque5():
    """Extracción BIG5: ejes principales + promax (5 factores), varimax y soluciones de 6 y 7."""
    from src import graficas
    from src.extraccion import congruencia, resumen_ajuste

    r = pd.read_csv(DATOS_PROCESADOS / "r_big5.csv", index_col=0).to_numpy()
    patron, phi, h2, it = _resolver(r, 5, "promax")
    res = _resumen_cargas(patron)
    tabla = patron.round(3).assign(h2=np.round(h2, 3), texto=[ITEMS_ES[c] for c in patron.index])
    tabla.join(res).to_csv(DATOS_PROCESADOS / "cargas_big5_promax.csv")
    pv, phiv, _, _ = _resolver(r, 5, "varimax")
    pv.round(3).to_csv(DATOS_PROCESADOS / "cargas_big5_varimax.csv")
    ajuste = resumen_ajuste(r, patron.to_numpy(), phi.to_numpy())

    extras = {}
    for k in (6, 7):
        pk, phik, _, _ = _resolver(r, k, "promax")
        extra = {}
        for f in pk.columns[5:]:
            top = pk[f].abs().sort_values(ascending=False).head(4).index
            extra[f] = [{"item": i, "carga": round(float(pk.loc[i, f]), 3), "texto": ITEMS_ES[i]} for i in top]
        extras[str(k)] = {"factores_extra": extra,
                          "congruencia_con_5": dict(zip(pk.columns[:5], congruencia(pk.iloc[:, :5].to_numpy(), patron.to_numpy()).round(3))),
                          "n_items_ok": int(_resumen_cargas(pk.iloc[:, :5]).ok.sum())}

    tri = np.tril(phi.to_numpy(), -1)
    i, j = np.unravel_index(np.argmax(np.abs(tri)), tri.shape)
    mejor = res.carga_propia.idxmax()
    peor = res.carga_propia.idxmin()
    resultados.guardar("extraccion_big5", {
        "metodo": "ejes principales iterados + promax (power 4)", "iteraciones": it,
        "heywood": bool((h2 >= 1).any()),
        "n_items_ok": int(res.ok.sum()), "n_items_en_su_rasgo": int(res.en_su_rasgo.sum()),
        "items_no_ok": {i: {"carga_propia": round(float(res.loc[i, 'carga_propia']), 3),
                            "factor_principal": res.loc[i, 'factor_principal'], "texto": ITEMS_ES[i]}
                        for i in res.index[~res.ok]},
        "n_cruzadas": int((res.cruzadas_030 > 0).sum()),
        "carga_max": {"item": mejor, "valor": float(res.carga_propia.max()), "texto": ITEMS_ES[mejor]},
        "carga_min_propia": {"item": peor, "valor": float(res.carga_propia.min()), "texto": ITEMS_ES[peor]},
        "comunalidad_media": float(h2.mean()), "comunalidad_min": float(h2.min()),
        "comunalidad_min_item": patron.index[int(np.argmin(h2))],
        "varianza_comun": float(h2.sum() / len(h2)),
        "ss_cargas": (patron**2).sum().round(3).to_dict(),
        "phi": phi.round(3).to_dict(),
        "phi_max": {"par": [phi.index[i], phi.columns[j]], "valor": float(tri[i, j])},
        "congruencia_promax_varimax": dict(zip(patron.columns, congruencia(patron.to_numpy(), pv.to_numpy()).round(3))),
        "n_items_ok_varimax": int(_resumen_cargas(pv).ok.sum()),
        "ajuste": ajuste,
        "soluciones_extra": extras,
    })
    graficas.cargas(patron, f"{int(res.ok.sum())}/50")
    graficas.correlaciones_factores(phi)
    print(f"Iteraciones {it}; Heywood {bool((h2 >= 1).any())}; ítems ok {int(res.ok.sum())}/50; "
          f"varianza común {h2.mean():.3f}; RMSR {ajuste['rmsr']:.4f}")
    print("No ok:", {i: round(float(res.loc[i, 'carga_propia']), 2) for i in res.index[~res.ok]})
    print("Phi:\n", phi.round(2))
    print("Congruencia promax-varimax:", congruencia(patron.to_numpy(), pv.to_numpy()).round(3))
    for k, v in extras.items():
        print(f"k={k}: ok {v['n_items_ok']}; extra:", {f: [(d['item'], d['carga']) for d in l] for f, l in v['factores_extra'].items()})


def bloque6():
    """Replicación SAPA: correlaciones por pares, revisión PD, supuestos, número de factores, extracción y Tucker."""
    from src import graficas
    from src.extraccion import congruencia, resumen_ajuste
    from src.limpieza import correlaciones
    from src.n_factores import cuantos_superan, kaiser, map_velicer, paralelo, valores_propios
    from src.replicacion import es_definida_positiva, n_armonica, suavizar
    from src.supuestos import bartlett, etiqueta_kmo, kmo

    s = pd.read_csv(SAPA_LIMPIO)
    r_pares = correlaciones(s, ITEMS_BIG5).to_numpy()
    npares = n_por_pares(s, ITEMS_BIG5).to_numpy()
    n_ef = n_armonica(npares)
    pd_ok, vp_min = es_definida_positiva(r_pares)
    r = r_pares if pd_ok else suavizar(r_pares)
    cambio = float(np.abs(r - r_pares).max())
    pd.DataFrame(r, index=ITEMS_BIG5, columns=ITEMS_BIG5).to_csv(DATOS_PROCESADOS / "r_sapa.csv")

    k, msa = kmo(r)
    # El KMO usa la inversa de R; con una matriz por pares casi singular no es estable.
    sensibilidad_kmo = {f"{piso:g}": round(kmo(suavizar(r_pares, piso=piso))[0], 3) for piso in (1e-10, 1e-3, 1e-2, 5e-2)}
    chi2, gl, p = bartlett(r, int(round(n_ef)))
    vp = valores_propios(r)
    azar, _ = paralelo(int(round(n_ef)), 50, iteraciones=100)
    k_map, _ = map_velicer(r)
    k_codo = int(np.argmax(vp[1:10] / vp[2:11])) + 2

    patron, phi, h2, it = _resolver(r, 5, "promax")
    res = _resumen_cargas(patron)
    big5 = pd.read_csv(DATOS_PROCESADOS / "cargas_big5_promax.csv", index_col=0)[patron.columns]
    tucker = congruencia(big5.to_numpy(), patron.to_numpy())
    patron.round(3).assign(h2=np.round(h2, 3)).join(res).to_csv(DATOS_PROCESADOS / "cargas_sapa_promax.csv")
    r_big5 = pd.read_csv(DATOS_PROCESADOS / "r_big5.csv", index_col=0).to_numpy()
    tri = np.triu_indices(50, 1)

    resultados.guardar("replicacion_sapa", {
        "n_efectivo_armonica": n_ef,
        "definida_positiva": bool(pd_ok), "valor_propio_min": vp_min,
        "suavizada": not pd_ok, "cambio_max_por_suavizado": cambio,
        "kmo": k, "kmo_confiable": False, "kmo_sensibilidad_piso": sensibilidad_kmo,
        "negativos": int((np.linalg.eigvalsh(r_pares) < 0).sum()),
        "bartlett_chi2": chi2, "bartlett_gl": gl, "bartlett_p": p,
        "r_entre_muestras": float(np.corrcoef(r_big5[tri], r[tri])[0, 1]),
        "valores_propios": vp[:15].round(4), "azar_p95": azar[:15].round(4),
        "kaiser": kaiser(vp), "paralelo": cuantos_superan(vp, azar), "map": k_map, "codo": k_codo,
        "iteraciones": it, "heywood": bool((h2 >= 1).any()),
        "n_items_ok": int(res.ok.sum()), "n_items_en_su_rasgo": int(res.en_su_rasgo.sum()),
        "items_no_ok": {i: {"carga_propia": round(float(res.loc[i, "carga_propia"]), 3),
                            "factor_principal": res.loc[i, "factor_principal"], "texto": ITEMS_ES[i]}
                        for i in res.index[~res.ok]},
        "comunalidad_media": float(h2.mean()),
        "phi": phi.round(3).to_dict(),
        "tucker": dict(zip(patron.columns, tucker.round(3))),
        "tucker_min": float(tucker.min()), "tucker_media": float(tucker.mean()),
        "ajuste": resumen_ajuste(r, patron.to_numpy(), phi.to_numpy()),
    })
    graficas.scree(vp, azar, {"codo del scree": k_codo, "MAP de Velicer": k_map,
                              "paralelo": cuantos_superan(vp, azar), "Kaiser": kaiser(vp)}, 5, nombre="fig_scree_sapa")
    graficas.cargas(patron, f"{int(res.ok.sum())}/50", nombre="fig_cargas_sapa", titulo="cargas factoriales · SAPA")
    graficas.comparacion(big5, patron, tucker)
    print(f"n efectivo (armónica) = {n_ef:.0f}; PD = {pd_ok} (valor propio mínimo {vp_min:.4f}); cambio por suavizado {cambio:.4f}")
    print(f"KMO (no confiable) según piso: {sensibilidad_kmo}; Bartlett chi2 = {chi2:,.0f}; r entre muestras = {np.corrcoef(r_big5[tri], r[tri])[0, 1]:.3f}")
    print(f"Valores propios: {np.round(vp[:8], 2)}; Kaiser {kaiser(vp)}, paralelo {cuantos_superan(vp, azar)}, MAP {k_map}, codo {k_codo}")
    print(f"Ítems ok {int(res.ok.sum())}/50; no ok: {dict((i, round(float(res.loc[i, 'carga_propia']), 2)) for i in res.index[~res.ok])}")
    print("Tucker:", dict(zip(patron.columns, tucker.round(3))))
    print("Phi SAPA:\n", phi.round(2).to_string())


BLOQUES = {"1": bloque1, "2": bloque2, "3": bloque3, "4": bloque4, "5": bloque5, "6": bloque6}

if __name__ == "__main__":
    for b in sys.argv[1:] or BLOQUES:
        BLOQUES[b]()
