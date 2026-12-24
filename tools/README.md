# Tools

Scripts used while preparing rev 3. Run them from the repo root. They need
[uv](https://docs.astral.sh/uv/) for the Python ones and [Podman](https://podman.io/) for the ones that use KiCad
(the `docker.io/kicad/kicad:10.0` image). Nothing here changes the design files; `gerbers.sh`, `ibom.sh`, `orders.py` and `checklist.py` overwrite their own outputs.

| Script | What it does | Run time |
|---|---|---|
| `check.sh [ref]` | ERC and DRC (with schematic parity) on the working tree and on a git ref (default `HEAD`), then lists new and gone violations | about 1 min |
| `gerber_clearance.py` | Measures copper gaps in the exported Gerbers by net, against the net-class rules: high-voltage nets to ground, high-voltage net pairs, NPTH holes to copper | under a minute |
| `gerbers.sh` | Re-exports `Gerbers/` and `Gerbers.zip` | a few s |
| `ibom.sh` | Regenerates `bom/ibom.html` (InteractiveHtmlBom) | a few s |
| `board_geometry.py` | Exports the board's copper and part outlines to JSON, for `plot_nets.py` and `ground_noise.py` (runs in the KiCad container) | a few s |
| `plot_nets.py` | Draws an area of the board with chosen nets highlighted, both layers in one picture | a few s |
| `ground_noise.py` | Rough model of hum coupling through the ground copper: micro-volts at the input and feedback ground points per amp in each current path | about 30 s |
| `q201_switch_on.py` | Rough switch-on model of the HT ripple filter: Q201's peak power, heat and chip temperature, and B+ ripple, for three gate networks | under a minute |
| `mouser.py` | Mouser stock and price lookup (read-only search API) | a few s |
| `digikey.py` | The same for Digikey UK | a few s |
| `orders.py` | Makes the Mouser and Digikey order lists (`bom/order-*.csv` and two sheets) from the main sheet of `BabyHuey.xlsx` | a few s |
| `heights.py` | Looks up the height or size of each part in the Digikey order, for `docs/digikey-heights.csv` | under a minute |
| `checklist.py` | Makes `docs/build-checklist.md` and `.pdf`, after checking its parts against the board | a few s |

## Examples

```sh
# Did my edits add any DRC or ERC errors, compared with master?
tools/check.sh master

# After exporting Gerbers: are the high-voltage clearances right in the files themselves?
uv run --with gerbonara --with shapely tools/gerber_clearance.py Gerbers BabyHuey.kicad_pro

# Pictures of chosen nets
podman run --rm --userns=keep-id -e HOME=/tmp -v "$PWD":/o -w /o docker.io/kicad/kicad:10.0 \
  python3 tools/board_geometry.py BabyHuey.kicad_pcb board.json
uv run --with matplotlib tools/plot_nets.py board.json plate.png 60 152 128 196 /Channel_1/PlateA /Channel_1/Input

# Ground-noise model (refill zones in KiCad and save first)
uv run --with numpy --with scipy --with matplotlib tools/ground_noise.py board.json

# Switch-on model
uv run --with numpy --with scipy tools/q201_switch_on.py

# Stock check: needs a Mouser Search API key in MOUSER_SEARCH_KEY or ~/.config/mouser.env
python3 tools/mouser.py pn 594-5083NW220K0J 282838-6

# The same at Digikey: needs DIGIKEY_CLIENT_ID and DIGIKEY_CLIENT_SECRET, or ~/.config/digikey.env
python3 tools/digikey.py pn HSE-B20380-040H-ND 2N5551BU

# Remake the order lists after editing the BoM
uv run --with openpyxl tools/orders.py

# Remake the build checklist (the PDF needs headless Chrome)
python3 tools/heights.py > docs/digikey-heights.csv
python3 tools/checklist.py
```

## Notes

- `gerber_clearance.py` needs Gerbers with net attributes. KiCad 10's `kicad-cli pcb export gerbers` adds them;
  the Dec 2023 set had none. It exits with status 1 if a high-voltage net is closer to ground than its rule.
  Tested against the Dec 2023 board (re-exported with KiCad 10): it finds the 0.51 mm fault.
- `ground_noise.py` and `q201_switch_on.py` are models with rough values. Use them to compare layouts or parts,
  not as measurements. Their results are quoted in `docs/layout-trial.md` and `docs/bom-review.md`.
- `ground_noise.py` and `q201_switch_on.py` have this board's reference designators and values written in.
