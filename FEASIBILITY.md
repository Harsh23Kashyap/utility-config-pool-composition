# Feasibility

Checked 2026-12-02 on an Apple M4 Pro laptop, macOS 26.7.3, CPU only.

## Tools and install

- uv 0.11.31 (Homebrew). Commands used: `uv lock` then `uv sync` in environment/ (pyproject.toml pins numpy 2.2.6 and pytest 8.4.2, Python 3.12.13 chosen by uv).
- Lockfile: environment/uv.lock, sha256 fcaea560f4af65295ce9cc6229f31be23ec9680d943137bc260f88a9852c097f.
- No npm packages and no release binaries are used.

## Pinned inputs

| Input | Source | Version | sha256 |
|---|---|---|---|
| measurements.dump (minisat, 972 configurations x 20,118 instances) | https://www.cs.ubc.ca/~drgraham/datasets/dataset_icar.zip, member dataset_icar/minisat_cnfuzzdd/measurements.dump | zip Last-Modified 26 Apr 2022, member CRC 0x65f4a444 | 41dfd327607b88ecade378cea2b022de33d8b3a3f9a2cc57162431e122947882 |
| Paper | https://arxiv.org/abs/2405.18246 | v3 | cf3b79e45a1b28481285d35ad008bc20106f3ee9ea27cb8f10d8a1777092e39d (PDF) |

The authors' code (https://github.com/drgrhm/coup at 8f55ae6b39dab91f9a6dff0308fa8ee847295358) has no license. It was read, not run, and nothing from it is in the public files; src/coupcmp/core.py is a separate implementation.

## Preflight

- Pickle opcode scan: 2 globals (numpy dtype, numpy scalar), no other code-running globals. Loaded with a restricted unpickler.
- Loaded table: shape 972 x 20,118, minimum 0.003 s, maximum 900 s after the cap.
- Unit tests: 7 of 7 passed (`environment/.venv/bin/python -m pytest -q tests`).
- Smoke run (50 configurations, seed 1, log-Laplace, target epsilon 0.2): OUP 2.35 CPU days simulated in 0.8 s wall; UP 31.0 CPU days in 2.8 s wall.
- Full baseline wall time: see BASELINE_FIDELITY.md (OUP log-Laplace on all 972 configurations took 37.9 s wall).

## Fit to the gate

Every run is an array lookup, so the cost is Python loop time, not solver time, and results do not depend on this machine's speed. Data on disk: 235 MB in the shared cache, nothing large inside the package.
