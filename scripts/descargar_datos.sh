#!/usr/bin/env bash
# Descarga los datos crudos a data/raw/. No se suben al repositorio.
set -euo pipefail
cd "$(dirname "$0")/../data/raw"

# Big Five (IPIP, 50 ítems) de Open Psychometrics.
[ -f BIG5.zip ] || curl -fL -o BIG5.zip "https://openpsychometrics.org/_rawdata/BIG5.zip"
unzip -o -q BIG5.zip

# SAPA-Project (Condon y Revelle, 2015), Harvard Dataverse doi:10.7910/DVN/SD7SVE.
# Licencia CC0 1.0. Se usan los ID de archivo de la API de Dataverse.
DV="https://dataverse.harvard.edu/api/access/datafile"
mkdir -p SAPA
while read -r id nombre; do
  [ -f "SAPA/$nombre" ] || curl -fsL -o "SAPA/$nombre" "$DV/$id"
done <<'LISTA'
11016302 sapaTempData696items08dec2013thru26jul2014.RData
2690386 ItemInfo696.csv
2690389 ItemLists.csv
2690388 superKey696.csv
11016301 demographic_codes.txt
LISTA
