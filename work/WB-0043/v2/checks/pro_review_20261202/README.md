Model: GPT-6 Astra Pro (OpenAI). Separate mode and effort setting: not exposed by the runtime.

# Elliptic normalization and period-matrix reproducibility

This self-contained companion includes the new exact review program and the
two recovered historical programs. It contains fresh current-run expected
outputs, not copies of the downloaded historical reports or paper.

Install SymPy 1.14.0 from `requirements.txt`, then run:

```sh
python run_all.py
```

The runner works from any current directory because all input paths are
relative to the runner itself. It removes `PYTHONOPTIMIZE` for its child
processes, executes all three programs, and compares every output byte with
the checked outputs in `expected/`. Fresh files and a run report are written
under `replay/`. To choose another destination:

```sh
python run_all.py --output-dir /absolute/path/to/replay
```

The full run takes a few seconds and needs no network access or files from the
surrounding review workspace.

## What is checked

The new program uses exact rational functions and Q(i) arithmetic. It verifies
the Ellenberg specialization A=1,B=-2 and the normalization
`u^2=(1-i)/2`, the generic two-isogeny and a nontrivial deck involution, the E7
invariants and its conjugate scaling, and the period splitter and image chart.
In particular:

- E7 has `Delta=40+80i` and `j=(-56512+38144i)/25`.
- The norm of j is `929714176/125`.
- The quotient has `Delta=2560-5120i` and the conjugate j.
- The rank-two normalized period-comparison image has an explicit rational
  three-parameter chart, with the printed quadratic equation and a rational
  section.

The program does not infer transcendence or motivic hypotheses from symbolic
algebra. Those are addressed by the paper's proofs.

## Provenance

`programs/current/check_elliptic_and_periods.py` is new code written during the
2 December 2026 review. Its final source and expected output were fully read
and separately rerun by root; the output is byte-identical.

The files in `programs/historical/` are the actual published programs from
WB-0043/v1 of the algebraic cycles and motives workbench, pinned to commit
`1d31cf37e338ce1e16b24c3575d3d8921f69b893`. The original relative paths were:

- `checks/code/period_matrix_check.py`
- `checks/records/periods_blind/check_arithmetic.py`

Both were read and executed in this review, then separately read and rerun by
root. Their fresh outputs agree byte for byte with the pinned historical
outputs. This reproduces the computations; it does not independently establish
the dates or identities of the original executions. `PROVENANCE.json` retains
the exact URLs, source hashes and current output hashes. The downloaded
historical reports, paper and repository README are not included.

The corrected family comparison is to the displayed equation in Ellenberg's
author preprint of 22 July 2003, Section 4, equation (4.7), pp.15–16:
https://people.math.wisc.edu/~ellenberg/A4B2Cp.pdf.

`EXECUTION_RECORD.json` records the current and separate replays.
`SHA256SUMS.txt` inventories every companion file except itself. From the
companion directory, `sha256sum -c SHA256SUMS.txt` verifies that inventory.
