"""Write the JLCPCB assembly files to ../fab/jlcpcb/ from design.py and the KiCad position file.

  open-e-pin-bom-jlcpcb.csv  Comment, Designator, Footprint, LCSC Part #  (JLCPCB's BOM template)
  open-e-pin-cpl-jlcpcb.csv  Designator, Mid X, Mid Y, Layer, Rotation   (JLCPCB's CPL template)

Run after gen_fab.sh has written ../fab/assembly/open-e-pin-pos.csv (gen_fab.sh calls it).
LCSC numbers below were matched against JLCPCB's parts library on 2026-12-11; stock moves,
so check each line on the BOM page of the order. Where the design's part had no LCSC stock,
the LCSC column names an equivalent and SUBSTITUTE says why.
"""
import csv
import os
import sys

import design

HERE = os.path.dirname(os.path.abspath(__file__))
FAB = os.path.join(HERE, "..", "fab")

# Design part number -> LCSC number.
LCSC = {
    "GRM155R61E105KA12D": "C77009",
    "GRM155R61A105KE15D": "C76999",
    "GRM155R71C104KA88D": "C71629",
    "GRM155R61A475MEAAD": "C335105",
    "GRM188R71H105KAAL": "C5199872",
    "GRM188R61E475KE11D": "C90057",
    "NSR0530HT1G": "C556393",
    "APHHS1005SURCK": "C2852592",
    "MF-FSMF010X-2": "C210355",
    "USB4105-GF-A-060": "C3025063",
    "S2B-PH-SM4-TB(LF)(SN)": "C295747",
    "FH12-32S-0.5SH(55)": "C597985",
    "NRH3010T470MN": "C167729",
    "DMG2305UX-7": "C150470",
    "DMG1012T-7": "C20512",
    "NX3008NBK,215": "C179399",
    "RC0402FR-074K53L": "C79537",
    "RC0402FR-0710ML": "C138067",
    "RC0402FR-07100KL": "C25741",
    "RC0402FR-075K1L": "C25905",
    "RL0603FR-070R47L": "C326953",
    "RC0402FR-072K2L": "C25879",
    "RC0402FR-0710KL": "C25744",
    "RC0402FR-07470KL": "C137976",
    "RC0402FR-071KL": "C11702",
    "NCP15XH103F03RC": "C77131",
    "EVQ-P7A01P": "C79167",
    "MDBT50Q-1MV2": "C5118826",
    "BQ25101YFPR": "C478468",
    "TPS7A0230PDBVR": "C3747031",
    "TPS22916CYFPR": "C2680319",
    "USBLC6-2SC6": "C7519",
}

# Where the LCSC number is not the design's exact part.
SUBSTITUTE = {
    "GRM188R71H105KAAL": "Samsung CL10B105KB8NQNC (1 uF 50 V X7R 0603), the Murata part is not stocked",
    "NRH3010T470MN": "cjiang FNR3010S470MT (47 uH, 3 x 3 x 1.0 mm, 350 mA), the Taiyo Yuden part is "
                     "not stocked; check its land pattern against L1 or consign NRH3010T470MN",
    "RC0402FR-074K53L": "UNI-ROYAL 0402WGF4531TCE (4.53k 1% 0402)",
    "RC0402FR-07100KL": "UNI-ROYAL 0402WGF1003TCE (basic part)",
    "RC0402FR-075K1L": "UNI-ROYAL 0402WGF5101TCE (basic part)",
    "RC0402FR-072K2L": "UNI-ROYAL 0402WGF2201TCE (basic part)",
    "RC0402FR-0710KL": "UNI-ROYAL 0402WGF1002TCE (basic part)",
    "RC0402FR-071KL": "UNI-ROYAL 0402WGF1001TCE (basic part)",
}

# Not placed by the assembler: bare test pads, fiducials, holes.
SKIP = ("TP", "FID", "H")


def refkey(r):
    return r.rstrip("0123456789"), int("".join(c for c in r if c.isdigit()) or 0)


def package(fp):
    name = fp.split(":", 1)[1]
    for size in ("0402", "0603", "0805"):
        if f"_{size}_" in name:
            return size
    return name


def skip(ref):
    return ref.rstrip("0123456789") in SKIP


def main():
    out = os.path.join(FAB, "jlcpcb")
    os.makedirs(out, exist_ok=True)

    groups = {}
    for ref, (_sym, fp, value, _note, _block) in design.PARTS.items():
        if skip(ref):
            continue
        _mfr, mpn, _desc = design.MPN[ref]
        if mpn not in LCSC:
            raise SystemExit(f"no LCSC number for {ref} ({mpn})")
        groups.setdefault((value, package(fp), mpn), []).append(ref)

    with open(os.path.join(out, "open-e-pin-bom-jlcpcb.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #", "Design part number", "Substitute"])
        for (value, pkg, mpn), refs in sorted(groups.items(), key=lambda g: refkey(min(g[1], key=refkey))):
            refs.sort(key=refkey)
            w.writerow([value, ",".join(refs), pkg, LCSC[mpn], mpn, SUBSTITUTE.get(mpn, "")])

    placed = {r for refs in groups.values() for r in refs}
    rows = []
    with open(os.path.join(FAB, "assembly", "open-e-pin-pos.csv"), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["Ref"] not in placed:
                continue
            rot = float(row["Rot"]) % 360
            rows.append([row["Ref"], f"{float(row['PosX']):.4f}mm", f"{float(row['PosY']):.4f}mm",
                         row["Side"].capitalize(), f"{rot:g}"])
    missing = placed - {r[0] for r in rows}
    if missing:
        raise SystemExit("not in the position file: " + ", ".join(sorted(missing)))
    rows.sort(key=lambda r: refkey(r[0]))
    with open(os.path.join(out, "open-e-pin-cpl-jlcpcb.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        w.writerows(rows)
    print(f"wrote {os.path.normpath(out)}: {len(groups)} BOM lines, {len(rows)} placements")


if __name__ == "__main__":
    sys.exit(main())
