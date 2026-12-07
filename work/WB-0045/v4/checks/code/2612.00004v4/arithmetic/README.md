# Reproducing the arithmetic checks

Run `gp -q -f arithmetic_checks.gp` in this directory and compare stdout with `expected_output.txt`.

Runtime: PARI/GP 2.19.1 (GMP 6.3.0). The script fixes the random seed, runs exact two-descent, checks rank bounds, the Cassels correction, torsion, soluble cover quartics, discriminants and reduction. It uses no analytic-rank computation. PARI source: https://pari.math.u-bordeaux.fr/download.html .

A second run in an empty directory containing only this script and expected output reproduced stdout exactly; see clean_rerun.json.
