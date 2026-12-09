"""Escribe assets/datos.js (tiempos de la voz + resultados del análisis) para las escenas de HyperFrames.

Uso: python video/hf/generar_datos.py [--audio video/audio_bella]   (desde la raíz del repo, con el .venv activo)
Copia también las voces Ennn.mp3 de esa carpeta a assets/.
"""

import argparse
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HF = Path(__file__).resolve().parent
VIDEO = HF.parent
RAIZ = VIDEO.parent
PROC = RAIZ / "data" / "processed"

# Misma línea de tiempo que la versión Manim (video/comun.py), sin importar Manim.
ap = argparse.ArgumentParser()
ap.add_argument("--audio", type=Path, default=VIDEO / "audio_bella")
AUDIO = ap.parse_args().audio
TIEMPOS = json.loads((AUDIO / "tiempos.json").read_text())
for mp3 in sorted(AUDIO.glob("E*.mp3")):
    shutil.copy(mp3, HF / "assets" / mp3.name)
TOTAL, CARATULA, ENTRADA = 480.0, 4.0, 0.45
ESCENAS = [e for e in TIEMPOS if e != "E00"]
holgura = (TOTAL - CARATULA - sum(TIEMPOS[e]["voz"] for e in ESCENAS) - ENTRADA * len(ESCENAS)) / len(ESCENAS)
DURACION = {"E00": CARATULA, **{e: round(ENTRADA + TIEMPOS[e]["voz"] + holgura, 3) for e in ESCENAS}}
inicio, acc = {}, 0.0
for e, d in DURACION.items():
    inicio[e] = round(acc, 3)
    acc += d

AFT = {
    "entrada": ENTRADA,
    "inicio": inicio,
    "dur": DURACION,
    "frases": {e: [round(f["t"], 3) for f in TIEMPOS[e].get("frases", [])] for e in TIEMPOS},
    "claves": {e: {k: round(v, 3) for k, v in TIEMPOS[e].get("claves", {}).items()} for e in TIEMPOS},
    "voz": {e: TIEMPOS[e]["voz"] for e in TIEMPOS},
}

# ------------------------------------------------------------------ resultados
R = json.loads((PROC / "resultados.json").read_text())
RASGOS = ["Extraversión", "Neuroticismo", "Amabilidad", "Responsabilidad", "Apertura"]
ITEMS = [f"{l}{i}" for l in "ENACO" for i in range(1, 11)]
cargas = pd.read_csv(PROC / "cargas_big5_promax.csv", index_col=0).loc[ITEMS]
cargas_sapa = pd.read_csv(PROC / "cargas_sapa_promax.csv", index_col=0).loc[ITEMS]
r_big5 = pd.read_csv(PROC / "r_big5.csv", index_col=0).loc[ITEMS, ITEMS].to_numpy()
r_sapa = pd.read_csv(PROC / "r_sapa.csv", index_col=0).loc[ITEMS, ITEMS].to_numpy()
mapa = pd.read_csv(PROC / "mapa_items.csv", index_col=0).loc[ITEMS]

# Iteraciones reales de ejes principales (h² promedio), como en la escena Manim E05.
h2 = 1 - 1 / np.diag(np.linalg.inv(r_big5))
historia = [float(h2.mean())]
for _ in range(40):
    rr = r_big5.copy()
    np.fill_diagonal(rr, h2)
    val, vec = np.linalg.eigh(rr)
    o = np.argsort(val)[::-1][:5]
    a = vec[:, o] * np.sqrt(val[o])
    nuevo = (a ** 2).sum(1)
    historia.append(float(nuevo.mean()))
    if np.abs(nuevo - h2).max() < 1e-6:
        break
    h2 = nuevo

# Valores propios más pequeños de la matriz SAPA por pares, antes de suavizar (r_sapa.csv ya está suavizada).
sapa = pd.read_csv(PROC / "sapa_limpio.csv")
vp_sapa_crudo = np.sort(np.linalg.eigvalsh(sapa[ITEMS].corr(min_periods=1).to_numpy()))[:6]

ext, rep, sup, nf = R["extraccion_big5"], R["replicacion_sapa"], R["supuestos_big5"], R["n_factores_big5"]
iu = np.triu_indices(50, 1)
AFD = {
    "rasgos": RASGOS,
    "items": ITEMS,
    "texto": mapa["texto_es"].tolist(),
    "inverso": mapa["inverso"].astype(bool).tolist(),
    "r": np.round(r_big5, 3).tolist(),
    "parejas": np.c_[np.round(r_big5[iu], 3), np.round(r_sapa[iu], 3)].tolist(),
    "cargas": np.round(cargas[RASGOS].to_numpy(), 3).tolist(),
    "h2": np.round(cargas["h2"].to_numpy(), 3).tolist(),
    "cargas_sapa": np.round(cargas_sapa[RASGOS].to_numpy(), 3).tolist(),
    "vp": nf["valores_propios"],
    "azar": nf["azar_p95"],
    "vp_sapa": rep["valores_propios"],
    "vp_sapa_min": np.round(vp_sapa_crudo, 4).tolist(),
    "historia_h2": np.round(historia, 4).tolist(),
    "phi": [[ext["phi"][a][b] for b in RASGOS] for a in RASGOS],
    "tucker": [rep["tucker"][a] for a in RASGOS],
    "n": {
        "big5_final": R["limpieza"]["big5"]["n_final"],
        "sapa_final": R["limpieza"]["sapa"]["n_final"],
        "pct_faltante": rep and R["limpieza"]["sapa"]["pct_faltante"],
        "n_par_mediana": R["limpieza"]["sapa"]["n_por_par_mediana"],
        "kmo": sup["kmo"],
        "r_mismo": sup["r_media_mismo_rasgo"],
        "r_distinto": sup["r_media_distinto_rasgo"],
        "h2_media": ext["comunalidad_media"],
        "items_ok": ext["n_items_ok"],
        "items_ok_sapa": rep["n_items_ok"],
        "cambio_suavizado": rep["cambio_max_por_suavizado"],
        "r_muestras": rep["r_entre_muestras"],
        "edad_mediana": R["limpieza"]["big5"]["edad_mediana"],
    },
}

salida = HF / "assets" / "datos.js"
salida.write_text(
    "// Generado por generar_datos.py; no editar a mano.\n"
    f"window.AFT = {json.dumps(AFT, ensure_ascii=False)};\n"
    f"window.AFD = {json.dumps(AFD, ensure_ascii=False)};\n"
)
print(salida, f"{salida.stat().st_size / 1024:.0f} KB", file=sys.stderr)
print({e: (inicio[e], DURACION[e]) for e in DURACION})
