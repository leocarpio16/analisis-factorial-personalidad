#!/usr/bin/env bash
# Render final 1080p30 de todas las escenas, 6 en paralelo.
cd "$(dirname "$0")"
cat cola.txt | xargs -P 6 -L 1 bash -c '../.venv/bin/manim --disable_caching --media_dir render "$0" "$1" > "render/logs_final/$1.txt" 2>&1 && echo "listo $1"'
