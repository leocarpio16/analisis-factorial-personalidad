"""Voz de cada escena con edge-tts (es-MX-DaliaNeural) y tiempos de cada palabra.

Lee video/guion.md, genera video/audio/Ennn.mp3 y video/audio/tiempos.json con:
- duración de la voz de cada escena;
- inicio de cada palabra clave (**así** en el guion) y de cada frase (línea `>`).

Uso: python video/audio.py [--rate +4%]
"""

import argparse
import asyncio
import json
import re
import subprocess
import unicodedata
from pathlib import Path

import edge_tts

VIDEO = Path(__file__).resolve().parent
AUDIO = VIDEO / "audio"
VOZ = "es-MX-DaliaNeural"


def leer_guion():
    texto = (VIDEO / "guion.md").read_text()
    escenas = []
    for bloque in re.split(r"^### ", texto, flags=re.M)[1:]:
        cabeza = bloque.splitlines()[0]
        eid = cabeza.split(" ")[0]
        frases = [l[1:].strip() for l in bloque.splitlines() if l.startswith(">")]
        escenas.append({"id": eid, "titulo": cabeza, "frases": frases})
    return escenas


def _norm(p):
    p = unicodedata.normalize("NFD", p.lower())
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in p if unicodedata.category(c) != "Mn"))


async def sintetizar(texto, destino, rate):
    com = edge_tts.Communicate(texto, VOZ, rate=rate, boundary="WordBoundary")
    palabras = []
    with open(destino, "wb") as f:
        async for trozo in com.stream():
            if trozo["type"] == "audio":
                f.write(trozo["data"])
            elif trozo["type"] == "WordBoundary":
                palabras.append({"t": trozo["offset"] / 1e7, "d": trozo["duration"] / 1e7, "w": trozo["text"]})
    return palabras


def duracion(ruta):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                         capture_output=True, text=True)
    return float(out.stdout.strip())


def ubicar(palabras, objetivo, desde=0):
    """Índice de la primera palabra de `objetivo` (una o varias palabras) a partir de `desde`."""
    toks = [_norm(t) for t in objetivo.split()]
    normas = [_norm(p["w"]) for p in palabras]
    for i in range(desde, len(normas)):
        if normas[i : i + len(toks)] == toks:
            return i
    return None


async def main(rate):
    AUDIO.mkdir(exist_ok=True)
    tiempos = {}
    for esc in leer_guion():
        if not esc["frases"]:
            tiempos[esc["id"]] = {"voz": 0.0, "claves": {}, "frases": []}
            continue
        texto = " ".join(f.replace("**", "") for f in esc["frases"])
        destino = AUDIO / f"{esc['id']}.mp3"
        palabras = await sintetizar(texto, destino, rate)

        claves, frases, cursor = {}, [], 0
        for frase in esc["frases"]:
            limpia = frase.replace("**", "")
            i = ubicar(palabras, " ".join(limpia.split()[:3]), cursor)
            if i is not None:
                frases.append({"t": palabras[i]["t"], "texto": limpia})
                cursor = i
            for clave in re.findall(r"\*\*(.+?)\*\*", frase):
                j = ubicar(palabras, clave, cursor)
                if j is not None:
                    claves[clave] = palabras[j]["t"]
        tiempos[esc["id"]] = {"voz": duracion(destino), "claves": claves, "frases": frases, "palabras": palabras}
        print(f"{esc['id']}: {tiempos[esc['id']]['voz']:6.2f} s  claves={ {k: round(v, 2) for k, v in claves.items()} }")
    (AUDIO / "tiempos.json").write_text(json.dumps(tiempos, ensure_ascii=False, indent=1))
    print(f"Total de voz: {sum(t['voz'] for t in tiempos.values()):.1f} s")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate", default="+0%")
    asyncio.run(main(ap.parse_args().rate))
