"""Voz de cada escena con ElevenLabs (Bella, eleven_v4) y tiempos de cada palabra.

Mismo formato que video/audio.py: escribe <salida>/Ennn.mp3 y <salida>/tiempos.json con la duración de la
voz, el inicio de cada frase (línea `>` del guion) y de cada palabra clave (**así**).
La key se lee de ELEVENLABS_API_KEY o del archivo .env de la raíz del repo (ignorado por git).

Uso: python video/audio_elevenlabs.py [--escenas E01 E02] [--velocidad 1.0] [--salida video/audio_bella]
"""

import argparse
import base64
import json
import os
import re
import ssl
import urllib.request
from pathlib import Path

import certifi

from audio import duracion, leer_guion, ubicar

VIDEO = Path(__file__).resolve().parent
RAIZ = VIDEO.parent
VOZ_ID = "hpp4J3VqNfWAUOO0d1Us"  # Bella
MODELO = "eleven_v4"


def api_key():
    if os.environ.get("ELEVENLABS_API_KEY"):
        return os.environ["ELEVENLABS_API_KEY"]
    for linea in (RAIZ / ".env").read_text().splitlines():
        if linea.startswith("ELEVENLABS_API_KEY="):
            return linea.split("=", 1)[1].strip()
    raise SystemExit("Falta ELEVENLABS_API_KEY")


def sintetizar(texto, destino, velocidad):
    cuerpo = {"text": texto, "model_id": MODELO, "language_code": "es"}
    if velocidad != 1.0:
        cuerpo["voice_settings"] = {"speed": velocidad}
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOZ_ID}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps(cuerpo).encode(), method="POST",
        headers={"xi-api-key": api_key(), "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300, context=ssl.create_default_context(cafile=certifi.where())) as r:
        d = json.load(r)
    destino.write_bytes(base64.b64decode(d["audio_base64"]))
    # De la alineación por carácter a palabras: inicio del primer carácter y fin del último.
    al = d["alignment"]
    palabras, actual = [], None
    for c, t0, t1 in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c.isspace():
            if actual:
                palabras.append(actual)
            actual = None
        elif actual is None:
            actual = {"t": t0, "d": t1 - t0, "w": c}
        else:
            actual["w"] += c
            actual["d"] = t1 - actual["t"]
    if actual:
        palabras.append(actual)
    return palabras


def main(escenas, velocidad, salida):
    salida.mkdir(parents=True, exist_ok=True)
    ruta_t = salida / "tiempos.json"
    tiempos = json.loads(ruta_t.read_text()) if ruta_t.exists() else {}
    for esc in leer_guion():
        if escenas and esc["id"] not in escenas:
            continue
        if not esc["frases"]:
            tiempos[esc["id"]] = {"voz": 0.0, "claves": {}, "frases": []}
            continue
        texto = " ".join(f.replace("**", "") for f in esc["frases"])
        destino = salida / f"{esc['id']}.mp3"
        palabras = sintetizar(texto, destino, velocidad)

        claves, frases, cursor = {}, [], 0
        for frase in esc["frases"]:
            limpia = frase.replace("**", "")
            i = ubicar(palabras, " ".join(limpia.split()[:3]), cursor)
            if i is not None:
                frases.append({"t": palabras[i]["t"], "texto": limpia})
                cursor = i
            else:
                print(f"  ¡no encontré la frase «{limpia[:40]}»!")
            for clave in re.findall(r"\*\*(.+?)\*\*", frase):
                j = ubicar(palabras, clave, cursor)
                if j is not None:
                    claves[clave] = palabras[j]["t"]
                else:
                    print(f"  ¡no encontré la clave «{clave}»!")
        tiempos[esc["id"]] = {"voz": duracion(destino), "claves": claves, "frases": frases, "palabras": palabras}
        print(f"{esc['id']}: {tiempos[esc['id']]['voz']:6.2f} s  {len(texto)} car.  frases={len(frases)}/{len(esc['frases'])}")
        ruta_t.write_text(json.dumps(dict(sorted(tiempos.items())), ensure_ascii=False, indent=1))
    print(f"Total de voz: {sum(t['voz'] for t in tiempos.values()):.1f} s")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--escenas", nargs="*")
    ap.add_argument("--velocidad", type=float, default=1.0)
    ap.add_argument("--salida", type=Path, default=VIDEO / "audio_bella")
    a = ap.parse_args()
    main(a.escenas, a.velocidad, a.salida)
