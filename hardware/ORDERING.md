# Open E-Pin v0.2: ordering for a first build

Everything to buy for a first build of **4 pins** (2 assembled panels of 2 boards), with spares of
the fragile parts. Prices are in USD, taken from the supplier pages on 2026-12-11, before
shipping and tax; stock moves, so check each line when you order. The board parts themselves are
in [`bom/open-e-pin-bom.csv`](bom/open-e-pin-bom.csv) and, in JLCPCB's format, in
[`fab/jlcpcb/`](fab/jlcpcb); the board order settings are in [`fab/README.md`](fab/README.md).

## Summary

| # | What | Where | Qty | Approx. cost |
|---|---|---|---|---|
| 1 | Bare boards, 4 layers 0.8 mm ENIG, 2 x 1 panels | JLCPCB | 5 panels (10 boards) | get the instant quote; typically tens of dollars |
| 2 | Assembly (Standard PCBA, bottom side) with the board parts | JLCPCB | 2 panels (4 boards) | about $160-220 (see below) |
| 3 | Display GDEH0169E02 | Good Display / buy-lcd.com | 5 (one with adapter board) | about $18 each |
| 4 | Battery, ~50-60 mAh LiPo with protection and JST PH lead | GEB (recommended) | 5 | quote on request |
| 5 | Case parts printed in resin (bezel, back cover, button, retainer) | JLC3DP or any SLA service | 5 sets | quote on upload |
| 6 | Case screws, M2 x 8 thread-forming for plastic, 90 deg flat head | McMaster-Carr | 1 pack | under $15 |
| 7 | Tie-tack posts and clutches | Otto Frei | 1 pack posts + 8 clutches | about $47 |
| 8 | Foam tape, foam pad, thermal pad, epoxy | any | 1 each | about $25 |
| 9 | nRF52840 DK (bench firmware + SWD programmer) | DigiKey / Mouser | 1 | $48.95 |
| 10 | Jumper wires and 30 AWG wire (SWD to the test pads) | any | 1 | about $10 |
| 11 | USB-C cable with a slim plug | any | 1 | about $10 |
| 12 | Optional: Power Profiler Kit II (sleep and refresh current) | DigiKey | 1 | $107.30 |
| 13 | Optional: Raspberry Pi Debug Probe (second programmer) | Raspberry Pi resellers | 1 | $12 |

## 1-2. Board and assembly (JLCPCB)

Order settings, panel and the PCBA notes are in [`fab/README.md`](fab/README.md#ordering-at-jlcpcb).
Files: `fab/open-e-pin-gerbers.zip`, `fab/jlcpcb/open-e-pin-bom-jlcpcb.csv`,
`fab/jlcpcb/open-e-pin-cpl-jlcpcb.csv`.

Cost estimate for 2 panels (4 boards), from JLCPCB's assembly price page: Standard PCBA setup
$25.56, stencil $8.21, feeder loading $1.53 for each of the 32 BOM lines (about $49), about
$6.50 of parts per board without the module, plus joints. The module is extra (below).

| Part | Note |
|---|---|
| U1 Raytac MDBT50Q-1MV2 | Not in LCSC stock (C5118826). Buy 5 (one spare) through JLCPCB Global Sourcing, or from [TME](https://www.tme.com/us/en-us/details/mdbt50q-1mv2/iot-wifi-bluetooth-modules/raytac/) (1,252 in stock, $10.61 each at 1, $9.82 at 3) or [SparkFun](https://www.sparkfun.com/nordic-nrf52840-ble-module-mdbt50q-1mv2.html) ($8.95, few in stock) and consign them |
| J3 Hirose FH12-32S-0.5SH(55) | LCSC C597985, only 15 in stock when checked: pre-order to your JLCPCB parts library if needed |
| L1 47 uH | Design part (Taiyo Yuden NRH3010T470MN) not stocked; BOM uses cjiang FNR3010S470MT (C167729), same size. Check its land pattern, or pre-order the Taiyo Yuden part |
| U2 BQ25101YFPR, U4 TPS22916CYFPR | In stock (1,642 and 831). These two 0.4 mm-pitch WCSPs are why the order must be Standard PCBA |

To build boards by hand instead, order the same Gerbers with a stencil and buy the parts in
`bom/open-e-pin-bom.csv` from DigiKey or Mouser; the 0.4 mm WCSPs need a hot-air or reflow
process and inspection.

## 3. Display

**Good Display GDEH0169E02**, 1.69 in round, 400 x 400, Spectra 6, 32-pin FPC.
[buy-lcd.com](https://www.buy-lcd.com/products/gdeh0169e02) (Good Display's shop): $17.58
"EPD only", also "with Adapter Board" and "with ESP32 Kit"; 3 % off above 2 units, 5 % off above 3.
It showed **0 in stock** on 2026-12-11, so email Good Display (via the
[product page](https://www.good-display.com/product/874.html)) for lead time before ordering
anything else with a deadline.

- Buy 5: 4 for the pins and one spare (the FPC tail is folded round the flat and is easy to crack).
- Take one of them **with the adapter board**: wired to the nRF52840 DK it lets you bring up
  the display driver before the boards arrive.
- Do not substitute GDEH0169E01: it is end of life and has a 30-pin FPC.

## 4. Battery

The case takes a cell up to **16 x 13 x 5.0 mm** with a JST PH 2-pin lead (J2 pin 1 = + = red),
plus 1.5 mm of foam. The cell must have its own protection circuit (the board has no separate
battery fuse) and a datasheet, UN 38.3 report and MSDS, which the current x2robotics 051215 cell
does not have.

**Recommended: GEB 501215, 3.7 V 50 mAh**
([product page](https://www.geblipo.com/product/geb-501215-3-7v-50mah-lipo-battery-cell/)).
15 x 12 x 5.0 mm (+/-0.3), 1.2 g. Published limits: charge 4.20 V, standard charge 0.2-0.5 C,
max 1 C (50 mA); charge 0 to 45 C, discharge -10 to 55 C. Seiko protection circuit with
3.0 V cut-off is an option, and so are leads with a connector. UN 38.3 and MSDS are offered per
order. Ask for:

- protection circuit (PCM) fitted, leads about 40 mm, **JST PHR-02 (PH 2.0 mm) housing, red on
  pin 1**;
- the full datasheet, UN 38.3 report and MSDS (and IEC 62133-2 if they have it);
- 5 cells (4 + 1 spare).

With this cell, fit **R1 = 5.62k** (LCSC C25909) instead of 4.53k: 24 mA charge = 0.48 C, inside
its standard range. The firmware's 3.2 V cut-off sits above the PCM's 3.0 V.
Charging between 45 and 60 C is outside this cell's limit (see the README's charger notes).

Fallback with stock in Europe but no published datasheet:
[Ampul 401215 60 mAh with protection](https://ampul.eu/en/battery/4074-li-pol-battery-60mah-37v-401215),
15 x 12 x 4.0 mm, 5.28 EUR, connector not stated. Also usable: the x2robotics 60 mAh cell, once
x2robotics supply a datasheet and UN 38.3 report.

## 5. Case printing

Print `case/out/bezel.stl`, `back_cover.stl`, `button.stl` and `pin_retainer.stl` (one of each per
pin; order 5 sets). The snap-hook barbs are 0.5 mm and the screw pilots 1.7 mm, so use **SLA
resin**, not FDM: for example [JLC3DP](https://jlcpcb.com/3d-printing) standard or tough resin, or
any SLA service. Upload the STLs to get the price; parts this small usually cost a few dollars
each. Check the pilot holes with the first set before printing more.

## 6. Case screws

Two per pin (MP1, MP2): **M2 (2.2 mm) x 8 mm, 90 deg countersunk, thread-forming for plastic,
stainless**, driven from the back into the 1.7 mm pilot in the bezel boss. Case v0.2 has **no
heat-set inserts**: they were dropped because the boss wall was too thin (audit K-1).

- [McMaster-Carr 95893A series](https://www.mcmaster.com/product/95893A165/) (Flat Head
  Thread-Forming Screws for Plastic, M2, 90 deg, 18-8 stainless, 3.8 mm head, packs of 50):
  95893A165 is the 6 mm length, choose the 8 mm length on that page.
- Equivalent: EJOT PT K22 x 8 countersunk, or a PT-style M2 x 8 flat head from
  [Fastener Superstore](https://www.fastenersuperstore.com/products/607542/thread-forming-screws)
  (only sold by the carton of 4,000).

## 7. Pin hardware

Two posts and two clutches per pin (MP3-MP6).

| Part | Otto Frei item | Price | Qty |
|---|---|---|---|
| Tie-tack post, flat 4.7 mm head, 1.15 mm (0.045 in) x 12.7 mm, yellow plated | [766-14](https://ottofrei.com/products/nickel-silver-yellow-plated-0-045-x-1-2-tie-tack-posts-with-flat-heads-packs-of-12) | $7.20 / pack of 12 | 1 pack |
| Tie-tack clutch back for 1.15 mm posts, yellow plated (white plated: 385-62, $5.08) | [386-62](https://www.ottofrei.com/products/tie-tack-clutch-back-1-15mm-flat-back-individual) | $5.00 each | 8 |

Avoid the unplated nickel-silver posts (765-14) for skin contact.

## 8. Consumables

| Part | Use | Spec |
|---|---|---|
| MP11 | Display to bezel | 0.3 mm double-sided foam tape (3M 4914 VHB class), cut to a ring outside the active area |
| MP12 | Battery to back cover | 1.5 mm closed-cell PE or PU foam, 16 x 13 mm per pin |
| MP13 | NTC to cell | 0.5 mm silicone thermal gap pad, 3 x 2 mm per pin |
| MP14 | Post heads | 2-part epoxy, 5 to 30 min |

## 9-10. Programming and bench test

**nRF52840 DK** ([DigiKey NRF52840-DK](https://www.digikey.com/en/products/detail/nordic-semiconductor-asa/NRF52840-DK/8593726),
$48.95, in stock). It is both the bench target (the firmware already has an
`nrf52840dk_nrf52840` overlay) and the programmer: its on-board J-Link drives external boards
through the **Debug out** header P20, so no separate J-Link is needed.

The board has **no Tag-Connect or debug header**: SWD is on 1.0 mm bare test pads on the back.

| Board pad | Signal | DK P20 pin |
|---|---|---|
| TP1 | 3V0 | 3 (VTG, target voltage sense) |
| TP2 | SWDIO | 4 |
| TP3 | SWDCLK | 5 |
| TP4 | RESET | 7 |
| TP5 | GND | any DK GND |

Power the pin from its own battery or USB while programming (Nordic: power the external board
separately; its 3.0 V rail matches the DK's 3 V). For the first boards, solder 30 AWG wire-wrap
wire to the pads and plug female jumper wires onto P20. For more boards, a small printed jig with
spring (pogo) pins over TP1-TP5 saves the soldering; the pads are 2.25 mm apart at the closest,
so 0.68 mm (P50-class) pogo pins fit.

Optional:

- **Raspberry Pi Debug Probe** ([raspberrypi.com](https://raspberrypi.com/products/debug-probe), $12):
  CMSIS-DAP; works with pyOCD or OpenOCD for the nRF52840 (nrfjprog/nrfutil need a J-Link).
- **Nordic Power Profiler Kit II** ([DigiKey NRF-PPK2](https://www.digikey.com/en/products/detail/nordic-semiconductor-asa/NRF-PPK2/13557476),
  $107.30): measures the ~3 uA sleep current and the display refresh current, two of the open
  checks in `docs/audit/STATUS.md` (B-23, C-7, C-17).

## 11. USB-C cable

Any USB 2.0 USB-C cable charges the pin, but the back cover's plug pocket is 13.4 x 7.4 mm, so the
plug's overmold must be smaller than that (measure before buying; many thin cables are about
12 x 6.5 mm). Use it to check audit item K-2 (plug fully mates) on the first case.
