"""Subtítulos (.srt) del video de HyperFrames con los tiempos por palabra de la voz.

Cada frase del guion se parte en bloques de máximo dos renglones de ~42 caracteres, cortando de preferencia
después de un signo de puntuación. Cada bloque dura de la primera palabra al final de la última, así que
los subtítulos desaparecen en las pausas.

Uso: python video/hf/subtitulos.py [--audio video/audio_bella] [--salida video/final/analisis_factorial_3.srt]
"""

import argparse
import json
import re
from pathlib import Path

HF = Path(__file__).resolve().parent
VIDEO = HF.parent
LINEA, BLOQUE = 42, 84


def srt_tiempo(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    ms = int(round((s % 1) * 1000))
    if ms == 1000:
        s, ms = int(s) + 1, 0
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{ms:03d}"


def renglones(palabras):
    """Parte un bloque en dos renglones lo más parejos posible."""
    texto = " ".join(palabras)
    if len(texto) <= LINEA:
        return texto
    mejor = min(range(1, len(palabras)),
                key=lambda i: abs(len(" ".join(palabras[:i])) - len(" ".join(palabras[i:]))))
    return " ".join(palabras[:mejor]) + "\n" + " ".join(palabras[mejor:])


def trozos(pals):
    """Agrupa palabras en bloques de hasta BLOQUE caracteres; prefiere cortar tras puntuación."""
    salida, actual = [], []
    for p in pals:
        if actual and len(" ".join(w["w"] for w in actual + [p])) > BLOQUE:
            # retrocede al último signo de puntuación si deja un bloque razonable
            corte = max((i for i, w in enumerate(actual[:-1]) if re.search(r"[,.:;?!»]$", w["w"])), default=None)
            if corte is not None and corte >= 3:
                salida.append(actual[: corte + 1])
                actual = actual[corte + 1:]
            else:
                salida.append(actual)
                actual = []
        actual.append(p)
    if actual:
        # una o dos palabras sueltas al final se unen al bloque anterior
        if salida and len(actual) <= 2:
            salida[-1] += actual
        else:
            salida.append(actual)
    return salida


def main(audio, salida):
    datos = (HF / "assets" / "datos.js").read_text()
    aft = json.loads(re.search(r"window\.AFT = (.*);\n", datos).group(1))
    tiempos = json.loads((audio / "tiempos.json").read_text())
    citas = []
    for e in sorted(e for e in tiempos if e != "E00"):
        t, base = tiempos[e], aft["inicio"][e] + aft["entrada"]
        pals, frases = t["palabras"], t["frases"]
        inicios = [next(i for i, p in enumerate(pals) if abs(p["t"] - f["t"]) < 1e-6) for f in frases] + [len(pals)]
        for a, b in zip(inicios[:-1], inicios[1:]):
            for tr in trozos(pals[a:b]):
                citas.append([base + tr[0]["t"], base + tr[-1]["t"] + tr[-1]["d"] + 0.25, renglones([w["w"] for w in tr])])
    # Ningún subtítulo se encima con el siguiente
    for actual, sig in zip(citas, citas[1:]):
        actual[1] = min(actual[1], sig[0] - 0.05)
    bloques = [f"{k}\n{srt_tiempo(a)} --> {srt_tiempo(b)}\n{txt}\n" for k, (a, b, txt) in enumerate(citas, 1)]
    salida.write_text("\n".join(bloques))
    print(salida, f"{len(citas)} subtítulos")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", type=Path, default=VIDEO / "audio_bella")
    ap.add_argument("--salida", type=Path, default=VIDEO / "final" / "analisis_factorial_3.srt")
    a = ap.parse_args()
    main(a.audio, a.salida)
