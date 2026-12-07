"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import hashlib
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif any(src[k] != c[k] for k in ("text", "display_values", "label")):
            problems.append(f"claim {c['id']} differs from claims.json")
    if len(data["claims"]) != len(claims):
        problems.append("claim count differs")
    primary = json.load(open(os.path.join(PKG, "results", "extension-primary.json")))
    for i, case in enumerate(data["cases"]):
        path = os.path.join(PKG, case["record"])
        rec = json.load(open(path))
        if hashlib.sha256(open(path, "rb").read()).hexdigest() != case["record_sha256"]:
            problems.append(f"{case['record']} hash differs")
        if f"{rec['diff_random_minus_top']:.3f}" != case["D"] or f"{primary['D_per_seed'][str(case['seed'])]:.3f}" != case["D"]:
            problems.append(f"seed {case['seed']} D differs from results")
        if claims["C3"]["display_values"][i] != case["D"]:
            problems.append(f"seed {case['seed']} D differs from claim C3")
        if not os.path.exists(os.path.join(PKG, case["receipt"])):
            problems.append(f"{case['receipt']} missing")
    for row in data["chart"]:
        vals = claims[row["claim"]]["display_values"]
        if row["low"] not in vals or row["high"] not in vals:
            problems.append(f"chart row {row['procedure']} {row['pool']} not in claim {row['claim']}")
    body = json.dumps({k: v for k, v in data.items() if k != "data_sha256"}, sort_keys=True)
    if hashlib.sha256(body.encode()).hexdigest() != data["data_sha256"]:
        problems.append("data_sha256 does not match the projected body")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
