# External source correction: Honda–Tate denominator aggregation in Oort §15.9

**Checker:** /root/recover_archive, GPT-6 Astra Pro; inherited effort setting, exact value not exposed by the runtime. **Date:** 7 December 2026 UTC. This is a new source-check record after the protected Newton/density proofs froze. It does not alter those frozen reports or claim a defect in the supplied paper09 manuscript.

## Finding and exact source

Oort's *Abelian varieties over finite fields*, the author course manuscript at
https://math.nyu.edu/~tschinke/books/finite-fields/final/05_oort.pdf ,
contains an incorrect denominator aggregation in §15.9, Type IV case (C), physical PDF page 41. The sentence calls \(d\) the **“greatest common divisor”** of the denominators of the local invariants
\[
 [L_v:\mathbf Q_p]\frac{v(\pi)}{v(q)}\in\mathbf Q/\mathbf Z
 \quad(v\mid p).
\]
The correct operation is the **least common multiple**. Each invariant is written modulo \(\mathbf Z\) with its reduced denominator; a zero invariant has denominator one.

This reading was confirmed by actually rendering and viewing page 41. It is not inferred only from OCR. The same source itself states the correct least-common-multiple rule in §17.4(4), physical PDF page 48. Its Theorem 5.4, physical pp.12–13, gives the correct local invariants and the dimension formula
\[
 2\dim A=[L:\mathbf Q]\sqrt{[D:L]}.
\]
Thus the correction follows both from the standard global Brauer index formula and from the source's own later statement.

## Explicit adverse Honda–Tate example

Take \(p=5\). Let
\[
 \pi_1=\frac{1+\sqrt{-19}}2,\qquad
 \pi_2=1+2i.
\]
They satisfy respectively
\[
 \pi_1^2-\pi_1+5=0,\qquad
 \pi_2^2-2\pi_2+5=0.
\]
Every complex conjugate has absolute value \(\sqrt5\), and both are ordinary Weil \(5\)-numbers. Put
\[
 \beta=\pi_1\pi_2.
\]
It is a Weil \(25\)-number. Its field is
\[
 K=\mathbf Q(\sqrt{-19},i),
\]
of degree four: the expression
\[
 \beta=\tfrac12+i+\tfrac12\sqrt{-19}+i\sqrt{-19}
\]
is changed by every nonidentity automorphism of the biquadratic extension. Its minimal polynomial is
\[
 P(T)=T^4-2T^3-25T^2-50T+625.
\]
For example, the trace is \(1\cdot2=2\), the sum of squares is
\((1^2-10)(2^2-10)=54\), and the pairing of roots by \(\alpha\mapsto25/\alpha\) then gives the displayed coefficients.

The prime \(5\) splits in both quadratic subfields: \(-19\equiv1\bmod5\) and \(-1\equiv4\bmod5\). It therefore splits completely in \(K\). At the four primes over \(5\), the valuations of \(\pi_1\) and \(\pi_2\) take the independent pairs
\[
 (0,0),\quad(0,1),\quad(1,0),\quad(1,1),
\]
with \(v(5)=1\). Consequently the normalized valuations of \(\beta\), with \(v(25)=2\), are
\[
 0,\quad\tfrac12,\quad\tfrac12,\quad1.
\]
The local degrees are all one. The local Brauer invariants are therefore
\(0,\frac12,\frac12,0\), with denominators \(1,2,2,1\). Their sum is zero modulo \(\mathbf Z\), as required.

The correct index is
\[
 d=\operatorname{lcm}(1,2,2,1)=2.
\]
Honda–Tate gives a simple abelian variety over \(\mathbf F_{25}\) of dimension
\[
 \frac{[K:\mathbf Q]d}{2}=\frac{4\cdot2}{2}=4,
\]
with Frobenius polynomial \(P(T)^2\). The greatest-common-divisor rule would give \(d=1\), incorrectly predict dimension two, and incorrectly use \(P(T)\) as the characteristic polynomial. This is an actual Weil-number countertest within the stated Type IV setting, not an arbitrary list of unrelated rational invariants.

No claim of absolute simplicity is needed. Honda–Tate simplicity here is over the finite field \(\mathbf F_{25}\).

## Scope for the protected paper09 arguments

The Newton report's general maximally related construction uses an imaginary quadratic center with the two relevant nonzero invariants having the same reduced denominator \(d\). There the gcd and lcm happen to agree. The proof explicitly used the correct index rule, and its dimension computation remains valid. The present correction is therefore an external-source error with a concrete counterexample, not a new obstruction to statements 9, 11 or 12.

The frozen Newton report cites Theorem 5.4 and the Honda–Tate input, not the erroneous §15.9 aggregation as its governing rule. No frozen report has been silently replaced. The separate JSON record preserves the exact PDF and rendered-page hashes and the inspection time.

## Files and provenance

All third-party source files and images remain outside deliverables:

- /tmp/audit_geometry_inputs/sources/independent_newton/Oort_Abelian_varieties_finite_fields_2007.pdf
- /tmp/audit_geometry_inputs/sources/independent_newton/Oort_Abelian_varieties_finite_fields_2007.txt
- /tmp/audit_geometry_inputs/sources/independent_newton/Oort_page41.png

Only this own analysis and the provenance JSON are under paper09/record. The existing frozen DOWNLOADS.json remains unchanged; the newly acquired Oort copy has separate provenance here.

**Classification:** external-source mathematics correction. **Wrong statement:** gcd of local-invariant denominators determines the Honda–Tate index. **Correct statement:** their lcm determines it. **Evidence:** literal page-41 image, the source's own §17.4(4), and the explicit Weil \(25\)-number above.

