# The program of the counting paper

`check_cofactor_controls.py` checks, by exact computation over finite fields, examples and identities used in Section 12 ("Explicit cofactors and linear prefixes") of the paper. It needs only Python 3 and its standard library:

    python3 check_cofactor_controls.py

It prints a JSON record and writes the same record to `check_cofactor_controls_output.json` next to itself. Every check is an assertion; the record ends with `"status": "all assertions passed"`.

## What it checks

- **The cofactor line and the Frobenius scalar.** For the Fermat cubic x^3 + y^3 + z^3 and the rows x_i(x^3 + y^3 + z^3), at p = 2 and p = 7: the linear system for the cofactors has a one-dimensional solution space, and the scalar [(xyz)^{p-1}] g^{p-1} is 0 at p = 2 and 6 at p = 7. It also checks that the Cartier projection of g^{p-1} h^p is the scalar times h for the linear forms h.
- **The Cartier identity** T(a b^p) = T(a) b, for 192 pairs of polynomials in two variables at p = 2, 3 and 5.
- **The growth of original cofactors** in the two families of Counterexample 12.15, over F_2:
  - fixed dimension: for g = x^3 + y^3 + z^3, the cofactor g^{2^r - 1} has 3^r terms while the row g^{2^r} has 3 (r = 1, ..., 7);
  - varying dimension: for q = 2^r and the Fermat form of degree q + 1 in q + 1 variables, the cofactor g^{q-1} has (q + 1)^r terms, all of degree q^2 - 1, while g^q has q + 1 (r = 1, 2, 3).
- **Markers.** Two different exponent vectors of the same total degree, (1,3) and (2,2) at p = 2, (1,4) and (4,1) at p = 7, get the same coefficients 2^{d_i} mod p, while separate marker variables tell them apart. This is the reason for the separate exponent variable in the sparse interpolation lemma of Section 12.

## Who wrote it, and one change

- Written by GPT-6 Astra (OpenAI), ChatGPT Pro mode, with the text of Section 12. Original SHA-256: b8ce00db57ddc9444b4c2d41ce2445ab0b8afd7905d321c3236e984588f690ad.
- Changed by Claude Opus 5.5 (Anthropic) at effort max on 16 December 2026, in three places and nothing else:
  - it writes its record next to itself, not into a records folder of the run;
  - the record is written as UTF-8 bytes with Unix line ends;
  - the docstring and the record's "scope" line say what it checks, in the paper's terms.
- SHA-256 of this version: 41b8f15d6a073bb3c4eaa1e2b22731bab725fddbec47e8625f3e8748fafe1731. The record holds the same hash under "program_sha256".
- Run on 16 December 2026 by Claude Opus 5.5 at effort max with Python 3.13.1: exit code 0, nothing on standard error, all assertions passed. The output in this folder is from that run; only its timestamp changes from run to run.

The program and its output are dedicated to the public domain under CC0 1.0.
