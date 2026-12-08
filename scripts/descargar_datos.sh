#!/usr/bin/env bash
# Descarga los datos crudos a data/raw/. No se suben al repositorio.
set -euo pipefail
cd "$(dirname "$0")/../data/raw"

# Big Five (IPIP, 50 ítems) de Open Psychometrics.
[ -f BIG5.zip ] || curl -fL -o BIG5.zip "https://openpsychometrics.org/_rawdata/BIG5.zip"
unzip -o -q BIG5.zip

# SAPA-Project (Condon y Revelle, 2015), Harvard Dataverse doi:10.7910/DVN/SD7SVE.
# Las URL exactas de los archivos se completan en el bloque 1.
