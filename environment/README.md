# Environment setup

Needs uv (0.11.31 used here) and a network connection for the first install.

```
cd environment
uv sync --frozen          # Python 3.12, numpy 2.2.6, pytest 8.4.2 from uv.lock
cd ..
environment/.venv/bin/python -m pytest -q tests
```

## Data

The scripts read `../../cache/datasets/coup-icar/measurements.dump` relative to the package (the shared cache next to the projects folder). It is the minisat member of https://www.cs.ubc.ca/~drgraham/datasets/dataset_icar.zip (1,054,964,827 bytes). Only that member is needed; it was fetched with an HTTP byte-range request:

```
curl -r 986111956-1054963115 -o member.bin https://www.cs.ubc.ca/~drgraham/datasets/dataset_icar.zip
```

then the local file header was skipped and the raw deflate stream inflated (zip CRC 0x65f4a444, 234,988,550 bytes). Expected sha256 of measurements.dump:

```
41dfd327607b88ecade378cea2b022de33d8b3a3f9a2cc57162431e122947882
```

Downloading the whole zip and running `unzip -j dataset_icar.zip dataset_icar/minisat_cnfuzzdd/measurements.dump` gives the same file.

The file is a Python pickle. An opcode scan (pickletools) found only two globals, numpy dtype and numpy scalar; `core.load_minisat` uses an unpickler that refuses any other global.
