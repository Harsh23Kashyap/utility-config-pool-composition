"""Independent validator for the sealed extension cohort.

Reads only raw outputs (results/extension/*.json, progress.jsonl, receipts), the
minisat measurements file and the definitions in PROTOCOL.md and arXiv 2405.18246
(log-Laplace utility, kappa_0 = 60, a = 1). Imports nothing from src/ or scripts/.

Usage: python validate/validate_extension.py [output_json]
"""
import copy
import gzip
import hashlib
import json
import math
import os
import pickle
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(PKG, "..", "..", "cache", "datasets", "coup-icar", "measurements.dump")
DATA_SHA = "41dfd327607b88ecade378cea2b022de33d8b3a3f9a2cc57162431e122947882"
SEEDS = [1000, 1001, 1002, 1003, 1004]
POOL, TOP, N_CONF, N_INST = 100, 150, 972, 20118
TOL = 1e-9
CAP = 900.0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


class Restricted(pickle.Unpickler):
    ALLOWED = {("numpy", "dtype"), ("numpy.core.multiarray", "scalar"), ("numpy._core.multiarray", "scalar")}

    def find_class(self, module, name):
        if (module, name) not in self.ALLOWED:
            raise pickle.UnpicklingError(f"blocked global {module}.{name}")
        return super().find_class(module, name)


def u_ll(t, k0=60.0, a=1.0):
    return 1 - 0.5 * (t / k0) ** a if t < k0 else 0.5 * (k0 / t) ** a


def true_utilities():
    with open(DATA, "rb") as f:
        meas = Restricted(f).load()
    # configuration index = position in byte-sorted configuration strings; runtimes capped at
    # 900 s as PROTOCOL.md states (timeouts are stored as inf)
    rows = [meas[k] for k in sorted(meas)]
    return [sum(u_ll(min(float(t), CAP)) for t in r) / len(r) for r in rows], [len(r) for r in rows]


def t_cdf(x, df=4, n=20000):
    # Simpson integration of the Student t density from 0 to |x|
    c = math.gamma((df + 1) / 2) / (math.sqrt(df * math.pi) * math.gamma(df / 2))
    f = lambda s: c * (1 + s * s / df) ** (-(df + 1) / 2)
    h = abs(x) / n
    area = f(0) + f(abs(x)) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    area *= h / 3
    return 0.5 + math.copysign(area, x)


def t_quantile(p, df=4):
    lo, hi = 0.0, 50.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_cdf(mid, df, 4000) < p else (lo, mid)
    return (lo + hi) / 2


def stats(ds):
    n = len(ds)
    m = sum(ds) / n
    sd = math.sqrt(sum((d - m) ** 2 for d in ds) / (n - 1))
    t = m / (sd / math.sqrt(n))
    q = t_quantile(0.975, n - 1)
    return {"mean_D": m, "sd_D": sd, "t": t, "df": n - 1, "p_one_sided": 1 - t_cdf(t, n - 1),
            "ci95": [m - q * sd / math.sqrt(n), m + q * sd / math.sqrt(n)], "seeds_D_positive": sum(d > 0 for d in ds)}


def check(outputs, primary, progress, receipts, util):
    """Return a list of (name, ok, detail). Pure function of its inputs."""
    out = []
    add = lambda name, ok, detail="": out.append((name, bool(ok), detail))
    ranked = sorted(range(N_CONF), key=lambda i: -util[i])
    top150 = set(ranked[:TOP])
    add("seed set", sorted(outputs) == SEEDS, str(sorted(outputs)))
    ds = {}
    for s in SEEDS:
        r = outputs.get(s)
        if r is None:
            add(f"seed {s} present", False)
            continue
        add(f"seed {s} header", r.get("seed") == s and r.get("pool") == POOL and r.get("top") == TOP and r.get("eps") == 0.09)
        ratios = {}
        for arm in ("random", "top"):
            a = r["arms"][arm]
            cf = a["configs"]
            add(f"seed {s} {arm} membership", len(cf) == POOL and len(set(cf)) == POOL and all(isinstance(c, int) and 0 <= c < N_CONF for c in cf))
            if arm == "top":
                add(f"seed {s} top pool within top 150", set(cf) <= top150, f"{len(set(cf) - top150)} outside")
            best = max(util[c] for c in cf)
            gaps = sorted(best - util[c] for c in cf)
            med = (gaps[POOL // 2 - 1] + gaps[POOL // 2]) / 2
            add(f"seed {s} {arm} max_gap", abs(gaps[-1] - a["max_gap"]) < TOL, f"{gaps[-1]} vs {a['max_gap']}")
            add(f"seed {s} {arm} median_gap", abs(med - a["median_gap"]) < TOL, f"{med} vs {a['median_gap']}")
            for proc in ("oup", "up"):
                p = a[proc]
                add(f"seed {s} {arm} {proc} days positive", p["days"] > 0)
                add(f"seed {s} {arm} {proc} pick_gap in pool range", -TOL <= p["pick_gap"] <= gaps[-1] + TOL)
                if arm == "random":
                    add(f"seed {s} {arm} {proc} share_time_far in [0,1]", p["share_time_far"] is not None and 0 <= p["share_time_far"] <= 1)
            lr = math.log10(a["up"]["days"] / a["oup"]["days"])
            add(f"seed {s} {arm} log10_ratio", abs(lr - a["log10_ratio"]) < TOL, f"{lr}")
            ratios[arm] = lr
        if "random" in ratios and "top" in ratios:
            add(f"seed {s} random and top pools differ", set(r["arms"]["random"]["configs"]) != set(r["arms"]["top"]["configs"]))
        d = ratios["random"] - ratios["top"]
        ds[s] = d
        add(f"seed {s} D matches seed file", abs(d - r["diff_random_minus_top"]) < TOL, f"{d}")
        add(f"seed {s} D matches primary", abs(d - primary["D_per_seed"].get(str(s), float("nan"))) < TOL)
        rc = receipts.get(s)
        add(f"seed {s} receipt", rc is not None and str(rc.get("returncode")) == "0" and abs(json.loads(rc["stdout"])["diff"] - d) < TOL)
    add("progress: 5 of 5 exit 0", sorted(p["seed"] for p in progress if p.get("returncode") == 0) == SEEDS)
    add("D_per_seed keys", sorted(primary["D_per_seed"]) == [str(s) for s in SEEDS])
    if len(ds) == 5:
        st = stats([ds[s] for s in SEEDS])
        for k in ("mean_D", "sd_D", "t"):
            add(f"primary {k}", abs(st[k] - primary[k]) < 1e-9, f"{st[k]} vs {primary[k]}")
        add("primary df", st["df"] == primary["df"])
        add("primary p (reported to 3 significant figures)", abs(st["p_one_sided"] - primary["p_one_sided"]) < 5e-6, f"{st['p_one_sided']}")
        add("primary ci95", all(abs(x - y) < 1e-6 for x, y in zip(st["ci95"], primary["ci95"])), str(st["ci95"]))
        add("seeds_D_positive", st["seeds_D_positive"] == primary["seeds_D_positive"])
        add("n_finished", primary["n_finished"] == 5)
        supported = st["mean_D"] >= 0.2 and st["p_one_sided"] < 0.05 and st["seeds_D_positive"] == 5
        tie = -0.1 < st["ci95"][0] and st["ci95"][1] < 0.1
        verdict = "supported" if supported else ("tie" if tie else "inconclusive")
        add("verdict per PROTOCOL.md", verdict == primary["verdict"], verdict)
        return out, st
    return out, None


def main():
    res = os.path.join(PKG, "results")
    inputs = {}
    outputs = {}
    for s in SEEDS:
        rel = f"results/extension/seed{s}.json"
        inputs[rel] = sha256(os.path.join(PKG, rel))
        outputs[s] = json.load(open(os.path.join(PKG, rel)))
    for rel in ("results/extension-primary.json", "results/extension/progress.jsonl"):
        inputs[rel] = sha256(os.path.join(PKG, rel))
    receipts = {}
    for s in SEEDS:
        rel = f"results/extension/receipts/seed{s}.json.gz"
        inputs[rel] = sha256(os.path.join(PKG, rel))
        receipts[s] = json.load(gzip.open(os.path.join(PKG, rel)))
    primary = json.load(open(os.path.join(res, "extension-primary.json")))
    progress = [json.loads(l) for l in open(os.path.join(res, "extension", "progress.jsonl")) if l.strip()]
    data_sha = sha256(DATA)
    inputs["cache/datasets/coup-icar/measurements.dump"] = data_sha
    util, lens = true_utilities()

    base, st = check(outputs, primary, progress, receipts, util)
    base = [("data sha256 matches PROTOCOL.md", data_sha == DATA_SHA, data_sha),
            ("data shape 972 x 20118", len(util) == N_CONF and set(lens) == {N_INST}, f"{len(util)} configs")] + base

    def corrupt(fn):
        o, p = copy.deepcopy(outputs), copy.deepcopy(primary)
        fn(o, p)
        try:
            res_, _ = check(o, p, progress, receipts, util)
        except (KeyError, TypeError, ValueError):
            return True  # malformed input is a rejection
        return not all(ok for _, ok, _ in res_)

    def reorder(o, p):  # swap the D values of two seeds in the primary record
        a, b = p["D_per_seed"]["1000"], p["D_per_seed"]["1001"]
        p["D_per_seed"]["1000"], p["D_per_seed"]["1001"] = b, a

    def reorder_pools(o, p):  # swap two seeds' output files
        o[1000], o[1001] = o[1001], o[1000]

    def score(o, p):
        o[1002]["arms"]["top"]["oup"]["days"] *= 1.01

    def mean_change(o, p):
        p["mean_D"] += 0.01

    def membership(o, ranked=sorted(range(N_CONF), key=lambda i: -util[i])):
        cf = o[1003]["arms"]["top"]["configs"]
        outsider = next(c for c in ranked[TOP:] if c not in cf)
        cf[0] = outsider

    def label_flip(o, p):
        a = o[1004]["arms"]
        a["random"], a["top"] = a["top"], a["random"]

    def verdict_flip(o, p):
        p["verdict"] = "inconclusive"

    tests = [("swap two seeds' D in the primary record", reorder), ("swap two seed output files", reorder_pools),
             ("change one OUP time by 1 percent", score), ("change the reported mean D by 0.01", mean_change),
             ("replace a top-pool member with a configuration outside the top 150", lambda o, p: membership(o)),
             ("swap the random and top arm labels in one seed", label_flip), ("flip the verdict label", verdict_flip)]
    corruption = [{"name": n, "rejected": corrupt(f)} for n, f in tests]
    checks = [{"name": n, "ok": ok, "detail": d} for n, ok, d in base]
    passed = all(c["ok"] for c in checks) and all(t["rejected"] for t in corruption)
    rec = {"validator": "validate/validate_extension.py", "inputs": inputs, "passed": passed,
           "n_checks": len(checks), "n_checks_ok": sum(c["ok"] for c in checks),
           "checks": checks, "corruption_tests": corruption,
           "recomputed": {"primary_endpoint": st["mean_D"] if st else None, **(st or {})}}
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(res, "extension-validation.json")
    with open(target, "x") as f:
        json.dump(rec, f, indent=1)
    print(json.dumps({"passed": passed, "checks_ok": f"{rec['n_checks_ok']}/{len(checks)}",
                      "rejected": f"{sum(t['rejected'] for t in corruption)}/{len(corruption)}",
                      "failed": [c["name"] for c in checks if not c["ok"]]}))


if __name__ == "__main__":
    main()
