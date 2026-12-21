#!/usr/bin/env bash
# Regenerate bom/ibom.html from the board, with InteractiveHtmlBom in the KiCad 10 container.
#
#   tools/ibom.sh
#
# Needs podman and uv. Refill the zones (B) and save in KiCad first.
set -euo pipefail
version=2.13.0
cd "$(git rev-parse --show-toplevel)"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
uv pip install -q --target "$tmp/pkgs" --python-version 3.13 "InteractiveHtmlBom==$version" --no-deps
uv pip install -q --target "$tmp/pkgs" --python-version 3.13 jsonschema
cp BabyHuey.kicad_pcb BabyHuey.kicad_pro "$tmp/"
podman run --rm --userns=keep-id -e HOME=/tmp -e INTERACTIVE_HTML_BOM_NO_DISPLAY=1 -e PYTHONPATH=/o/pkgs \
  -v "$tmp":/o -w /o docker.io/kicad/kicad:10.0 \
  python3 -m InteractiveHtmlBom.generate_interactive_bom BabyHuey.kicad_pcb --no-browser \
  --dest-dir out --name-format ibom --checkboxes Sourced,Placed --bom-view left-right --layer-view FB \
  --highlight-pin1 none --include-tracks --include-nets --extra-data-file BabyHuey.kicad_pcb \
  --show-fields Value,mpn,Footprint --group-fields Value,mpn,Footprint
cp "$tmp/out/ibom.html" bom/ibom.html
echo "updated bom/ibom.html"
