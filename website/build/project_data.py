"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SHARED = os.path.abspath(os.path.join(PKG, "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")
SEEDS = [1000, 1001, 1002, 1003, 1004]


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def load(rel):
    return json.load(open(os.path.join(PKG, rel)))


def claim_values(claims, cid):
    return next(c for c in claims if c["id"] == cid)["display_values"]


def seed_cases(claims, primary):
    d_values = claim_values(claims, "C3")
    cases = []
    for i, seed in enumerate(SEEDS):
        rel = f"results/extension/seed{seed}.json"
        rec = load(rel)
        assert f"{primary['D_per_seed'][str(seed)]:.3f}" == d_values[i], f"seed {seed} D differs from claim C3"
        assert f"{rec['diff_random_minus_top']:.3f}" == d_values[i], f"{rel} differs from claim C3"
        cases.append({"seed": seed, "D": d_values[i], "claim": "C3", "record": rel, "record_sha256": sha256(os.path.join(PKG, rel)),
                      "receipt": f"results/extension/receipts/seed{seed}.json.gz"})
    return cases


def chart_rows(claims):
    """CPU-day ranges per arm and pool (claim C6), checked against the per-seed records, plus the full-pool rows (claim C8)."""
    v6 = claim_values(claims, "C6")
    recs = [load(f"results/extension/seed{s}.json") for s in SEEDS]
    rows = []
    spec = [("OUP", "oup", "random", 0), ("OUP", "oup", "top", 2), ("UP", "up", "random", 4), ("UP", "up", "top", 6)]
    for label, arm, pool, k in spec:
        days = [r["arms"][pool][arm]["days"] for r in recs]
        assert f"{min(days):.1f}" == v6[k] and f"{max(days):.1f}" == v6[k + 1], f"{arm} {pool} range differs from claim C6"
        rows.append({"procedure": label, "pool": pool, "low": v6[k], "high": v6[k + 1], "claim": "C6"})
    v8 = claim_values(claims, "C8")
    rows.append({"procedure": "OUP", "pool": "full", "low": v8[3], "high": v8[3], "claim": "C8"})
    rows.append({"procedure": "UP", "pool": "full", "low": v8[4], "high": v8[4], "claim": "C8"})
    return rows


def main():
    unchecked = []
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            # Shared downloads live in the cache beside the projects folder; a copy of the package without it records the gap.
            full = os.path.join(SHARED, rel) if rel.startswith("cache/") else os.path.join(PKG, rel)
            if rel.startswith("cache/") and not os.path.exists(full):
                unchecked.append(rel)
                continue
            assert sha256(full) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    primary = load("results/extension-primary.json")
    assert primary["verdict"] == "supported" and primary["n_finished"] == 5
    data = {"schema": 1, "package_version": "1.0.0", "claims": [{k: c[k] for k in ("id", "text", "display_values", "label")} for c in claims],
            "cases": seed_cases(claims, primary), "chart": chart_rows(claims), "inputs_not_rehashed": unchecked}
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
