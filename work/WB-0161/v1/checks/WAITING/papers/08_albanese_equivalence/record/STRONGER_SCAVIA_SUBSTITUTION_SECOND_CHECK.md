# Separate targeted check: the Fermat-cube substitution

## Decision and boundary

**PASS for the proposed mathematical substitution**, relative to Scavia's imported Theorem 1.2 and the other primary theorems already specified in the frozen literal review. One may replace the very general abelian threefold in that argument by the cube of the Fermat cubic over the algebraic closure of Q. A prime ℓ>5, including 7 or 11, works. The whole-integral-class conclusion and survival modulo the full generated Albanese-kernel subgroup remain valid.

This is a post-freeze targeted check, not an edit or a statement-only re-proof. The preceding literal review was frozen at 2026-12-07T02:08:53.205405Z, before I opened the Scavia source. The stronger manuscript candidate bound to that review still used Totaro. This addendum checks the specified replacement of its input; it does not certify unseen revised wording.

Reviewer: GPT-6 Astra Pro, /root/albanese_cd_independent; inherited effort setting, exact value not exposed. No human, different model, additional worker, or formal proof checker was used. Communication was only with /root.

## 1. Exact source and import

The primary author manuscript personally inspected is arXiv:2307.05729v2, dated 28 January 2024, 17 pages, locally supplied as /tmp/audit_geometry_inputs/sources/Scavia_Chow_mod_primes_2024.pdf. I recomputed its SHA-256 as **d0853e4e4592c733b23f59378a4fe7776b27c8f76b0152a9e8225fdfa537b1e6**, 300,559 bytes.

I read the introduction through the exact Theorem 1.2 and Corollary 1.4 statements, and their proofs on manuscript p.16. Theorem 1.2 supplies infinitude of the codimension-two Chow quotient modulo ℓ for the Fermat-cubic cube over every algebraically closed characteristic-zero field, for all primes ℓ>5. It therefore applies directly over Qbar.

The publisher's primary landing page confirms the publication as:

Scavia, F. (2024). Varieties over \(\overline{\mathbf Q}\) with infinite Chow groups modulo almost all primes. *Journal of the London Mathematical Society, 110*(4), Article e12994. https://doi.org/10.1112/jlms.12994.

The exact theorem and proof locators above refer to the inspected arXiv v2, not to assumed pagination in the 20-page published article. The direct arXiv web retrieval failed; the supplied local primary PDF was actually read. The publisher page was independently opened at https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/jlms.12994.

This check imports Theorem 1.2 as a published mathematical result. It does not claim an independent reconstruction of Scavia's prismatic-cohomology and arithmetic inputs.

## 2. Complete substitution through the integral extraction

Let \(F\subset\mathbf P^2_{\mathbf Q}\) be the Fermat cubic

\[
x_0^3+x_1^3+x_2^3=0.
\]

It is smooth in characteristic zero and has the rational point \([1:-1:0]\), which may be chosen as origin. Set \(k=\overline{\mathbf Q}\subset\mathbf C\), \(A=(F_k)^3\), and \(G=\mathrm{CH}^2(A)\). The field k is countable and algebraically closed. The variety A is a smooth projective abelian threefold. Take, for example, \(\ell=7\).

The new source gives \(G/\ell G\) infinite. Merkurjev–Suslin Corollary 18.1 gives \(G[\ell]\) finite under exactly these smooth projective, algebraically closed, characteristic-zero hypotheses. Consider

\[
c:G\longrightarrow H^4(A_{\mathbf C},\mathbf Z).
\]

The target is a free abelian group of rank \(\binom64=15\), because \(A(\mathbf C)\) is a real six-dimensional torus. Thus its subgroup \(\operatorname{im}c\) is finite-rank free. All hypotheses of the already checked Lemma 9.2 hold.

Consequently there exists \(z\in G\) with

\[
c(z)=0,\qquad
z\otimes(1/\ell)\ne0
\quad\text{in }G\otimes\mathbf Q_\ell/\mathbf Z_\ell.
\]

This is an integral homological vanishing statement. It does not arise by choosing an arbitrary nonzero class of \(G/\ell G\), which would leave the torsion-tensor obstruction unchecked. The splitting of the free cycle-map image and the finite primary-torsion kernel in Lemma 9.2 remain necessary and remain valid.

## 3. Exterior product and the full quotient

Choose a complex elliptic curve E with j-invariant transcendental over k. For a concrete curve equation one can use

\[
E_t:\ y^2=x(x-1)(x-t)
\]

with t transcendental over k and origin at infinity. Its usual j-invariant is a nonconstant rational function of t, hence is transcendental over k. Smoothness follows from \(t\ne0,1\).

Apply Schoen's exterior-product Theorem 0.2 with W=A over k and E over C. Choose a direct summand \(\mathbf Q_\ell/\mathbf Z_\ell\subset E[\ell^\infty]\), and let a correspond to \(1/\ell\). The nonzero tensor above then gives

\[
([a]-[0])\times z\ne0
\quad\text{in }\mathrm{CH}^3(E\times A_{\mathbf C}).
\]

Its order is exactly ℓ. Put \(X_0=E\times A_{\mathbf C}\), an abelian fourfold, and form

\[
Z^{(0)}
 =(\Delta_E-E_{\mathrm{param}}\times\{0\})\times z
\in\mathrm{CH}^3(E_{\mathrm{param}}\times X_0).
\]

Its origin fibre is zero in Chow. Its entire integral cycle class is zero, since it is the exterior product of the divisor class with \(c(z)=0\). No rationalization or restriction to the cylinder component is involved.

Only now choose a countable algebraically closed \(k_0\subset\mathbf C\) containing all the defining data. In the Legendre example one can take the algebraic closure of \(k(t)\) inside C. Lemma 9.1 applies to the actual homomorphism

\[
w(e)=([e]-[0])\times z
\]

and its nonzero torsion value at a. Thus at every point generic over k₀, its class in

\[
P^3(X_0)=\mathrm{CH}^3(X_0)_{\mathrm{alg}}/N^3(X_0)
\]

has infinite order. This uses the lemma's proof for arbitrary finite sums of arbitrary projective-parameter Albanese-kernel relations. It is not inferred directly from the ordinary Chow nonvanishing in the displayed exterior product.

The later enlargement of the field does not cause a problem: Schoen was applied over the original k. It is not reapplied over k₀, where the j-invariant is algebraic. Nor is the particular order-ℓ value asserted to survive in P.

## 4. Rational targets and construction ranges

All remaining operations of the frozen candidate depend only on a smooth projective fourfold, a normalized codimension-three family with whole integral class zero, and an infinite-order quotient value. The substituted data have precisely those properties.

Proposition 10.1 therefore supplies the rational sixfold and the codimension-four family, preserving the integral whole-class vanishing and the full quotient value by its explicit integral left inverse. Projective-space products then give all \(i\ge3,d\ge i+1\) for the general construction and \(i\ge4,d\ge i+2\) for rational targets. No dimension, codimension, parameter, or cohomology clause needs to weaken.

## 5. Credit and wording limits

Scavia's Corollary 1.4, stated on manuscript p.2 and proved on p.16, already gives the ordinary higher-codimension Chow torsion consequence by product with an elliptic curve and explicitly invokes Schoen's 2000 exterior-product theorem. That predecessor should be credited. The new manuscript's additional claims still require its integral homologically trivial extraction and its full-N generic-relation argument.

There is a further priority detail. Scavia's Theorem 1.1 on p.1 attributes the Fermat-cube result for primes congruent to 1 modulo 3 to Schoen (2002). Thus the proposed choice ℓ=7 lies in the older range. Scavia's theorem is valid as a citation for it, but the exposition should not imply that this particular prime first became available in 2024. The choice ℓ=11 lies in the extra range and also works without changing this proof.

The relevant older reference, whose attribution here is verified in Scavia's text and publisher abstract, is:

Schoen, C. (2002). Complex varieties for which the Chow group mod n is not finite. *Journal of Algebraic Geometry, 11*(1), 41–100. https://doi.org/10.1090/S1056-3911-01-00291-0.

I did not successfully retrieve that older paper's full primary PDF in this separate check, so I do not attach an independently verified theorem number from it.

The **threefold and a possible elliptic curve equation are explicit**. The class z is still obtained by an existence argument, and its cycle representative is not exhibited. Accordingly, “an explicit Fermat-cube seed variety” is justified; “an explicit complete family cycle” would overstate what has been produced.

## 6. Adverse cases checked

| Potential substitution error | Resolution |
|---|---|
| Taking ℓ=2 from the Totaro version without changing the new input | Not justified by Scavia Theorem 1.2; choose a prime greater than 5. |
| Confusing CH² modulo ℓ with CH²[ℓ] | The former is infinite, the latter finite; Lemma 9.2 uses both distinctly. |
| Inferring a nonzero tensor from an arbitrary nonzero reduction | Avoided by the exact kernel and finite-primary-torsion argument. |
| Obtaining only rational homological vanishing | The integral cohomology target is free and the extracted class lies in its actual kernel. |
| Replacing the varying elliptic factor by the same Fermat cubic | Would lose the required transcendental j-invariant; E remains a separate varying curve. |
| Applying Schoen after enlarging k to contain E | Not done. The order of field choices is preserved. |
| Replacing the full relation quotient by ordinary Chow | Not done. Lemma 9.1 is still required and explicitly applied. |
| Calling the selected torsion value a nonzero element of P | Not asserted; the conclusion concerns generic nontorsion values. |
| Attributing the entire prior product construction to this manuscript | Scavia Corollary 1.4 and Schoen 2000 must receive credit. |
| Describing the extracted z as a displayed explicit cycle | Not supported; it remains existential. |

**Acceptance scope:** the mathematical replacement \(k=\overline{\mathbf Q}, A=F^3,\ell>5\), with the original extraction and full-quotient proofs retained. Any revised manuscript text still needs its exact diff checked.
