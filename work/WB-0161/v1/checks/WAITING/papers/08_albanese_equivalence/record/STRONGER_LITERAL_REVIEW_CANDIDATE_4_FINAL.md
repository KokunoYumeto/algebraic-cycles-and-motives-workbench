# Final exact-clause acceptance: candidate 4

## Decision and exact source

**PASS — the explicit Fermat-fourfold clause matches the proved construction for every elliptic curve specified in its statement. Candidate 4 is accepted for integration at this review's mathematical, attribution, and literal-source scope.**

Accepted file: **STRONGER_MANUSCRIPT_CANDIDATE_4.tex**, 94,194 bytes, 1,154 lines, SHA-256 **0d3d085e79dbfa3e2288bd9ab6ce1fbb91f473c804f3a5b8cff1f83d0c16f748**.

Comparison file: accepted candidate 3, 94,060 bytes, SHA-256 **8df2148c8b97e6225ea3b1c480d231a3311eef561e7fbef3a61032bffa7233a2**. Both hashes were independently recomputed. The supplied STRONGER_CANDIDATE_4.diff exactly matches the complete actual unified diff.

Reviewer: GPT-6 Astra Pro, /root/albanese_cd_independent; inherited effort setting, exact value not exposed. This is a manuscript-visible exact-clause check. The earlier protected proof and all subsequent frozen reviews remain untouched. I did not open the other worker's EXPLICIT_FERMAT_STATEMENT_ONLY_REPROOF.md; this acceptance relies on my already recorded source and proof checks and the literal comparison below. No human, different model, additional worker, or formal proof checker was used.

## 1. The only change

The final sentence of main Theorem C, at source line 85, now specifies

\[
X=E\times F_{\mathbf C}^{\,3},
\qquad
F:\ x_0^3+x_1^3+x_2^3=0,
\]

for every complex elliptic curve E with j(E) transcendental over the algebraic closure of Q. It retains all preceding conclusions for the case (i,d)=(3,4): the family uses the elliptic parameter E, is integral and normalized, has zero entire integral singular cycle class, and has nonzero rationalized value map in the full relation quotient.

The exact wording has the quantifier \(\forall E\,\exists Z\), with the target determined by E. It does not assert an exhibited explicit cycle representative, that the selected torsion value survives in P, or a family on the Fermat cube alone.

I verified directly on the raw source bytes that candidate 4 is obtained from candidate 3 by replacing this single clause once. **Every remaining source byte is identical.** All 18 proof environments, the explicit Fermat paragraph at line 530, the source-credit paragraphs, the bibliography, main D, and every later use are therefore unchanged.

## 2. Why the proof covers every allowed E

The unchanged Fermat paragraph chooses \(k=\overline{\mathbf Q}\), \(A=F^3\), and \(\ell=7\). The prior Schoen Fermat-cube result gives an infinite \(\mathrm{CH}^2(A)/7\); Merkurjev–Suslin gives finite \(\mathrm{CH}^2(A)[7]\). These hypotheses and the finite-rank free integral cycle-map image depend on A, not on the choice of E.

The checked group lemma consequently provides

\[
z\in\mathrm{CH}^2(A),\qquad
\operatorname{cl}(z)=0,\qquad
z\otimes(1/7)\ne0
\ \text{in }\mathrm{CH}^2(A)\otimes\mathbf Q_7/\mathbf Z_7.
\]

For **any** E in the new statement, its transcendental j-invariant satisfies precisely Schoen's exterior-product Theorem 0.2 over this original k. The theorem does not impose a further very-general condition on E. A suitable order-seven point a therefore gives a nonzero Chow value

\[
([a]-[0])\times z\ne0
\quad\text{on }E\times A_{\mathbf C}.
\]

The same E serves as the family parameter. The explicit expression

\[
Z=(\Delta_E-E_{\mathrm{param}}\times\{0\})\times z
\]

has codimension three on \(E_{\mathrm{param}}\times(E\times A_{\mathbf C})\). Its origin fibre is zero in Chow, and its entire integral cycle class is zero because \(\operatorname{cl}(z)=0\).

For each fixed E, all defining data lie in a countable algebraically closed \(k_0\subset\mathbf C\). After Schoen has been used over k, the generic-relation lemma applies over this enlarged field. Its nonzero torsion Chow value forces infinite-order quotient values at points generic over k₀. Such points exist because k₀ is countable. Thus \(u_Z\otimes\mathbf Q\ne0\) for each allowed E.

This is the full generated relation quotient: Lemma 9.1 was checked for arbitrary finite sums of arbitrary projective-parameter Albanese-kernel relations. The explicit target clause introduces no restriction on those relations and does not replace them with a smaller subgroup.

The Fermat cubic is smooth in characteristic zero and has a rational point; its cube is an abelian threefold, and the product with E is an abelian fourfold. The equation has rational coefficients, so its complex base change is unambiguous whether the Fermat curve is first regarded over Q or over Qbar.

## 3. Source and downstream scope

The exact predecessor locators were personally checked during the preceding reviews:

- Schoen (2000), *On certain exterior product maps of Chow groups*: Theorem 0.2, p.177; Proposition 3.1, Lemma 3.2, the Fermat-cube paragraph, and Corollary 3.4, p.185.
- Scavia (2024), *Varieties over Qbar with infinite Chow groups modulo almost all primes*: author-version Theorem 1.1 restates the older Fermat result; Theorem 1.2 and Corollary 1.4 give the broader prime range and prior ordinary-Chow consequence.
- Merkurjev–Suslin (1983), Corollary 18.1, p.338.

No new literature search was performed for this one-clause review. All previously required Schoen, Scavia, Totaro, and Colliot-Thélène–Schreieder credits are retained verbatim.

The rationalization proposition and main D are unaffected. The same seed properties feed the same integral split correspondences and projective-space propagation. Neither whole-class vanishing nor nontorsion survival weakens.

## 4. Final checks and limits

The actual diff contains exactly one changed source line and, more precisely, one replaced clause. The entire remaining raw source is byte-identical. Fresh static scans found no duplicate labels, undefined cross-references, undefined citation keys, or unexpected control characters.

No successful compilation or rendered-PDF inspection is claimed by this reviewer. The earlier environment-specific pdflatex.fmt limitation and /root's separately planned build/page inspection remain as recorded. The proof review is relative to the explicit primary imports; it is not formal verification or a global novelty certificate.

**Final integration gate: PASS for the exact candidate-4 hash above. No unresolved mathematical or attribution clause remains from this review.**
