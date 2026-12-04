# Paper10: exposed stabilization and dependency check

## Verdict and scope

**PASS for the complete attached smooth-stabilization argument, its exact integral coefficient-preservation clause, and the parent's proposed truncated-log height argument, with the Stienstra integral formal-group identification kept as an explicit source input.** No defect was found at characteristic two, at a non-power multiple of the characteristic, or at the coefficient-range endpoint.

This is one exposed targeted check of the assigned supporting construction and its interfaces. It is not an independent statement-only attempt, a retry, a proof-acceptance decision for the whole paper, or a novelty verdict. The root owns the seed proof and complete manuscript. The source role owns the direct primary-source audit. No communication with the fresh `formal_height_blind` worker occurred.

Model: GPT-6 Astra Pro (OpenAI). Mode: ChatGPT Pro. Numerical reasoning effort: not exposed. The check began at 2026-11-30 19:55:53 UTC. This report was written at 2026-11-30T20:07:41.521174+00:00.

## 1. The precise stabilization statement checked

Let p be a prime, let R be any F_p-algebra, and let G be a homogeneous polynomial of degree u in u variables, with u at least 1. Singular and zero input forms are permitted. Choose a positive multiple Q of p satisfying Q >= u+2, and put m=Q-1 and d=Q+1. Define

\[
 A=G(x_1,\ldots,x_u)\prod_{i=u+1}^{m}x_i+x_1^m,
 \qquad
 F=yzA+y^{Q+1}+\sum_{i=1}^{m}x_i^{Q+1}-x_1z^Q.
\]

There are m+2=d homogeneous variables. Every term has degree d. The attached proof establishes a smooth projective family over the universal coefficient space, with geometrically integral fibres and trivial relative canonical bundle; it therefore applies after arbitrary base change to R. It also gives an affine-linear embedding of coefficient spaces and a compatible generator of top coherent cohomology. These full family assertions are stronger than the single-prime-field fibre needed in the main construction; inventory coverage must reflect what the final manuscript actually prints.

The source is the attached `sections/core.tex`, theorem and proof at lines 43–76, with the coherent-cohomology and integrality argument at 87–116. The introductory formulation at `sections/introduction.tex:23–29` is an alias with additional representation-cost statements.

## 2. Smoothness, including p=2 and non-power Q

Work over an algebraic closure of an arbitrary residue field of R. Since Q=0 in characteristic p and Q+1=1, differentiation gives

\[
 F_y=zA+y^Q,\qquad F_z=yA,
 \qquad yF_y-zF_z=y^{Q+1}.
\]

If all partial derivatives vanished at a projective point, this identity would force y=0. The remaining x-derivatives would then give

\[
 x_i^Q=0\quad(i>1),\qquad x_1^Q=z^Q.
\]

Thus all x_i with i>1 vanish. If either x_1 or z vanished, all coordinates would vanish, which is impossible projectively. Consequently both x_1 and z are nonzero. The padding variable x_{u+1} exists and has index at least 2, so the padded G-term vanishes at this point and A=x_1^m. This makes F_y=zx_1^m nonzero, the required contradiction.

Every step is valid when p=2: the cancellation in yF_y-zF_z still holds. No step infers x_1=z from x_1^Q=z^Q. Such an inference would be unjustified for a general multiple Q of p, and is not needed. In particular the construction permits Q=p^h+p, which usually is not a p-power.

Euler's homogeneous identity has invertible coefficient d=Q+1=1 in R. The fibre computation therefore rules out the whole projective gradient locus, and in particular all singular points of the hypersurface.

## 3. Relative flatness, projectivity and integrality

Over the universal coefficient ring, F is monic of degree d in y. Its affine homogeneous-coordinate quotient is free, with basis 1,y,...,y^(d-1), over the polynomial ring in the remaining variables. It is consequently flat over the coefficient ring. Localization remains flat, and the degree-zero part defining a standard projective chart is a direct summand as a module over the base ring. Hence the projective hypersurface is flat and finitely presented. Together with the smooth geometric fibres just checked, this gives a smooth morphism. Equivalently, one may apply the relative hypersurface Jacobian criterion on the same chart cover.

Monicity also makes F a non-zero-divisor, so the hypersurface exact sequence is valid over the universal base and after every base change:

\[
 0\longrightarrow\mathcal O_{\mathbf P^{d-1}}(-d)
 \xrightarrow{F}\mathcal O_{\mathbf P^{d-1}}
 \longrightarrow\mathcal O_X\longrightarrow0.
\]

The standard projective-space affine-cover complex gives, compatibly with base change,

\[
 \pi_*\mathcal O_X=\mathcal O_R,\qquad
 R^i\pi_*\mathcal O_X=0\ (0<i<d-2),\qquad
 R^{d-2}\pi_*\mathcal O_X\simeq\mathcal O_R.
\]

The last isomorphism is the connecting map to the rank-one top cohomology of O(-d), whose generator is the Laurent class (x_1...x_myz)^(-1). In the actual stabilized families d is at least 4, so no low-dimensional endpoint obstructs this calculation.

On a geometric fibre H^0(O_X) is its ground field, hence the fibre is connected. A smooth scheme over that field is regular. Distinct irreducible components of a regular locally noetherian scheme cannot meet, since a regular local ring is a domain. Connectedness therefore makes the fibre irreducible; smoothness also makes it reduced. The fibre is geometrically integral. Adjunction for the degree-d hypersurface in P^(d-1) gives omega_(X/R)=O_X. This proves the anticanonical and Calabi–Yau-type numerical assertions used here without asserting any stronger definition of “Calabi–Yau.”

## 4. Exact coefficient preservation over the integers

For a homogeneous integer form H of degree v in v variables, write

\[
 B_t(H)=[(x_1\cdots x_v)^{t-1}]H^{t-1}\quad(t\ge1).
\]

This notation is a coefficient operation even when H defines a singular or reducible scheme. No formal group is attached to such an intermediate form. Use the displayed integer equation F as the chosen lift after reducing modulo p.

For every 1 <= t <= Q one has the **integer equality**

\[
 b_t(F)=B_t(G).
\]

For t=1 both sides are 1. Otherwise put K=t-1. A contribution to the target (x_1...x_myz)^K cannot use -x_1z^Q because K<Q. The only remaining source of z is yzA, with z-exponent 1. All K factors must therefore select yzA. Within A^K, the padding coordinate x_{u+1} has exponent 1 in the padded G summand and exponent 0 in x_1^m. Its target exponent K forces the padded G summand in every factor. Removing the common padding leaves exactly the coefficient defining B_t(G), with no additional multiplicity factor.

The proof uses equality over Z, not just a congruence. It includes t=Q because K=Q-1<Q. It does not assert equality of the entire infinite coefficient sequences. The hypothesis that Q is a multiple of p belongs to the smoothness argument; the coefficient calculation itself only needs the degree and padding inequalities.

This is exactly the first clause of `fg:lem:replica`, `sections/formal_counting.tex:32–38`, proved at 57–65. The remainder of that lemma, at 39–55 and 67–105, concerns CNF replica counts, their unit multipliers, congruences and #P membership. Those clauses are not needed for the focused geometric paper and must not be certified merely by using the first clause.

Taking t=p gives the original mod-p Hasse identity. The coherent Frobenius coefficient can also be checked directly: Frobenius on the ideal in the hypersurface sequence lifts as s -> F^(p-1)s^p, so the Laurent generator is sent to F^(p-1)/(x_1...x_myz)^p. Only the monomial with all exponents p-1 survives the top Laurent quotient. This gives the coefficient B_p(F), semilinearly over a general base. The attached text credits Katz's Algorithm (2.3.7.14) and Special Case (2.3.7.17), pp.35–36; I did not newly open that primary source.

## 5. Coefficient-space embedding and size

Each monomial of G is multiplied by the same factor yz times the padding product. Distinct input monomials therefore remain distinct. None coincides with a fixed summand of F: the padding coordinate distinguishes it from yzx_1^m, and the remaining fixed summands lack the same y,z pattern. Projection onto these coefficient positions is a left inverse. Thus the coefficient-space map is an affine-linear embedding, and the coefficient of y^d is always 1.

For an input with T distinct terms the equation gains at most m+3 terms. Balanced products and repeated squaring give the attached O(d log d) extra arithmetic-circuit bound. The least multiple Q of p with Q >= u+2 satisfies Q < u+2+p, hence d <= u+p+2. This bound must not be applied to a Q chosen under extra requirements such as Q >= p^h or to a least-p-power choice with extra parity conditions.

## 6. Application to the all-finite-heights seed

For h>=2, the seed proposition supplies an integer form G in u=q-1 variables, where q=p^h, and the exact period identity

\[
 B_t(G)=0\quad(2\le t<q),\qquad
 v_p(B_q(G))=h-1.
\]

The first assertion follows from the stronger attached identity that B_(r+1) is zero unless q-1 divides r. The seed proof itself remains the root's assigned part of the full manuscript check. I read it to identify this exact interface; this record does not add a separate seed reconstruction.

Choose Q=q+p. Then Q is a positive multiple of p, Q>=u+2, and Q>=q. There are exactly p padding variables, and the stabilized hypersurface has

\[
 d=Q+1=p^h+p+1,\qquad \dim X=d-2=p^h+p-1.
\]

All the required coefficients through q are preserved as integers. The degree, variable count, dimension, smoothness and geometric-integrality conclusions therefore match the printed main statement at `formal_seeds.tex:176–187`.

## 7. The parent's narrower height argument

Use the integral formal-group law supplied by Stienstra for the chosen lifted smooth anticanonical hypersurface, with normalized logarithm

\[
 L(T)=\sum_{t\ge1}\frac{b_t}{t}T^t.
\]

The exact zero coefficients give

\[
 L(T)=T+aT^q+O(T^{q+1}),\qquad a=b_q/q.
\]

In characteristic zero its p-series is L^(-1)(pL(T)). Truncating at degree q gives the literal coefficient identity

\[
 [p](T)=pT+(p-p^q)aT^q+O(T^{q+1}).
\]

The coefficient at q is

\[
 (1-p^{q-1})\,\frac{b_q}{p^{h-1}},
\]

which is a p-adic unit because v_p(b_q)=h-1. All coefficients in degrees 2 through q-1 vanish exactly. Stienstra's integral law supplies integrality of the p-series; after reduction its first nonzero degree is q=p^h. The formal group therefore has exact height h. This proof needs neither a general p-typicalization theorem nor the entire general logarithmic-height recursion.

The direct source input remains Stienstra, “Formal group laws arising from algebraic varieties,” American Journal of Mathematics 109 (1987), 907–925, Theorem1 p.907 and its hypersurface specialization p.908, with the functor/base-change construction. The current source worker is checking that primary source separately; its read is not claimed as mine. No completion of that source gate is inferred from this report.

## 8. The revised h=1 seed

The parent's proposed uniform truncation proof uses

\[
 u=p-1,\qquad G=\sum_{i=1}^{p-1}x_i^{p-1},\qquad Q=2p.
\]

For 2<=t<p, a diagonal contribution would require (p-1)n_i=t-1 for each i, which is impossible. At t=p, each summand must be selected once, so B_p(G)=(p-1)!, a p-adic unit. At p=2 this is simply G=x_1, the lower vanishing range is empty, and B_2=1.

The inequalities Q>=u+2 and Q>=p hold for every prime. There are again exactly p padding variables and d=2p+1. The same truncated-log argument, now q=p and h=1, applies. Thus this replacement preserves the original main statement and its degree formula while avoiding an appeal to the mixed height-one proposition. It is an exposed proof simplification, not another statement-only attempt or a new main result.

## 9. Larger admissible degrees

For any d congruent to 1 modulo p with d>=p^h+p+1, set Q=d-1 and retain the same seed. All the smoothness and coefficient-range inequalities remain valid. The argument therefore constructs a hypersurface of exact height h and dimension d-2 at every such degree. This is a direct corollary of the same construction, not an extrapolation from arithmetic samples, and makes no assertion about other congruence classes or minimal possible degree.

## 10. Inventory and provenance consequences

The main all-heights row and its introductory alias can be associated with the same new geometric theorem after the root accepts the complete proof and source gates. The coefficient-seed row has additional exact-period and representation-cost clauses; the stabilization rows have universal-family and coefficient-space clauses. Final printed-label mappings must match those clauses, not only the main theorem's single-fibre consequence.

The introductory all-heights alias also asserts construction time polynomial in displayed degree. The attached seed construction provides O(Ns) binary-vector work on O(log N)-bit integers and O(Ns+log N) circuit gates, with s<=N. Combined with stabilization, this is polynomial in displayed degree. It is not polynomial in the binary encoding length of a variable height h. Printing this short output-size statement would cover the alias's additional clause without importing any complexity-completeness theorem.

The replica lemma and the height-one proposition are mixed rows. The general logarithmic-height lemma, its derivative refinements, exact-height decision completeness, fixed-threshold complexity, sparse algorithms and full-height PSPACE bounds remain separate unless independently printed and reviewed. The focused construction supplies the fixed seed used in an old reduction; it does not itself prove or register that reduction.

`INVENTORY_DISPOSITIONS.tsv` records these proposed clause scopes, including aliases and adjacent exclusions. `HISTORICAL_EVENT_POINTERS.json` preserves extracted historical event metadata. Indexed associations are not attempt counts. No historical recorded_checks string has been edited, and no global inventory application is authorized by these proposed mappings.

## Limits

No new finite program was run: the assigned coefficient and smoothness claims are established symbolically for all admissible parameters. No numerical sample is used as an infinite-family certificate. No source file, old proof, or frozen attempt was modified. All output is owned analysis under `records/formal_heights_exposed/`; no external paper or source extraction is copied there. No novelty verdict or whole-paper acceptance is supplied.
