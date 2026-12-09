"""Pad ambiental minimalista, generado con numpy (sin derechos de autor).

Acordes lentos de senos con armónicos suaves, ataque y caída largos, un poco de
desafinación entre canales para dar amplitud. Salida: video/audio/musica.wav
Uso: python video/musica.py [segundos]
"""

import sys
import wave
from pathlib import Path

import numpy as np

SR = 44100
SALIDA = Path(__file__).resolve().parent / "audio" / "musica.wav"

# Progresión en la menor, en registro grave-medio (Hz): Am · F · C · G, voces cerradas.
ACORDES = [
    [110.00, 164.81, 220.00, 261.63],   # Am
    [87.31, 130.81, 174.61, 220.00],    # F
    [130.81, 164.81, 196.00, 261.63],   # C
    [98.00, 146.83, 196.00, 246.94],    # G
]


def voz(f, t, desafina):
    base = np.sin(2 * np.pi * f * (1 + desafina) * t)
    return base + 0.25 * np.sin(2 * np.pi * 2 * f * t + 0.3) + 0.08 * np.sin(2 * np.pi * 3 * f * t + 1.1)


def generar(segundos, compas=12.0):
    n = int(segundos * SR)
    izq, der = np.zeros(n), np.zeros(n)
    k = 0
    inicio = 0.0
    while inicio < segundos:
        largo = compas + 4.0  # se traslapan 4 s con el siguiente acorde
        a, b = int(inicio * SR), min(n, int((inicio + largo) * SR))
        t = np.arange(b - a) / SR
        env = np.minimum(1, t / 4.0) * np.minimum(1, (largo - t) / 4.0)
        env = np.clip(env, 0, 1) ** 1.5
        for f in ACORDES[k % len(ACORDES)]:
            izq[a:b] += env * voz(f, t, -0.0015)
            der[a:b] += env * voz(f, t, 0.0015)
        inicio += compas
        k += 1
    # Paso bajo sencillo (media móvil) para quitar brillo, y respiración lenta del volumen.
    kern = np.ones(40) / 40
    izq, der = np.convolve(izq, kern, "same"), np.convolve(der, kern, "same")
    lfo = 0.85 + 0.15 * np.sin(2 * np.pi * np.arange(n) / SR / 23)
    est = np.stack([izq * lfo, der * lfo], axis=1)
    est /= np.abs(est).max()
    # Entrada y salida de 3 s
    f = int(3 * SR)
    est[:f] *= np.linspace(0, 1, f)[:, None]
    est[-f:] *= np.linspace(1, 0, f)[:, None]
    return est


def guardar(est, ruta=SALIDA):
    ruta.parent.mkdir(exist_ok=True)
    datos = (est * 32767 * 0.9).astype(np.int16)
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(datos.tobytes())


if __name__ == "__main__":
    seg = float(sys.argv[1]) if len(sys.argv) > 1 else 480.0
    guardar(generar(seg))
    print(f"música: {seg:.0f} s -> {SALIDA}")
