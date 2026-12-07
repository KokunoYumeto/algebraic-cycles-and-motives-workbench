# Exact checks for 2612.00004v4

## Surface incidence and Fermat checks

Run `python surface_checks.py` with Python3 and SymPy installed. No input files or network are needed. Output must match `surface_checks_output.txt` exactly. `surface_clean_rerun.json` records the successful run in a fresh directory holding only that script and expected output.

The script starts from integral polynomial charts, enumerates product-intersection contributions, expands the conormal Chern expression, checks finite Fermat exponents and computes the norm of an explicit cyclic representation. False controls omit the degree-two normalization, reverse the Chern sign or orthogonality inclusion, use the unsuitable Fermat order3, and confuse fixed classes with classes fixed only after extension. Existence, descent and unbounded assertions require the full printed proofs.

## Brauer and torsor finite checks

From `brauer/`, run `python check_examples.py`. Python3 standard library only. Its exact output is `expected_output.json`; its fresh-folder verification is `clean_rerun.json`. See that directory’s README for all controls.

## Complete program map

The manuscript cites the following descriptive program names once through its workbench. Commands below are run from this directory unless a subdirectory is stated. Copy the delivered script and its listed expected output into a fresh directory to reproduce a single check. No script needs a source PDF, a private database, another paper, an input ZIP or network access.

| Manuscript program name | Delivered executable(s) | Command and expected output |
|---|---|---|
| Surface Controls | surface_checks.py | `python3 surface_checks.py`; compare surface_checks_output.txt |
| Brauer Examples | brauer/check_examples.py | In brauer/: `python3 check_examples.py`; compare expected_output.json |
| Arithmetic Descent Checks | arithmetic/arithmetic_checks.gp | In arithmetic/: `gp -q -f arithmetic_checks.gp`; compare expected_output.txt |
| Geometry and Regulator Controls | geometry/geometry_checks.py | In geometry/: `python3 geometry_checks.py`; compare expected_output.json |
| Geometry and Regulator Controls: source corrections | geometry/brion_parameter_check.py; geometry/bertini_jet_count.py | Run each with python3 in geometry/; compare brion_parameter_expected.json and bertini_jet_expected.json |
| Constant Torsor Controls | constant/check_constant_examples.py; constant/reconstruction_controls.py | Run each with python3 in constant/; compare expected_output.json and reconstruction_expected_output.json |
| Variable Torsor Controls | variable/check_variable_controls.py; variable/check_arithmetic_regulator_controls.py | In variable/: `python3 -I run_clean.py`; checks both generated JSON outputs against expected/ |
| Elliptic Group Controls | elliptic/check_elliptic_group_controls.py | In elliptic/: `python3 -I check_elliptic_group_controls.py`; compare expected_output.json |

Python-only finite enumerations use the standard library except surface_checks.py and geometry/geometry_checks.py, which require SymPy. The observed Python runtime and SymPy version are recorded below. Arithmetic uses PARI/GP2.19.1 with GMP6.3.0. These are external runtime dependencies, not bundled copies of another author's software. All mathematical inputs are literal constants or definitions in the delivered scripts.

Fresh-directory receipts accompany every executable, including variable/run_clean.py itself. The variable programs were mistakenly outside the checkpoint02 packaging root; their complete scripts, outputs, isolated rerun receipts and the runner are now included. The immutable earlier checkpoint is corrected by records/checkpoint_02_errata.md.

These are finite algebraic controls. They do not prove the infinite classification, geometric existence, descent theorems or external CM Hodge inputs. False controls are expected to be rejected; a program that accepts one fails its assertions.

Observed primary runtime: CPython3.12.16 and SymPy1.14.0 on Linux. Exact per-program commands and hashes are in the individual receipts.
