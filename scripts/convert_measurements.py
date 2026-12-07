"""One-time conversion of the released minisat runtime pickle to a plain .npy (allowed by PACKAGE_STANDARD.md).

Reads measurements.dump only through the sealed restricted unpickler in src/coupcmp/core.py,
writes the uncapped runtime table with np.save(allow_pickle=False), checks the arrays match,
and prints both sha256 values as JSON. Usage: convert_measurements.py <measurements.dump> <out.npy>
"""
import hashlib
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from coupcmp import core  # noqa: E402


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(src, out):
    with open(src, "rb") as f:
        data = core._NumpyOnly(f).load()
    keys = sorted(data.keys())
    table = np.array([[float(t) for t in data[k]] for k in keys], dtype=np.float64)
    np.save(out, table, allow_pickle=False)
    back = np.load(out, allow_pickle=False)
    capped = core.load_minisat(src)
    ok = bool(np.array_equal(back, table) and np.array_equal(np.minimum(back, 900.0), capped))
    print(json.dumps({"source": src, "source_sha256": sha256(src), "npy": out, "npy_sha256": sha256(out),
                      "shape": list(back.shape), "dtype": str(back.dtype), "rows_in_sorted_key_order": True,
                      "arrays_equal": ok}, indent=1))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
