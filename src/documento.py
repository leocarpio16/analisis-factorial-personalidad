"""Prepara documento/doc.json: todas las cifras y tablas del informe, ya formateadas.

Uso: python -m src.documento   (después de correr el pipeline completo)
"""

import json
import platform
from importlib.metadata import version

import numpy as np
import pandas as pd

from src import resultados
from src.config import DATOS_PROCESADOS, INVERSOS_BIG5, ITEMS_BIG5, ITEMS_ES, RAIZ, RASGOS

DOC = RAIZ / "documento"


def f(x, d=2):
    """Número con d decimales y signo menos tipográfico."""
    x = round(float(x), d) + 0.0  # evita «−0.00»
    return f"{x:,.{d}f}".replace("-", "−")


def pct(x, d=1):
    return f"{100 * x:.{d}f} %"


def entero(x):
    return f"{int(round(x)):,}"


def tabla_cargas(csv, columnas, marca=0.40):
    """Renglones (código, texto, cargas..., h2) y marcas de las cargas >= 0.40 en valor absoluto."""
    c = pd.read_csv(csv, index_col=0)
    filas, marcas = [], []
    for item in ITEMS_BIG5:
        cargas = [c.loc[item, col] for col in columnas]
        filas.append([item, ITEMS_ES[item]] + [f(v) for v in cargas] + [f(c.loc[item, "h2"])])
        marcas.append([bool(abs(v) >= marca) for v in cargas])
    return filas, marcas


def main():
    r = resultados.leer()
    lim, sup, nf, ex, sp = (r["limpieza"], r["supuestos_big5"], r["n_factores_big5"],
                            r["extraccion_big5"], r["replicacion_sapa"])
    nombres = list(RASGOS.values())
    desc = pd.read_csv(DATOS_PROCESADOS / "descriptivos_items.csv", index_col=0)

    variables = [[c, ITEMS_ES[c], "−" if c in INVERSOS_BIG5 else "+",
                  f(desc.loc[c, "media_big5_crudo"]), f(desc.loc[c, "de_big5"]), f(desc.loc[c, "media_sapa"]),
                  entero(desc.loc[c, "n_sapa"])] for c in ITEMS_BIG5]

    msa = pd.Series(sup["msa_por_item"]).sort_values()
    vp, azar, vpr, azr = (nf["valores_propios"], nf["azar_p95"], nf["valores_propios_reducida"], nf["azar_p95_reducida"])
    tabla_vp = [[str(i + 1), f(vp[i]), pct(vp[i] / 50), pct(sum(vp[: i + 1]) / 50), f(azar[i]), f(vpr[i]), f(azr[i]),
                 f(sp["valores_propios"][i]), f(sp["azar_p95"][i])] for i in range(10)]

    criterios = [
        ["Codo de la gráfica de sedimentación", str(nf["codo"]), str(sp["codo"])],
        ["MAP de Velicer", str(nf["map"]), str(sp["map"])],
        ["Análisis paralelo (componentes)", str(nf["paralelo_componentes"]), str(sp["paralelo"])],
        ["Análisis paralelo (factores, matriz reducida)", str(nf["paralelo_factores"]), "—"],
        ["Kaiser (valor propio > 1)", str(nf["kaiser"]), str(sp["kaiser"])],
    ]

    extra = []
    for k, sol in ex["soluciones_extra"].items():
        for fac, items in sol["factores_extra"].items():
            extra.append([f"{k} factores", fac,
                          ", ".join(f"{d['item']} ({f(d['carga'])})" for d in items),
                          "sí" if all(d["item"] in INVERSOS_BIG5 for d in items[:3]) else "no"])

    carg_b5, marca_b5 = tabla_cargas(DATOS_PROCESADOS / "cargas_big5_promax.csv", nombres)
    carg_sp, marca_sp = tabla_cargas(DATOS_PROCESADOS / "cargas_sapa_promax.csv", nombres)
    vari = pd.read_csv(DATOS_PROCESADOS / "cargas_big5_varimax.csv", index_col=0)
    filas_v = [[i, ITEMS_ES[i]] + [f(vari.loc[i, c]) for c in nombres] for i in ITEMS_BIG5]
    marca_v = [[bool(abs(vari.loc[i, c]) >= 0.40) for c in nombres] for i in ITEMS_BIG5]

    def phi_tabla(phi):
        return [[a] + [f(phi[b][a]) if j <= i else "" for j, b in enumerate(nombres)] for i, a in enumerate(nombres)]

    abrev = {n: n[:4] + "." for n in nombres}
    ss = ex["ss_cargas"]
    doc = {
        "n_big5_crudo": entero(lim["big5"]["n_crudo"]), "n_big5": entero(lim["big5"]["n_final"]),
        "faltantes_big5": str(lim["big5"]["con_faltantes"]), "planos_big5": str(lim["big5"]["sin_variacion"]),
        "edad": f"{lim['big5']['edad_mediana']:.0f}", "edad_q1": f"{lim['big5']['edad_q1']:.0f}",
        "edad_q3": f"{lim['big5']['edad_q3']:.0f}",
        "pct_mujeres": pct(lim["big5"]["pct_mujeres"], 0), "pct_hombres": pct(lim["big5"]["pct_hombres"], 0),
        "pct_ee_uu": pct(lim["big5"]["pct_ee_uu"], 0), "n_paises": str(lim["big5"]["n_paises"]),
        "pct_ingles": pct(lim["big5"]["pct_ingles_nativo"], 0),
        "n_sapa_crudo": entero(lim["sapa"]["n_crudo"]), "n_sapa": entero(lim["sapa"]["n_final"]),
        "sapa_items_persona": f"{lim['sapa']['items_por_persona_mediana']:.0f}",
        "sapa_resp_min": entero(lim["sapa"]["respuestas_por_item_min"]),
        "sapa_resp_max": entero(lim["sapa"]["respuestas_por_item_max"]),
        "sapa_par_min": entero(lim["sapa"]["n_por_par_min"]), "sapa_par_max": entero(lim["sapa"]["n_por_par_max"]),
        "sapa_par_med": entero(lim["sapa"]["n_por_par_mediana"]), "sapa_faltante": pct(lim["sapa"]["pct_faltante"], 0),
        "variables": variables,
        # supuestos
        "kmo": f(sup["kmo"]), "kmo_etq": sup["kmo_etiqueta"], "msa_min": f(sup["msa_min"]),
        "msa_min_item": sup["msa_min_item"], "msa_min_texto": ITEMS_ES[sup["msa_min_item"]], "msa_max": f(sup["msa_max"]),
        "msa_tabla": [[i, f(v)] for i, v in msa.items()],
        "bart_chi": entero(sup["bartlett_chi2"]), "bart_gl": entero(sup["bartlett_gl"]),
        "r_mismo": f(sup["r_media_mismo_rasgo"]), "r_distinto": f(sup["r_media_distinto_rasgo"]),
        "r_max": f(sup["r_max"]), "pct_r_030": pct(sup["pct_r_mayor_030"], 0),
        # número de factores
        "tabla_vp": tabla_vp, "criterios": criterios, "vp": [f(v) for v in vp[:10]],
        "var_5pc": pct(nf["var_explicada_5_pc"], 0), "kaiser": str(nf["kaiser"]), "paralelo": str(nf["paralelo_componentes"]),
        "paralelo_fa": str(nf["paralelo_factores"]), "map": str(nf["map"]), "codo": str(nf["codo"]),
        "map5": f(nf["map_promedios"][5], 5), "map6": f(nf["map_promedios"][6], 5),
        "extra": extra,
        "congr_6": [f(v, 3) for v in ex["soluciones_extra"]["6"]["congruencia_con_5"].values()],
        "ok_6": str(ex["soluciones_extra"]["6"]["n_items_ok"]), "ok_7": str(ex["soluciones_extra"]["7"]["n_items_ok"]),
        # extracción
        "iter": str(ex["iteraciones"]), "ok": str(ex["n_items_ok"]), "en_rasgo": str(ex["n_items_en_su_rasgo"]),
        "no_ok": [[i, d["texto"], f(d["carga_propia"])] for i, d in ex["items_no_ok"].items()],
        "carga_max": f(ex["carga_max"]["valor"]), "carga_max_item": ex["carga_max"]["item"],
        "carga_max_texto": ex["carga_max"]["texto"],
        "h2_media": f(ex["comunalidad_media"]), "h2_min": f(ex["comunalidad_min"]), "h2_min_item": ex["comunalidad_min_item"],
        "var_comun": pct(ex["varianza_comun"], 0),
        "ss": [f(ss[n]) for n in nombres], "ss_pct": [pct(ss[n] / 50) for n in nombres],
        "rmsr": f(ex["ajuste"]["rmsr"], 3), "pct_res": pct(ex["ajuste"]["pct_residuos_mayor_005"], 0),
        "cargas_b5": carg_b5, "marcas_b5": marca_b5,
        "phi_b5": phi_tabla(ex["phi"]), "phi_max": f(ex["phi_max"]["valor"]),
        "phi_max_par": ex["phi_max"]["par"],
        "phi_nc": f(ex["phi"]["Neuroticismo"]["Responsabilidad"]), "phi_ea": f(ex["phi"]["Extraversión"]["Amabilidad"]),
        "phi_ac": f(ex["phi"]["Amabilidad"]["Responsabilidad"]), "phi_no": f(ex["phi"]["Neuroticismo"]["Apertura"]),
        "congr_pv": [f(v, 3) for v in ex["congruencia_promax_varimax"].values()],
        "ok_varimax": str(ex["n_items_ok_varimax"]),
        "cargas_vari": filas_v, "marcas_vari": marca_v,
        # SAPA
        "n_ef": entero(sp["n_efectivo_armonica"]), "negativos": str(sp["negativos"]),
        "vp_min": f(sp["valor_propio_min"], 3), "cambio": f(sp["cambio_max_por_suavizado"], 3),
        "kmo_sens": [[k, f(v, 2)] for k, v in sp["kmo_sensibilidad_piso"].items()],
        "sp_bart_chi": entero(sp["bartlett_chi2"]), "sp_bart_gl": entero(sp["bartlett_gl"]),
        "r_muestras": f(sp["r_entre_muestras"]),
        "sp_ok": str(sp["n_items_ok"]), "sp_no_ok": [[i, d["texto"], f(d["carga_propia"])] for i, d in sp["items_no_ok"].items()],
        "sp_h2": f(sp["comunalidad_media"]), "sp_rmsr": f(sp["ajuste"]["rmsr"], 3),
        "tucker": [[n, f(v, 3)] for n, v in sp["tucker"].items()],
        "tucker_min": f(sp["tucker_min"], 3), "tucker_max": f(max(sp["tucker"].values()), 3),
        "tucker_media": f(sp["tucker_media"], 3),
        "cargas_sp": carg_sp, "marcas_sp": marca_sp, "phi_sp": phi_tabla(sp["phi"]),
        "sp_phi_ne": f(sp["phi"]["Neuroticismo"]["Extraversión"]), "sp_phi_nc": f(sp["phi"]["Neuroticismo"]["Responsabilidad"]),
        "abrev": [abrev[n] for n in nombres],
        "versiones": {p: version(p) for p in ["numpy", "pandas", "scipy", "factor_analyzer", "pyreadr", "matplotlib"]},
        "python": platform.python_version(),
    }
    (DOC / "doc.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1))

    lineas = [f"Python {platform.python_version()} · {platform.platform()}"]
    lineas += [f"{p:<16}{version(p)}" for p in ["numpy", "pandas", "scipy", "factor_analyzer", "pyreadr",
                                                 "matplotlib", "seaborn", "pytest"]]
    (DOC / "sesion.txt").write_text("\n".join(lineas) + "\n")
    print("doc.json listo")


if __name__ == "__main__":
    main()
