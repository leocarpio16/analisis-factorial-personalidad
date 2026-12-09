"""Ajusta los data-start / data-duration de las escenas cuando cambia la voz.

Cada tiempo de una escena se reubica con una interpolación lineal por tramos entre anclas que existen en
las dos voces: inicio de la escena, inicio de cada frase y palabra clave, y fin de la escena.
Los tiempos de GSAP y Three.js ya se calculan desde AFT (datos.js), así que solo hace falta esto.

Uso: python video/hf/resincronizar.py --desde video/audio/tiempos.json --hacia video/audio_bella/tiempos.json
"""

import argparse
import json
import re
from pathlib import Path

import numpy as np

HF = Path(__file__).resolve().parent
TOTAL, CARATULA, ENTRADA = 480.0, 4.0, 0.45


def duraciones(t):
    esc = [e for e in t if e != "E00"]
    holgura = (TOTAL - CARATULA - sum(t[e]["voz"] for e in esc) - ENTRADA * len(esc)) / len(esc)
    return {e: ENTRADA + t[e]["voz"] + holgura for e in esc}


def anclas(t, dur, eid, desfase=0.0):
    pts = [0.0, dur[eid]] + [ENTRADA + f["t"] for f in t[eid]["frases"]] + [ENTRADA + v for v in t[eid]["claves"].values()]
    return [desfase + p for p in pts]


def main(desde, hacia):
    v, n = json.loads(desde.read_text()), json.loads(hacia.read_text())
    dv, dn = duraciones(v), duraciones(n)
    for ruta in sorted((HF / "compositions").glob("*.html")):
        eid = "E01" if ruta.stem == "intro" else ruta.stem.upper()
        if ruta.stem == "intro":   # la intro incluye la carátula: tiempo local = tiempo global
            xv = [0.0, CARATULA] + anclas(v, dv, eid, CARATULA)
            xn = [0.0, CARATULA] + anclas(n, dn, eid, CARATULA)
        else:
            xv, xn = anclas(v, dv, eid), anclas(n, dn, eid)
        orden = np.argsort(xv)
        xv, xn = np.array(xv)[orden], np.array(xn)[orden]
        assert np.all(np.diff(xn) >= 0), f"anclas no monótonas en {eid}"
        w = lambda x: float(np.interp(x, xv, xn))

        html = ruta.read_text()

        def cambia(m):
            ini, dur = float(m.group(2)), float(m.group(4))
            a, b = w(ini), w(ini + dur)
            return f'{m.group(1)}{a:.3f}{m.group(3)}{b - a:.3f}"'

        nuevo, k = re.subn(r'(data-start=")([0-9.]+)("[^>]*?data-duration=")([0-9.]+)"', cambia, html)
        ruta.write_text(nuevo)
        print(f"{ruta.name}: {k} elementos · {xv[-1]:.3f} s → {xn[-1]:.3f} s")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", type=Path, required=True)
    ap.add_argument("--hacia", type=Path, required=True)
    a = ap.parse_args()
    main(a.desde, a.hacia)
