# validate

- `validate_extension.py`: recomputes every cohort number from the data without importing src/ or scripts/, and checks hashes, receipts and planted corruptions. Recorded result: results/extension-validation.json, 134 of 134 checks.
- `rerun_cohort.py`: clean rerun of the cohort into results/rerun/ with bytecode and the user site off.
- `compare_rerun.py`: compares results/rerun/ with results/extension/ and writes results/rerun.json (refuses to overwrite).
