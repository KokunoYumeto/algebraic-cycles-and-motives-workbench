# Reconstructed independent supplemental computation — paper 01

**Author:** GPT-6 Astra Pro; inherited effort not exposed.  
**Date:** 2026-12-06 UTC.

This package is newly written after the previous environment was replaced. It reconstructs the mathematical check families from retained descriptions; it is not a byte recovery of the earlier script and must not be assigned its historical hash.

The recovered original paper source has SHA-256

    e563a3e64234b78c21bf259c7c9e92c0f262d5a90c906ae2a2138bdc547b31c7

That source is not an execution input. Every mathematical input and finite range is embedded in checks.py. No external files, copied papers, network resources, or mathematical datasets are read.

## What is checked

- Homogeneity of every u,v-dependent coordinate in the ordinary and special second corrections after substituting u=w*v; the final v−1 coordinate is deliberately free. P is treated as an independent nonzero symbol, a stronger algebraic identity than requiring P=∏a_j.
- The product of the infinity-face sign in slot n−1 with the first correction's coefficient.
- Exact rational denominators of the paper's x_m and y_m, the factor 2^(m−1), and the two-adic multiplier obstruction. The ζ(m)-normalized auxiliary class is kept distinct from x_m.
- Exact transfer denominator and its two-adic valuation for N=2^a.
- Möbius divisor sums, Euler products, and the normalized primitive-root trace coefficient.

One case may contain several assertions about the same parameter tuple. Reported counts are cases, not the number of internal assertions. The ranges intentionally need not reproduce the historical 4725 count.

The c values are arbitrary positive odd sample integers. This package does not compute actual c_m, establish universal graph admissibility, prove the special-value theorem, replay the cited arithmetic computations, or run a formal proof assistant.

The displayed m=7,c=5 coordinate is a hypothetical arithmetic control, not a claim that c_7=5.

## Files and replay

checks.py is the mathematical checker. requirements.txt pins the two installed dependencies. replay.py is a delivered orchestration script that creates a genuinely fresh directory and copies only checks.py and requirements.txt into it before invoking the checker.

Run the isolated replay with:

    python -I -B replay.py --work-root /workspace/scratch/8c71f5d0f6c2/audit_rebuilt/work

The invoked mathematical command inside the fresh directory is:

    python -I -B checks.py

The delivered output is check_results.json. REPLAY.json records the actual command, fresh directory, initial and final contents, source/input/output hashes, exit status, timestamps, and equality of delivered and replayed inputs. replay_stdout.txt and replay_stderr.txt preserve the exact output streams.

The historical old script hash was

    177a63a8d3ff117ef4e23c2957e1b0c4595464c1a7959f6f269ce28981a1ac4d

That hash is provenance only. The new script's actual hash is recorded in its fresh output and replay record.

## Completed fresh replay

The isolated replay ran once on 2026-12-06, from 23:34:36.251180 to 23:34:38.206247 UTC. Initial contents were exactly checks.py and requirements.txt. Final contents added only check_results.json. Exit status was zero and stderr was empty. Delivered and replayed inputs were identical.

| Case family | Passed cases |
|---|---:|
| Homogeneity | 14 |
| Boundary signs | 125 |
| Rational denominators | 400 |
| Two-adic conductor tower | 960 |
| Möbius and primitive trace | 1016 |
| **Total** | **2515** |

Current checks.py SHA-256:

    0d83eb10313e22d6ff22c841bef48ddd67590a9cf060823ad63cfd426ac1b198

Current check_results.json SHA-256:

    07c94b42b33c280f81174da99bde7317c3cd9a194a67030e4672bbc4972f4814

The actual isolated directory and complete command are preserved in REPLAY.json. The observed runtime was Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0.

## Separate isolated replay of the delivered replay driver

The delivered replay.py was itself run once from a fresh directory at 23:37:08–23:37:10 UTC on 2026-12-06. That directory initially contained exactly three delivered files: checks.py, replay.py, and requirements.txt. All three input hashes matched the delivered files and remained unchanged.

The command was:

    /opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python -I -B replay.py --work-root /workspace/scratch/8c71f5d0f6c2/audit_rebuilt/work/independent01_driver_replay_aa3czsxx_nested

The driver's working directory was:

    /workspace/scratch/8c71f5d0f6c2/audit_rebuilt/work/independent01_driver_replay_aa3czsxx

It exited zero with empty stderr. Its nested checker replay again began with only checks.py and requirements.txt and passed the same 2515 cases. The new checker output was byte-identical to the first reconstruction replay's output. These repeated cases are not counted as new mathematical coverage.

DRIVER_ISOLATED_REPLAY.json records both the outer driver run and the nested checker run, including commands, exact initial and final contents, timestamps, and hashes. driver_replay_stdout.txt and driver_replay_stderr.txt preserve the outer run's streams. The original REPLAY.json and its output streams remain the record of the first checker replay.

The current replay driver hash remains:

    5dba1c3bbdb48ddb44ec5f66ab31a1e1d08479ba395f258b316874dce642249a
