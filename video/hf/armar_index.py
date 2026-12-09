"""Escribe index.html: monta las escenas que ya existen en compositions/ con su voz y la música.

Uso: python video/hf/armar_index.py [--hasta E06]   (sin --hasta, monta todas las que existan)
"""

import argparse
import json
import re
from pathlib import Path

HF = Path(__file__).resolve().parent
AFT = json.loads(re.search(r"window\.AFT = (.*);\n", (HF / "assets" / "datos.js").read_text()).group(1))

p = argparse.ArgumentParser()
p.add_argument("--hasta", default="E15")
args = p.parse_args()

ESCENAS = [e for e in AFT["inicio"] if e not in ("E00", "E01") and e <= args.hasta
           and (HF / "compositions" / f"{e.lower()}.html").exists()]
ini, dur = AFT["inicio"], AFT["dur"]
fin = ini[ESCENAS[-1]] + dur[ESCENAS[-1]] if ESCENAS else ini["E01"] + dur["E01"]
fin = round(fin, 3)

hosts = [f'''      <div id="intro" data-composition-id="intro" data-composition-src="compositions/intro.html"
        data-start="0" data-duration="{ini['E01'] + dur['E01']:.3f}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080"></div>''']
audios = [f'      <audio id="voz-e01" class="clip" src="assets/E01.mp3" data-start="{ini["E01"] + AFT["entrada"]:.3f}" data-duration="{AFT["voz"]["E01"]:.3f}" data-track-index="2" data-volume="1"></audio>']
for e in ESCENAS:
    c = e.lower()
    hosts.append(f'''      <div id="{c}" data-composition-id="{c}" data-composition-src="compositions/{c}.html"
        data-start="{ini[e]:.3f}" data-duration="{dur[e]:.3f}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080"></div>''')
    audios.append(f'      <audio id="voz-{c}" class="clip" src="assets/{e}.mp3" data-start="{ini[e] + AFT["entrada"]:.3f}" data-duration="{AFT["voz"][e]:.3f}" data-track-index="2" data-volume="1"></audio>')

html = f'''<!doctype html>
<html lang="es" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>
    <script src="assets/datos.js"></script>
    <script src="assets/af.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #ffffff; }}
      #root {{ position: relative; width: 1920px; height: 1080px; }}
      /* Estilo común de las escenas E02–E15 */
      .af-mono {{ font-family: "IBM Plex Mono", monospace; color: #111; }}
      .af-serif {{ font-family: "EB Garamond", serif; font-style: italic; color: #111; }}
      .af-sans {{ font-family: "Inter", sans-serif; font-weight: 900; color: #111; letter-spacing: -0.03em; }}
      .af-gris {{ color: #6f6f6f; }}
      .af-num {{ font-family: "Inter", sans-serif; font-weight: 900; color: #111; letter-spacing: -0.03em; line-height: 0.9; font-size: 150px; }}
      .af-dato {{ position: absolute; right: 120px; top: 110px; min-width: 420px; }}
      .af-dato .af-mono {{ font-size: 28px; margin-top: 10px; }}
      .af-clave {{ position: absolute; left: 0; right: 0; top: 46px; text-align: center; font-size: 104px; line-height: 1.1; }}
      .af-plano {{ position: absolute; inset: -60px; background-image: radial-gradient(circle, #c9c9c9 2.4px, transparent 2.9px); background-size: 48px 48px; }}
      .af-pie {{ position: absolute; left: 0; right: 0; bottom: 56px; text-align: center; font-size: 34px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{fin:.3f}" data-width="1920" data-height="1080">
{chr(10).join(hosts)}
{chr(10).join(audios)}
      <audio id="musica" class="clip" src="assets/musica.mp3" data-start="0" data-duration="{fin:.3f}" data-track-index="3" data-volume="0.12" data-fade-in="2" data-fade-out="2"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
(HF / "index.html").write_text(html)
print("index.html:", ["E01"] + ESCENAS, f"{fin:.3f} s")
