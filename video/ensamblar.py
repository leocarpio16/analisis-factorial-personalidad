"""Une escenas, voz y música; genera subtítulos y verifica que el video dure 8:00 ± 5 s.

Uso (desde video/): python ensamblar.py [--preview]
"""

import argparse
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

VIDEO = Path(__file__).resolve().parent
sys.path.insert(0, str(VIDEO))
from comun import DURACION, ENTRADA, TIEMPOS  # noqa: E402

ARCHIVO = {**{e: "escenas_intro" for e in ("E00", "E01", "E15")},
           **{e: "escenas_teoria" for e in ("E02", "E03", "E04", "E05", "E06")},
           **{e: "escenas_proyecto" for e in ("E07", "E08", "E09", "E10", "E11", "E12", "E13", "E14")}}
ORDEN = [f"E{k:02d}" for k in range(16)]
SR = 44100


def sh(*args):
    subprocess.run(args, check=True)


def duracion(ruta):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                         capture_output=True, text=True, check=True)
    return float(out.stdout)


def leer_wav(ruta):
    with wave.open(str(ruta)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
        return x.reshape(-1, w.getnchannels())


def a_wav(mp3, destino):
    sh("ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ar", str(SR), "-ac", "1", str(destino))


def srt_tiempo(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}"


def main(preview):
    calidad = "480p15" if preview else "1080p30"
    tmp = VIDEO / "render" / "ensamblado"
    tmp.mkdir(parents=True, exist_ok=True)

    # 1. Video: concatenar escenas
    lista = tmp / "lista.txt"
    inicios, t = {}, 0.0
    lineas = []
    for e in ORDEN:
        ruta = VIDEO / "render" / "videos" / ARCHIVO[e] / calidad / f"{e}.mp4"
        d = duracion(ruta)
        if abs(d - DURACION[e]) > 0.15:
            print(f"aviso: {e} dura {d:.2f} s y se esperaban {DURACION[e]:.2f} s")
        inicios[e] = t
        t += d
        lineas.append(f"file '{ruta}'")
    lista.write_text("\n".join(lineas) + "\n")
    total = t
    sin_audio = tmp / "sin_audio.mp4"
    sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(sin_audio))

    # 2. Audio: voz en su lugar + música por debajo, más baja cuando hay voz
    n = int(np.ceil(total * SR)) + SR
    vozp = np.zeros(n)
    for e in ORDEN:
        mp3 = VIDEO / "audio" / f"{e}.mp3"
        if not mp3.exists():
            continue
        w = tmp / f"{e}.wav"
        a_wav(mp3, w)
        x = leer_wav(w)[:, 0]
        a = int((inicios[e] + ENTRADA) * SR)
        vozp[a:a + len(x)] += x[: n - a]
    sh(sys.executable, str(VIDEO / "musica.py"), f"{total + 1:.2f}")
    mus = leer_wav(VIDEO / "audio" / "musica.wav")[:n]
    mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
    # Envolvente de la voz (ventana de 0.4 s) para bajar la música mientras se habla
    env = np.convolve(np.abs(vozp), np.ones(int(0.4 * SR)) / int(0.4 * SR), "same")
    activa = np.clip(env / (env.max() * 0.15 + 1e-9), 0, 1)
    ganancia = 0.16 - 0.08 * activa
    mezcla = np.stack([vozp, vozp], axis=1) * 0.9 + mus * ganancia[:, None]
    mezcla /= max(1.0, np.abs(mezcla).max() / 0.95)
    mezcla_wav = tmp / "mezcla.wav"
    with wave.open(str(mezcla_wav), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mezcla * 32767).astype(np.int16).tobytes())

    # 3. Video final con audio normalizado (−16 LUFS)
    final_dir = VIDEO / "final"
    final_dir.mkdir(exist_ok=True)
    final = final_dir / ("analisis_factorial_preview.mp4" if preview else "analisis_factorial.mp4")
    sh("ffmpeg", "-v", "error", "-y", "-i", str(sin_audio), "-i", str(mezcla_wav), "-map", "0:v", "-map", "1:a",
       "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
       "-t", f"{total:.3f}", "-movflags", "+faststart", str(final))

    # 4. Subtítulos (.srt) con los tiempos reales de cada frase
    bloques, k = [], 1
    for e in ORDEN:
        frases = TIEMPOS[e]["frases"]
        for i, f in enumerate(frases):
            ini = inicios[e] + ENTRADA + f["t"]
            fin = inicios[e] + ENTRADA + (frases[i + 1]["t"] if i + 1 < len(frases) else TIEMPOS[e]["voz"])
            bloques.append(f"{k}\n{srt_tiempo(ini)} --> {srt_tiempo(fin - 0.05)}\n{f['texto']}\n")
            k += 1
    (final_dir / "analisis_factorial.srt").write_text("\n".join(bloques))

    d = duracion(final)
    ok = abs(d - 480) <= 5
    print(f"Video final: {final}  ·  {d:.2f} s ({int(d // 60)}:{d % 60:05.2f})  ·  "
          f"{'dentro de 8:00 ± 5 s' if ok else 'FUERA de 8:00 ± 5 s'}")
    json.dump({"duracion": d, "inicios": inicios}, open(final_dir / "verificacion.json", "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    main(ap.parse_args().preview)
