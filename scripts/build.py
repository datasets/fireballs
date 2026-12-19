"""Build the list of fireballs (bright meteors and small asteroid impacts) detected by US government sensors since
1988, from NASA JPL's Center for Near Earth Object Studies Fireball Data API: https://ssd-api.jpl.nasa.gov/fireball.api
Writes data/fireballs.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://ssd-api.jpl.nasa.gov/fireball.api"
FIELDS = ["date", "energy", "impact-e", "lat", "lat-dir", "lon", "lon-dir", "alt", "vel"]


def signed(value, direction, negative):
    if value is None:
        return ""
    return str(-float(value) if direction == negative else float(value))


def main():
    d = json.load(urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120))
    assert d["fields"] == FIELDS and d["signature"]["version"] == "1.2", (d["fields"], d["signature"])
    assert int(d["count"]) == len(d["data"]) > 1000, d["count"]
    rows = []
    for x in d["data"]:
        r = dict(zip(FIELDS, x))
        rows.append([
            r["date"].replace(" ", "T") + "Z",
            signed(r["lat"], r["lat-dir"], "S"),
            signed(r["lon"], r["lon-dir"], "W"),
            r["alt"] or "",
            r["vel"] or "",
            r["energy"],
            r["impact-e"],
        ])
    rows.sort(key=lambda r: r[0])
    with open(ROOT / "data" / "fireballs.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["datetime", "latitude", "longitude", "altitude_km", "velocity_km_s", "radiated_energy_e10j", "impact_energy_kt"])
        w.writerows(rows)
    print(f"{len(rows)} fireballs, {rows[0][0]} to {rows[-1][0]}")


if __name__ == "__main__":
    main()
