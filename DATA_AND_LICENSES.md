# Data and licenses

| Item | Source | Version or hash | License | In this repository |
|---|---|---|---|---|
| Our code (src/, scripts/, tests/, validate/, website/ source) | this project | n/a | MIT (LICENSE) | yes |
| minisat CNFuzzDD runtime measurements (measurements.dump, 972 configurations by 20,118 instances) | https://www.cs.ubc.ca/~drgraham/datasets/dataset_icar.zip, member dataset_icar/minisat_cnfuzzdd/measurements.dump | sha256 41dfd327607b88ecade378cea2b022de33d8b3a3f9a2cc57162431e122947882 | none stated | no; download steps in environment/README.md |
| Paper: Graham and Leyton-Brown, ICLR 2025 | https://arxiv.org/abs/2405.18246 | v3 | arXiv default license | no; cited only |
| COUP code | https://github.com/drgrhm/coup | 8f55ae6b39dab91f9a6dff0308fa8ee847295358 | no license file | no; OUP and UP were reimplemented from the paper |
| Python packages (numpy 2.2.6, pytest 8.4.2) | PyPI, pinned in environment/uv.lock | see uv.lock | BSD-3-Clause and MIT | no; installed by uv |
| Vite and TypeScript | npm, pinned in website/package-lock.json | see package-lock.json | MIT and Apache 2.0 | no; installed by npm |

The results/ files are outputs of our code on the dataset above. They hold derived summary numbers (per-pool CPU days, utilities, D per seed), not the raw runtime table.
