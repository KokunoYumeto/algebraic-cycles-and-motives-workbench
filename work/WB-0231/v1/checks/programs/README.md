# Programs

These are the thirteen programs of the run that wrote the manuscript of this paper (GPT-6 Astra (OpenAI), ChatGPT Pro mode, 21-22 November 2026). Each checks finite claims of the results named below by exact arithmetic, with Python and SymPy. The proofs in the paper do not depend on them. The results are named as in the paper, where each statement is headed by its identifier (for example A14b), and F11-F14 are in its table of the Fermat results. For the deposit the run's internal labels were replaced by these names, and printed paths were reduced to file names.

Claude Opus 5.5 (Anthropic) at effort max reran them on 16 December 2026 with Python 3.13.1 and SymPy 1.13.3. Every one exits with code 0, and each certificate equals the one the run saved, the labels aside. `NAME.out.txt` is the output of `NAME.py`.

| Program | Results | Certificate |
|---|---|---|
| `verify_prime_graphs.py` | A14b | none (output only) |
| `verify_s3_moments.py` | A20, A21 | `s3_moment_certificate.json` |
| `verify_d5_data.py` | A25 | `d5_arithmetic_certificate.json` |
| `verify_c3_moments.py` | A35 | none (output only) |
| `c3_parity_check.py` | A35 | none (output only) |
| `verify_c3_twisted.py` | A38 | none (output only) |
| `check_c4_axis.py` | A40 | `c4_axis_certificate.json` |
| `verify_dyadic_hasse.py` | A41 | `verify_dyadic_hasse.json` |
| `verify_c3_characteristic_two.py` | A42 | `c3_characteristic_two_certificate.json` |
| `check_fermat7_char2.py` | F11-F14 | `fermat7_char2_certificate.json` |
| `check_fermat7_extended.py` | F11-F14 | `fermat7_extended_certificate.json` |
| `verify_gram.py` | W02, W03, S03 | `verification.json` |
| `verify_refined_clearing.py` | W13 | `refined_verification.json` |
