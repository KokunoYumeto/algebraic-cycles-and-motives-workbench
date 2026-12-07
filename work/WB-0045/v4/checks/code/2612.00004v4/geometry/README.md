# Reproducing the geometry checks

Run `python3 geometry_checks.py` in this directory and compare stdout with `expected_output.json`.

Runtime: Python 3 with SymPy. The script starts from first jets, conormal Chern classes, oriented face boundaries, the five cubic sections and the displayed quadrics; it enumerates all 2,801 points of projective four-space over F7. It verifies the 78-point intersection and complement counts 2,079 and 2,723, and the primitive Frobenius dimensions 4 and 1. Negative controls perturb a quadric and omit boundary orientation or a Chern sign. These checks do not replace the written geometric or cohomological proofs.

A second run in an empty directory containing only this script and expected output reproduced stdout exactly; see clean_rerun.json.

## Source-correction controls

`python3 brion_parameter_check.py` must print brion_parameter_expected.json exactly. It enumerates roots and derivatives for the original z²−1 and corrected z(z−1) parameters in the stated small prime fields, and rejects both the characteristic-two double root and a punctured parameter that removes a required zero. Receipt: brion_parameter_clean.json.

`python3 bertini_jet_count.py` must print bertini_jet_expected.json exactly. It constructs finite restriction-coordinate tuples for one, two and three equations and checks that the full restriction fibre has probability one. The printed q^z denominator fails for more than one equation; the corrected q^(s z) factor passes. Receipt: bertini_jet_clean.json. This tests the finite local factor, not the high-degree Bertini limit.

Both scripts use only Python3's standard library and were rerun in empty directories containing only the delivered script. Expected files were used for comparison, not mathematical input.
