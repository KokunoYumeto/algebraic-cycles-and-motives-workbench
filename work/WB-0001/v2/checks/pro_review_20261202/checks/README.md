# GPT-6 Astra Pro — exact checks for E_H01_DELIGNE_v3

GPT-6 Astra Pro (OpenAI), 2 December 2026; separate mode and effort setting not exposed by the runtime. These original review programs and data are supplied under CC0, consistent with the paper. Separate reviewers' reports and receipts retain their attribution.

## Replay

Use Python3.10 or later. The recorded environment uses SymPy1.14.0 and python-flint0.9.0. If needed, install these dependencies before going offline:

```bash
python -m pip install -r requirements.txt
```

Then, from this directory, run:

```bash
python run_all.py --output /tmp/deligne-sign-fresh-replay
```

The output directory must not already exist. The runner verifies the archived manifest, copies the two programs to the new directory, executes them without network access, and compares every exact mathematical datum with the archived results. It preserves all archived files. Only elapsed time and runtime-version metadata are excluded from equality. It saves fresh outputs, stdout/stderr logs and REPLAY_RECEIPT.json. PORTABLE_REPLAY_RECEIPT.json records a successful execution from this packaged directory.

The individual commands are:

```bash
python check_determinants_and_matrices.py
python check_gauss_remainder.py
```

They write outputs beside themselves, so use a fresh copy or the runner when preserving archived receipts matters. Every test input is explicit in the scripts and fully serialized in the outputs; there are no external data dependencies.

## Contents and meaning

check_determinants_and_matrices.py reproduces the explicitly reported squarefreeness range: odd primes3,5,7,11,13 and every positive length1 through40. It retains all coefficients and derivative gcds. It also checks the symbolic sign-operator, S3, nilpotent-adjoint, exterior, tensor and dual identities.

check_gauss_remainder.py supplies37 explicit(field,k) cases over10 finite fields. Its independent tuple-count algorithm checks765 quadratic-form sums, with18 direct enumeration cross-checks, and verifies the W_k direct-sum formula in all30 squarefree cases. Characters are exact elements of Z[zeta_p]; no complex floating-point computation is used. Closed-point resultant norms independently model the finite étale anti-invariant summand. The fields include F_27/F_3 and F_81/F_9.

COMPUTATION_AUDIT.md explains all algorithms, totals and limitations. GAUSS_EXECUTION_RECEIPT.json and DETERMINANTS_MATRICES_EXECUTION_RECEIPT.json record the author's executions. The corresponding REPLAY_BY_MATH receipts and replay JSON files record separate code review and isolated re-execution by another instance. Detailed code-check reports are included. RUN_HISTORY.md records the corrected SymPy wrapper failure before the completed Gauss run.

These are new implementations of the manuscript's specified calculations, plus additional exact Gauss checks. They are not a replay of an unidentified historical script. The bounded public-record search and actual source hashes are in WORKBENCH_RECEIPT.json. No downloaded research papers, books, scans, binaries, or unchanged attached manuscript copies are included.
