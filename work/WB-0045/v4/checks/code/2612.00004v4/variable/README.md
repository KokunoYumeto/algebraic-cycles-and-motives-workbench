# Paper 01 — variable torsors and independent arithmetic/regulator controls

These are the reviewer's own programs. They contain no publication scans, external source images, or downloaded code. They use Python's standard library only.

## Packaging correction

The programs were initially saved at the workspace-root `code/2612.00004v4/variable/`, while checkpoint packaging used `audit_work/code/`. Consequently they were absent from checkpoint 02. This directory repairs that placement; the original programs and expected outputs are copied without changes. The earlier records' workspace-root paths and hashes remain valid historical witnesses.

## Programs and scope

- `check_variable_controls.py`: exact finite controls for incoming lines 2650–3654, including finite-field matrices, the symmetric wedge calculation in characteristic two, Cartier monomial indices, finite negative-Laurent multiplicative groups, formal-height exponent controls, the explicit elliptic curve over \(\mathbf F_3\), and finite saturation controls.
- `check_arithmetic_regulator_controls.py`: the arithmetic corank rank identity, unique invariant lifting when the kernel has no eigenvalue one, an explicit rejected unipotent invariants shortcut, and the degree/projection formula.
- `run_clean.py`: reproducibility runner. It creates a separate fresh directory for each program, verifies that directory is empty, copies in only that program, runs Python in isolated mode, and compares the generated JSON byte for byte with the saved expected result.

Finite computations supplement the written proofs. They do not prove global duality, infinite-group classification, representability, or any geometric theorem by sampling.

## Runtime and commands

The clean rerun was performed with **CPython 3.12.16**. The exact executable, full build string, operating-system string, UTC times, argument arrays, exit codes, stdout, stderr, output hashes, and comparison results are in `clean_rerun_receipt.json`. There are no third-party package requirements and no network access is used.

From this directory, the complete empty-directory rerun is:

```sh
python -I run_clean.py
```

Individual runs, also from this directory, are:

```sh
python -I check_variable_controls.py
python -I check_arithmetic_regulator_controls.py
```

The individual programs write their result JSON beside themselves. The clean runner instead captures fresh results under `clean_rerun_results/`. The preserved baseline outputs are under `expected/`.

The receipt is an actual executed clean rerun, not a proposed command or a restatement of the earlier in-place checks. Temporary execution directories are removed only after their generated outputs and complete receipts have been captured.
