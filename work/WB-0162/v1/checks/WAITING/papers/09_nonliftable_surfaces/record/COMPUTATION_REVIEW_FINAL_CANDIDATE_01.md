# Paper09: final computation review for candidate 01

**Reviewer:** /root/recover_archive. **Model:** GPT-6 Astra Pro. **Effort:** inherited setting; exact value not exposed by the runtime. **Date:** 7 December 2026 UTC.

**Bound manuscript:** manuscript_candidate_01.tex, SHA-256 b1e61b0b4f414f4be63f3f1aa8e4828214bf83d5ecaaefa2563c420337097f6c.

**Result:** all inspected scientific calculations and their stated scopes are accepted. The main delivered driver passed all 23 cases. The new definition-level adverse checker, the independent Newton checker and its replay driver also passed. All top-level processes exited zero with empty stderr. Historical output and protected proof files were preserved.

## 1. What was actually reviewed

The nine supplied scientific algorithms were read in their entirety in their reissued delivered forms, together with the original-to-delivered diffs. The only changes in eight programs are provenance headers. In check_four_forms.py, the self-contained scientific calculation is unchanged; the unavailable optional archive replay and its stale command were removed. The supplied and delivered hashes are retained in replay_inputs.json.

The new adverse_checks.py and the delivered main replay.py were read in full. The independent Newton checker was written during the protected statement-only task and frozen with its report; its literal file and output hashes are retained in both replay generations.

The acquisition helper source_fetch09.py is not a scientific checker and was not rerun as one. No external source download is needed by any scientific process.

## 2. Per-program audit

| Program | Calculation and review | Accepted scope |
|---|---|---|
| check_four_forms.py | Builds the fourteen xor-zero four-subsets of an eight-element basis, assigns coefficients 1–14, constructs each exterior-action block with inversion signs, and computes exact Bareiss determinants. Row swaps and previous-pivot divisions preserve the determinant; exact division is asserted. | The specified integral tensor has a nonzero \(64\times64\) minor. The displayed modular residues, incidence dimensions and split-locus upper bound are reproduced. The missing optional historical certificate is not counted. |
| fivefold_profiles.py | Expands the actual weight-zero four-subsets, enumerates all profiles of dimension five, counts quartets with at least three chosen indices, and removes the one central-line parameter only when the central binary block occurs in degree zero or two. | All three thirds-polygon profile distributions in the manuscript. The one-dimensional reduction is justified in the proof by \(\mathrm{SL}_2\) invariance; the program asserts the prerequisite parity property. |
| fourfold_newton.py | Enumerates the eight admissible fourfold polygons and checks the actual monomials of the exceptional mixed-thirds normal form against the explicit two halves. | Exhaustion and the bidegree of the displayed normal form. It does not purport to prove the simultaneous diagonalization theorem numerically. That argument was checked in the manuscript. |
| frobenius_examples.py | Forms the two degree-ten polynomials from the threefold factor and the two cubic-base-change elliptic factors, then calls the exact Frobenius incidence implementation. | The two \(\mathbf F_{27}\) examples and their 50/46 coefficient counts and differing incidence decisions. The arithmetic existence of the factors is supplied by the separately checked Honda–Tate argument. |
| frobenius_incidence.py | Uses an exact algebraic number field containing all distinct roots, retains multiplicities, tests eigenvalue ratios and normalized quartet products by cyclotomic minimal polynomials, groups equal connected-torus characters, and invokes the profile criterion. | The two explicit valid Frobenius inputs. The program assumes the supplied polynomial is a Frobenius polynomial; its preliminary checks are not a full classification of valid Weil polynomials. It treats degree at least eight; lower dimensions are disposed of theoretically. |
| newton_incidence.py | Generates all lower slopes with their reduced-denominator costs, supplies dual slopes, forms the full or pairable quartet support, and builds the exact signed tangent matrix. Reflection is simultaneous reversal of dual blocks, not taking orthogonal complements. | Exact decisions for all table polygons in \(g=4,\ldots,10\). Full modular rank proves a nonzero generic minor; a deficient specialization is never used to prove generic deficiency. |
| higher_surface_null_planes.py | Evaluates the Grassmannian localization sum using exact Fraction arithmetic, with distinct weights \(i\) and separately \(i^2+7\). The roots and tangent weights agree with the bundle in the proof. | Exact intersections for \(g=5,6\), plus the additional finite \(g=4,7\) checks. Its returned zero in the negative-expected-dimension case is a branch convention, not a purported nonzero-degree calculation. |
| null_planes_schur_mod.py | Computes the formal power sums of \(Q^*\), pair sums, determinant twist and Newton identities modulo 1009 and 10007; extracts the Grassmannian coefficient by finite-grid interpolation. The symmetric polynomial may be cached on sorted roots while the alternating Vandermonde retains its original order. | An independent ordinary-Chern calculation of the two displayed residues for each exceptional case. The primes exceed all factorial and Newton-identity denominators used. |
| small_factor_counts.py | Computes the Grassmannian/Lagrangian parameter dimensions and the independent mixed-pairing codimensions for \((3,2),(2,3),(2,2)\). | The two strict positive counts and the boundary equality control. The general formula is only used in the displayed parameter ranges. |

### Exact-rank logic

For each profile the coefficient equations are independent coordinate equations. The code first proves deficiency when there are more rows than columns, when a quartet entirely in the chosen plane produces a zero derivative row, or when the bipartite support graph has no matching covering all rows. The last condition forces every maximal minor to be zero regardless of repeated variables.

If these tests do not decide the profile, the code tries two reproducible integer specializations modulo 65521. A full row-rank specialization certifies a nonzero polynomial minor over \(\mathbf Q\). A failed specialization is not accepted as a deficiency certificate. The fallback constructs the symbolic polynomial matrix and asks SymPy's exact DomainMatrix rank over the induced rational function field.

For the delivered \(g=4,\ldots,10\) table, the fallback and second seed were not needed. Across the 584 polygon/variant instances, the inspected execution recorded:

- 289 covering profiles with no equations;
- 5 covering profiles with full rank modulo 65521 at seed 19;
- 18,454 deficient profiles by row/column dimension;
- 5 deficient profiles by support matching;
- 5 deficient profiles by an identically zero four-inside row.

Thus the table is supported by explicit finite combinatorial certificates and full-rank modular witnesses. The code stops after finding one covering profile for a negative instance, which is logically sufficient. It checks every profile up to the justified reflection when certifying an affirmative obstruction. It does not claim that every possible profile was visited in an instance already decided by a covering witness.

The protected independent elimination proof gives a separate finite rational decision method. It also proves the same rank criterion's geometric conclusion without relying on its implementation; the full review explains the comparison.

## 3. Reproduced numerical results

The Newton table from newly generated outputs is:

| \(g\) | All admissible polygons | Algebraic-class affirmative | Divisor-span affirmative |
|---:|---:|---:|---:|
| 4 | 8 | 1 | 1 |
| 5 | 13 | 7 | 5 |
| 6 | 20 | 11 | 8 |
| 7 | 31 | 17 | 13 |
| 8 | 47 | 26 | 20 |
| 9 | 70 | 40 | 31 |
| 10 | 103 | 63 | 47 |

The eight exact stabilizer-block determinants are
\[
 -1290240,\ -230400,\ -2073600,\ -921600,\
 -11289600,\ -8294400,\ -3686400,\ -2073600.
\]
Their residues modulo 101 are
\[
 35,\ 82,\ 31,\ 25,\ 79,\ 23,\ 100,\ 31.
\]
The independently constructed full action has contravariant rank 64 modulo both 101 and 103, and its volume-dual covariant form has rank 64 modulo 103. A decomposable four-vector gives rank 17, retaining the adverse control.

The exceptional six-form Grassmannian intersections are
\[
 \int_{\operatorname{Gr}(4,10)}H^9c_{15}(D)=785148,\qquad
 \int_{\operatorname{Gr}(4,12)}H^4c_{28}(D)=1408575168.
\]
Their residues are respectively \(146,4602\) and \(69,9862\) modulo 1009 and 10007. The extra localization output is 768 for \(g=4\), and the \(g=7\) branch records rank 45 and expected dimension \(-5\). Only the two relevant nonzero intersections are used for the exceptional universal assertions.

The independently generated fourfold/fivefold checker exhausts 8 and 13 polygons, respectively, and 228 full-space dimension vectors; counting the full and divisor spaces gives 456 cases. Direct subset counts agree with the binomial formula in every case. The four equality profiles in the central-binary thirds case are retained. The independent output has 108,634 bytes and SHA-256
4d718e0988f6fbc33875ab7bda2e8de1ca70b53f521b2eedb3ce8b5b1e00a442.

## 4. Definition-level adverse controls

The new checker does not import the supplied scientific implementations. Its exterior algebra uses ordered tuples and inversion parity; its action matrices are assembled directly from the definition of the infinitesimal action.

The following geometry and linear-algebra checks were inspected and rerun:

- Four-plane incidence conditions in dimensions \(4\) through \(24\) exceed the corresponding Grassmannian dimension by exactly one.
- The analogous three-plane expected-dimension exclusion fails in dimension eight; this is retained as a failed shortcut rather than being promoted to a negative theorem.
- The higher-dimensional incidence counts include both exceptional threefold sizes and the strict positive ranges. The false control that omits the exceptional cases fails the required inequality.
- Symplectic squares have the specified incident Lagrangian coordinate planes, while an explicitly nonisotropic triple is not incident.
- The full stabilizer action, its covariant dual, and the rank-17 decomposable control are as reported above.
- Tangent-surjectivity witnesses exist for each \(n=8,\ldots,18\). Every case succeeded at the first declared seed, zero. The loop is a search for a witness, not a random-sampling argument for a universal theorem.
- In \(n=7\), a nonzero volume on the codimension-three four-space excludes every three-plane in that four-space by extending a basis. The coordinate instances are checked, and the general adverse argument is written explicitly.
- Local matrix-rank equations have the stated corank-one and corank-two counts; the boundary equality when the ambient inequality is removed is retained.

The script also reruns the source-audit controls assigned elsewhere: the two permutation-group orders and their repairs, the four Hodge-index partitions, and the first nonzero Chern sign for codimensions one through six. I checked the literal arithmetic of those controls. Their identification with particular external source passages belongs to the separate source review; these finite checks are not a fresh discovery claim by this reviewer.

The output has twelve calculation/control groups and one descriptive scope field. None is omitted or filtered by success. The earlier failed arguments and boundary controls remain in the output.

## 5. Missing historical input and preserved provenance

The original check_four_forms.py had an optional --archive-dir branch requiring supersingular_class_certificate.py and supersingular_class_certificate.json. A fresh complete file inventory of the restored extracted archive, filtered by those exact basenames, returned no matches (rg exit status 1). The supplied old four_forms.json contains an archived_replay object, but that branch cannot be freshly executed from the supplied inputs.

The delivered reissue correctly removes that unused branch and retains the self-contained integral eight-block calculation. No current characteristic-three divisor reconstruction or historical modulo-five certificate is claimed. MISSING_HISTORICAL_INPUT.md records this scope. The original source/output hashes remain in the manifest, while newly generated output is kept separately. This is a declared absent-input limitation, not an unexplained replay failure.

## 6. Final isolated replay procedure

The final execution used Python 3.12.16 and SymPy 1.14.0. The Python standard library suffices for the independent checker and the adverse checker; the main programs use SymPy for the exact Frobenius and generic-rank calculations.

The outer harness removed PYTHONPATH and set PYTHONDONTWRITEBYTECODE=1. It used tempfile.TemporaryDirectory with a separate /tmp directory for each of four tasks:

1. **Main delivered driver.** Initial directory contained only the nine program files named in replay_inputs.json, replay_inputs.json itself, and replay.py. Command: the current interpreter followed by -I -B replay.py. The driver verified all delivered program hashes and then created a new directory for each of its 23 scientific runs, containing only the nine programs and the manifest. Each scientific process used that interpreter with -B and the exact manifest arguments. Expected result files were not present in the process directories; only their semantic hashes were present in the manifest.
2. **Adverse checker.** Initial directory contained only adverse_checks.py. Command: current interpreter, -I -B adverse_checks.py. Newly captured stdout is byte-identical to adverse_checks_results.json.
3. **Independent checker.** Initial directory contained only independent_newton.py, cases.json and requirements.txt. Command: current interpreter, -I -B independent_newton.py. Newly captured stdout is byte-identical to the protected results.json.
4. **Independent delivered replay driver.** Initial directory contained only independent_newton.py, cases.json, requirements.txt and replay.py. Command: current interpreter, -I -B replay.py. That driver created a further fresh directory containing only the checker and cases, ran the checker, and reported the exact output hash above.

The actual absolute interpreter paths, generated temporary paths, complete initial inventories with byte counts and hashes, commands, timestamps, exit codes, stdout/stderr hashes and cleanup statuses are recorded in the JSON evidence. The freshly generated nested main-driver REPLAY.json and all 23 stdout/stderr pairs were copied into the new evidence folder before temporary-directory cleanup. The main driver recorded its scientific run interval as 03:31:15.482923 through 03:31:18.634461 UTC. The outer record includes all four task intervals.

All four top-level exit codes are zero and all four stderrs are empty. All 23 nested main scientific cases passed their archived semantic result comparison and had empty stderr. The independent driver's report itself contains a new temporary pathname, so it is not asserted byte-identical to an earlier driver report; its nested checker output is what is hash-compared.

## 7. Exact evidence locations

Under code/nonliftable_surfaces/referee_final_replay/:

- REFEREE_FINAL_REPLAY.json — outer procedure and all four results; SHA-256 d0c0db7e8924a92f1886c98dc2562b6c198fc51d917615bc4e84eb6c625917e8.
- main_driver/REPLAY.json — actual fresh main-driver run, with each nested case's input inventory and output digest.
- main_driver/outputs/ — all 23 newly generated scientific outputs and stderr files.
- main_driver/stdout.txt and main_driver/stderr.txt — actual outer driver streams.
- adverse_checks/ — actual output, stderr and RUN.json.
- independent_checker/ — actual output, stderr and RUN.json.
- independent_driver/ — actual output, stderr and RUN.json, including the driver's newly generated nested checker path and digest.

The separate review-freeze metadata hashes the report, the outer and nested replay evidence and the delivered programs. Earlier REPLAY, ADVERSE_REPLAY and protected statement-only reports have not been overwritten.

## 8. Acceptance and limits

The numerical claims in candidate 01 agree with the fresh outputs and the inspected definitions. The geometry/stabilizer/saturation controls resolve the concrete risks for which they were added. There is no outstanding computational blocker.

This acceptance does not turn finite computations into proofs of all-dimensional geometric existence, general Tate algebraicity, source-theorem correctness or the universal behavior of every possible external input. Those claims have separate arguments and source gates. No additional optional rerun or broader sampling is required by this review.

