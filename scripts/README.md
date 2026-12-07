# scripts

- `baseline.py`: Figure 1 minisat baseline on all 972 configurations (`--out` is required; refuses to overwrite).
- `dev_power.py`: development seeds 1 to 3, used to fix the cohort size before sealing.
- `run_extension.py`: the sealed cohort runner for seeds 1000 to 1004; refuses to start if the seal in results/freeze.json is broken or results exist.
- `ext_worker.py`: one cohort unit (one seed, random pool and top pool, OUP and UP).

All read the data from `../../cache/datasets/coup-icar/measurements.dump`; see environment/README.md.
