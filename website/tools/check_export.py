"""Check an exported case card against the site data, claims.json and the seed record it names. Run from the package folder."""
import hashlib
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def main(path):
    card = json.load(open(path))
    data_path = os.path.join(PKG, "website", "dist", "data.json")
    if not os.path.exists(data_path):
        data_path = os.path.join(PKG, "website", "public", "data.json")
    data = json.load(open(data_path))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    if card.get("schema") != 1:
        problems.append("schema is not 1")
    if card.get("data_sha256") != data["data_sha256"] or card.get("package_version") != data["package_version"]:
        problems.append("data_sha256 or package_version does not match the site data")
    missing = [c for c in card.get("claim_ids", []) if c not in claims]
    if missing or not card.get("claim_ids"):
        problems.append(f"claim ids missing from claims.json: {missing}")
    cases = {c["seed"]: c for c in data["cases"]}
    for seed_key, d_key in (("seed", "D"), ("compare_seed", "compare_D")):
        case = cases.get(card.get(seed_key))
        if case is None:
            problems.append(f"{seed_key} {card.get(seed_key)} is not a cohort seed")
            continue
        if card.get(d_key) != case["D"] or case["D"] not in claims["C3"]["display_values"]:
            problems.append(f"{d_key} does not match claim C3 for seed {case['seed']}")
    case = cases.get(card.get("seed"))
    if case:
        rec_path = os.path.join(PKG, card.get("record", ""))
        if card.get("record") != case["record"] or not os.path.isfile(rec_path):
            problems.append("record path does not match the seed")
        elif hashlib.sha256(open(rec_path, "rb").read()).hexdigest() != card.get("record_sha256"):
            problems.append("record_sha256 does not match the seed record on disk")
        else:
            rec = json.load(open(rec_path))
            if f"{rec['diff_random_minus_top']:.3f}" != card.get("D"):
                problems.append("D does not match the seed record")
        lo, hi = claims["C2"]["display_values"][2], claims["C2"]["display_values"][3]
        expect = "below" if float(case["D"]) < float(lo) else "above" if float(case["D"]) > float(hi) else "inside"
        if card.get("interval") != [lo, hi] or card.get("position") != expect:
            problems.append("interval or position does not match claim C2")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS", os.path.basename(path))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
