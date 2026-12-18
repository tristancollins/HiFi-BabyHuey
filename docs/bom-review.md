# BoM review (December 2026)

Mouser's site could not be read automatically, so **stock is not confirmed**. Lifecycle notes come from distributor listings and manufacturer notices found by search, and some may be out of date.

## Check live stock

1. Upload [mouser-check.csv](mouser-check.csv) to Mouser's BOM tool.
2. Map `Manufacturer Part Number`, `Quantity` and `Customer Part Number`.
3. Export the result and use it to update `BabyHuey.xlsx` and the part numbers in the schematic.

The CSV holds the current parts, the proposed replacements, and alternatives to compare. **Don't order from it as it stands**: the alternatives are extra to the main parts.

## Needs replacing

| Ref | Current | Found | Proposed |
|---|---|---|---|
| Q201 | FQPF8N60C | Obsolete; last-buy date was December 2022 | See the Q201 section below |
| Q305, Q308, Q405, Q408 | STU9HN65M2 | Discontinued; Mouser was selling remaining stock | STU7N60M2: same package and G-D-S pinout, listed as active |
| C209 | 517D106M160CC6AE3 | Obsolete | UCS2C100MPD (10 x 16 mm, 5 mm pitch). UPW2C100MPD, noted in the spreadsheet, is obsolete too |

## At risk: check first

| Ref | Part | Concern |
|---|---|---|
| Q202 | FQPF7P20 | Listed as active, but little stock found. Alternative: IRFI9640GPBF (200 V, isolated) |
| 2N5551 (12) | Central 2N5551 | onsemi's version is discontinued. Central's status not found; Diotec also makes one |
| C206, C211, C304, C305, C404, C405 | UPS2C470MHD1TO | Another part in this Nichicon series is obsolete |
| D101-D104 | SF51-B | No listing found. These don't need to be fast diodes; SB550A-E3/54 is already noted in the spreadsheet |
| C302, C303, C402, C403 | MKP10-.226305P22 | No listing found. WIMA MKP1J032205F00JSSD was showing Mouser stock |

## Changes for ratings

| Ref | Proposed | Why |
|---|---|---|
| R208 | PR02000202209JR500 (22R 2 W) | Issue #6. 10 mm body, so it needs a longer footprint |
| R209 | PR02000201009JR500 (10R 2 W) | To match. Confirm the part number |
| R206, R207 | 1k MBB02070C1001FRP | Issue #6. Already on the BoM |
| C205 | 500LXW47MEFR18X25 (500 V) | Same footprint, 27 mm tall |
| R202, R210 | VR37000001004JA100, VR37000003303JA100 | High-voltage type. 10 mm body, so they need a longer footprint |

## Listed as active

EST477M100AN5AA, 228CKS025M, EEU-EE2W470S, UF4007, Bourns 3339P trimmers and CL-140. Parts not mentioned in this document were not checked.

## Sheet corrections

Already made in the CSV:

- 220k 2W: FMF200FTE52-220K, to match the schematic.
- R323 and R423: 22k only. The 33k and 39k lines are removed.

Still to do:

- R213 is "TBD" in the schematic and not on the BoM. Give it a value or mark it DNP.

## Q201: choosing the alternative FET

A rough simulation of switch-on, with the valves cold and C205 already charged to 430 V:

| | Peak power in Q201 | Peak current | Time above 25 W |
|---|---|---|---|
| C208 = 10u (now) | about 104 W | 257 mA | 170 ms |
| C208 = 47u | about 24 W | 57 mA | none |

About 13 J ends up as heat in Q201 either way. A larger C208 spreads it over a longer time.

- **Choose on safe operating area (SOA) and heat handling, not just voltage.** FQPF8N60C is 2.6 C/W junction to case.
- **onsemi's suggested replacement, FCPF600N65S3R0L-F154, is a smaller switching part.** Check its SOA curve before using it here.
- **SPP17N80C3** (issue #7) is a much bigger device, rated 208 W or more at the case, so it looks better suited. Two cautions:
  - It is marked "not recommended for new designs".
  - Its tab is probably live, so it needs insulating and more heatsink clearance.
- **A larger C208 is worth considering, with R206 at 1k.** R206 limits the current C208 can push into D209 and the gate if B+ is shorted. It would need an 18 mm footprint, and B+ would rise more slowly.

To settle once the forum posts are available.
