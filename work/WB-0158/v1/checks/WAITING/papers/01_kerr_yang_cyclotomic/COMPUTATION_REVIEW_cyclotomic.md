# Targeted computation review: cyclotomic audit

Date: 6 December 2026.
Reviewer: GPT-6 Astra Pro, separate whole-paper referee instance; inherited effort setting not exposed by the runtime.

## Decision and scope

The correction of the finite-point uniqueness assertion is accepted. The retained example is consistent with Theorem A and does not require a manuscript change. The reviewed projective predicates and exact-series checks implement their stated finite scope correctly. The clean-replay evidence is adequate together with the retained executed construction described below.

I read the complete reconstructed audit_cyclotomic.py, its README, the replay record, and the relevant output fields. I independently checked the delivered input/output hashes and performed one additional direct evaluation of the disputed point. The broad suite was run by the coordinator; its reported counts are not presented as new referee-run cases.

This review supplements the whole-paper acceptance at manuscript SHA-256 caf2962893547d8d66f486cd5303ac689b11ac6a14298ab87349b8f66ed09f72. No manuscript edit was made.

## The retained intersection

Work over F_103 with n=8, r=6, N=2, xi=1, u=2, and
\[
t=(2,3,4,5,6,102).
\]
Here 102=-1 and the product of the first five parameters is also -1, so the product of all six is one. The S-point is
\[
(2,53,70,27,63,52,95,2,56,8,64,18,52,2).
\]

There are two distinct lifts in the first-correction graph.

1. With the original parameters t, the B-coordinate, in position 7, is infinity. Omitting it gives the displayed S-point.
2. Replace only the sixth source parameter by h_6=1, keeping h_1,...,h_5=(2,3,4,5,6) and u=2. Then q(h_6)=infinity in position 6. The source product is -1, so its N-th power is one and B=1/(1-(-1))=1/2=52. Since h_6^2=t_6^2=1, the central coordinate is again 95 and all tail coordinates agree. Omitting position 6 gives exactly the same ordered S-point.

The independent direct evaluation reproduced both full lifts:
\[
\begin{aligned}
&(2,53,70,27,63,52,\infty,95,2,56,8,64,18,52,2),\\
&(2,53,70,27,63,\infty,52,95,2,56,8,64,18,52,2).
\end{aligned}
\]

This phenomenon has a geometric explanation. On the proper closed locus t_r^N=1 of S, replacing the last source parameter by 1 can give this second face lift: the N-th powers and the final coordinate agree, while B replaces q(t_r). The generic noncancellation proof distinguishes the two prime components by rational-function identities; it does not assert disjointness of their supports. In particular, at this point the necessary tail identity t_r^(N(r-1))=1 happens to hold.

For this example the generic B-face coefficient is +1/5, while the other infinity face has the opposite sign. These coefficients belong to different prime components. Their supports meeting at a point does not change the coefficient of S in the formal cycle.

Thus the old assertion that every new chart point has a unique lift was too strong. Its failure was correctly treated as a test-scope correction. The actual theorem and its generic proof remain intact.

## Point selection and projective assertions

All 182 supplied cases are used, and their computed S-coordinates are compared with the supplied values. Their uniqueness assertion is retained as a check of these fixed inputs. The 42 extra cases select the first point satisfying the stated parameter and cube-chart conditions. Selection does not call either face predicate or inspect the expected face result. The disputed example remains in the output, with unique_lift_at_this_point=false; it is the only reported nonunique case.

The revised assertion requires the expected B-infinity lift in every case and records every other lift. The output field is explicitly called coefficient_of_the_generic_B_face. It is not described as a sum of coefficients incident at that individual point.

The projective predicates are appropriate on the tested chart:

- Infinity is represented separately from finite residues; a genuine 0/0 pair raises an error.
- The inverse q-coordinate recovers each parameter, including t=1 from a q-coordinate at infinity.
- In the first correction, B not equal to one forces all parameters to be units, and E recovers u=EP.
- The u=infinity branch correctly gives central value one and zero D-coordinates.
- Any common zero of the central numerator and denominator lies outside the cube because a D-coordinate or E equals one, exactly as in the admissibility proof.
- Inserting both endpoint values at every position therefore tests the actual leading and first-correction graphs on these candidate chart points, without accepting a spurious base-point solution.
- Omission recovery uses the product relation or a_j/u, and the homogeneity checks evaluate the ratio substitution at three distinct nonzero values of v.

These finite checks do not prove global admissibility; that conclusion remains supplied by the separately reviewed mathematical argument.

## Exact series and arithmetic checks

The primitive-root sums are computed from Newton sums of the cyclotomic polynomial, not by inserting the Möbius or Ramanujan-sum answer into the left-hand side. The two Newton recurrences are correct for indices below and above the degree. Periodicity follows from every root satisfying z^N=1; the code also checks the endpoint power sum.

Let d be the cyclotomic degree, C the proposed trace coefficient, and J=1024. The code compares the exact rational partial sums
\[
L_J=\sum_{k=1}^J p_k/k^m,\qquad
Z_J=\sum_{k=1}^J1/k^m.
\]
Since |p_k|<=d and
\[
\sum_{k>J}k^{-m}\le\frac{1}{(m-1)J^{m-1}},
\]
the bound
\[
\frac{d+|C|}{(m-1)J^{m-1}}
\]
correctly bounds the difference of the two discarded tails. The reported comparisons are rigorous finite consistency checks, not a proof of an infinite identity merely from interval overlap. The paper's algebraic distribution/Möbius argument proves that identity.

At N=4,m=5 the deliberately false half-trace coefficient is rejected beyond this bound. Using the original bound is conservative: the correct bound for the half coefficient is smaller.

The Fraction arithmetic correctly checks the denominator gcd formulas, the residual-denominator identity, and the two-adic valuations for hypothetical positive odd c. Those c values are inputs, not computed motivic group orders. The small-characteristic polynomial test uses the correct factorization
\[
(u-t^N)(ut^N-1)(u-1)^{r-2}-t^N(u-1)^r
=-u(t^N-1)^2(u-1)^{r-2},
\]
which is nonzero in the tested polynomial rings. The stated controls for a missing factorial, multiplier 32, half transfer, and a cyclic unit group modulo 8 are meaningful within the declared scope.

The verified replay output reports:

| Check family | Count |
| --- | ---: |
| Geometry cases | 224 |
| Face tests | 11,648 |
| Coordinate-omission recoveries | 2,688 |
| Homogeneity comparisons | 1,344 |
| Small-characteristic nonemptiness specializations | 90 |
| Denominator cases | 9,418 |
| Primitive-root series checks | 33 |

## Replay evidence and its precise limitation

I verified these current delivered hashes:

| Artifact | SHA-256 |
| --- | --- |
| audit_cyclotomic.py | d62dcb9e12ed0e3850241b657cbda8d47e2b7f749550c91019940d746779ece9 |
| geometry_cases.json | ab768725b42e1f8b602b7cd58fb287cf6d045024fae91d4c6fd57d07cf42defb |
| requirements.txt | 25f9f1fb1988b230147a1d3092d34e09c069eb7a6c6d6df46b3973b9f2d36efc |
| audit_results.json and replay_stdout.json, identically | ae98c0f84b530bbda960031ea305effd1a7608ad79004ca0f33609c2b04efb21 |

All three input hashes agree with REPLAY.json. The two output files are byte-identical with the recorded hash; the stderr file is empty. The recorded command is python -I -B audit_cyclotomic.py, exit status zero.

The coordinator retained the executed replay construction:

    with tempfile.TemporaryDirectory(prefix='cyclotomic-replay-', dir='/tmp') as td:
        for f in ['audit_cyclotomic.py', 'geometry_cases.json', 'requirements.txt']:
            shutil.copy2(r/f, Path(td)/f)
        got = subprocess.run(
            ['python', '-I', '-B', 'audit_cyclotomic.py'],
            cwd=td, capture_output=True, check=True
        )
        assert got.stdout == (r/'audit_results.json').read_bytes() and not got.stderr

The generated random directory name was not printed or saved and cannot honestly be reconstructed after cleanup. The construction itself creates a fresh empty directory, copies precisely the three recorded inputs into it, runs from that directory, and removes it when leaving the context. Together with the exact input/output checks and successful execution record, it supports the clean-directory claim. No additional broad replay is needed to invent or replace a missing pathname.

The README correctly identifies this as new reconstructed code and the 182 data cases as re-extracted supplied numerical inputs. It does not claim that the absent historical program was rerun. The documented limitations concerning global admissibility, c_m, external K-group/Vandiver calculations, and formal proof checking are appropriate.

## Conclusion

The concrete risk is resolved. The additional lift is explicitly explained and retained; the revised assertions match the theorem's generic-component claim; selection does not filter by the expected outcome; the projective and rigorous-series logic is sound; and the recorded clean replay is adequately supported with its pathname limitation disclosed. No manuscript change or further broad testing is requested.

