#!/usr/bin/env python3
"""diff_check.py — Compare a MedaCube portal read-back against the verified load log.

Flags: name mismatches (incl. misspellings) per bin, bin/schedule/dose mismatches,
medications in the log but missing from the portal, and portal entries with no log match.
Usage: python3 diff_check.py --portal portal_readback.json --log ../data/verified_load_log.json
Portal read-back format: [{"name": "...", "bin": "1A", "schedule": "21:00", "pills_per_dose": 1}, ...]
Stdlib only.
"""
import argparse, json, re, sys

def base(name):
    n = name.lower()
    n = re.sub(r"\b\d+(\.\d+)?\s*(mg|mcg|iu|ml)\b", "", n)
    n = re.sub(r"\b(tablet|tablets|capsule|capsules|vitamin)\b", "", n)
    n = re.sub(r"[^a-z0-9]", "", n)
    return n[:-1] if n.endswith("s") else n

def names_match(entry, portal_name):
    p = base(portal_name)
    if p == base(entry["verified_name"]):
        return True
    return p in [base(a) for a in entry.get("aliases", [])] or p == base(entry["cube_name"]) and base(entry["cube_name"]) == base(entry["verified_name"])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--portal", required=True)
    ap.add_argument("--log", required=True)
    a = ap.parse_args()
    log = json.load(open(a.log))
    portal = json.load(open(a.portal))
    by_bin = {p["bin"].strip().upper(): p for p in portal}
    flags = []
    for e in log["entries"]:
        b = e["bin"].upper()
        p = by_bin.get(b)
        if p is None:
            flags.append(f"MISSING IN PORTAL: bin {b} ({e['verified_name']}) not in read-back")
            continue
        if not names_match(e, p["name"]):
            flags.append(f"NAME MISMATCH bin {b}: portal shows '{p['name']}', verified name is '{e['verified_name']}'")
        if str(p.get("schedule", "")) != str(e["schedule"]):
            flags.append(f"SCHEDULE MISMATCH bin {b}: portal '{p.get('schedule')}' vs log '{e['schedule']}'")
        if int(p.get("pills_per_dose", -1)) != int(e["pills_per_dose"]):
            flags.append(f"DOSE MISMATCH bin {b}: portal {p.get('pills_per_dose')} vs log {e['pills_per_dose']}")
    log_bins = {e["bin"].upper() for e in log["entries"]}
    for b, p in by_bin.items():
        if b not in log_bins:
            flags.append(f"UNLOGGED PORTAL ENTRY bin {b}: '{p['name']}' has no verified log entry")
    if flags:
        print(f"{len(flags)} FLAG(S):")
        for f in flags:
            print(" -", f)
        sys.exit(1)
    print("CLEAN: portal read-back matches the verified load log on every bin.")
    sys.exit(0)

if __name__ == "__main__":
    main()
