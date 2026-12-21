#!/usr/bin/env bash
# Re-export Gerbers/ and Gerbers.zip from the board, in the KiCad 10 container.
#
#   tools/gerbers.sh
#
# Needs podman. Refill the zones (B) and save in KiCad first: the saved fill is what gets exported.
# Afterwards run tools/gerber_clearance.py on the result.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/G"
cp -r BabyHuey.kicad_pcb BabyHuey.kicad_pro TristanValves.pretty fp-lib-table "$tmp/"
podman run --rm --userns=keep-id -e HOME=/tmp -v "$tmp":/o -w /o docker.io/kicad/kicad:10.0 sh -ec '
  kicad-cli pcb export gerbers -o G/ --no-protel-ext \
    --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts BabyHuey.kicad_pcb
  kicad-cli pcb export drill -o G/ --format excellon --excellon-separate-th --excellon-units in \
    --excellon-zeros-format decimal BabyHuey.kicad_pcb'
rm -f "$tmp"/G/*.gbrjob
cp "$tmp"/G/* Gerbers/
python3 - <<'P'
import os, zipfile
with zipfile.ZipFile('Gerbers.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir('Gerbers')):
        z.write(os.path.join('Gerbers', f))
P
echo "updated Gerbers/ and Gerbers.zip"
