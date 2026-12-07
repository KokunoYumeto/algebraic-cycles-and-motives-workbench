# Constant-torsor and surface controls

Run from the delivered audit directory:

```bash
python -I code/2612.00004v4/constant/check_constant_examples.py
```

The only dependency is Python 3's standard library. The program does not read the manuscript, an external database, an earlier output, or any of the source PDFs. Its JSON result is recorded in `expected_output.json`. `clean_rerun.json` records a second execution from a temporary directory containing only a copy of the program, its hashes, and comparison of the two complete outputs.

## What is checked

- Rational points, point orders, associativity and discriminants of the ordinary curve over F2, the five-point curve over F2, the one-point curve over F3, and the alpha2 example over F2, from the Weierstrass equations and addition law.
- All 224 nonzero Gaussian shears with coefficients in [-7,7]. Integer determinantal divisors independently compute the presentation's invariant factors, the relative quotient and the base-pullback kernel order.
- The determinant -3 of the arithmetic product Néron–Severi intersection matrix, its Artin–Tate numeric factor, and all nodal shear presentations for 1 <= m <= 30.
- Finite principal-unit groups in Fp[s]/(s^m), by direct multiplication and exhaustive images of power maps. Their cyclic multiplicities are compared to an independently counted set of exponent chains.
- The exact monomial valuations used to distinguish cyclic orders in the cusp examples, for p in {2,3,5,7}, heights 1 through 5, and monomial exponents below 30.
- Augmentation modules for small power-cover degrees and coefficient orders, by enumerating the kernel of the sum map, cyclic permutation, invariants, coinvariants, and the weighted-sum identification when the coefficient order is divisible by the cover degree.
- The dual-graph Betti number and valence bound for 30 nodal surface lattice ranks.

Eight negative controls reject specific false variants: an elementary-abelian point group in the ordinary example; omission of the trace-one endomorphism; a zero mixed off-diagonal intersection; the wrong dual action on the five-point curve; the wrong cusp height at a power boundary; equal maximal orders for all truncated-unit summands; augmentation cokernel order m without the divisibility hypothesis; and independence of square monomials in an alpha2 quotient.

## Limits

These are exact finite controls and checks of displayed algebra. They do not prove an infinite cohomological decomposition, a comparison theorem, descent, the Artin–Tate theorem, or the absence of further literature. The audit report supplies the mathematical arguments and verifies the external theorem hypotheses. In particular, finite truncated-unit calculations are never represented as a computation of the countably infinite polynomial coefficient group.
