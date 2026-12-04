# Full exposed expert reading: Paper10

## Verdict and reading bases

**PASS: no substantive mathematical gap found in the complete assembled proof.** This is a complete exposed expert reading. It is not an independent reconstruction, a fresh statement-only attempt, a new retry, human review, or formal certification. This role checks the complete seed proof as well as the stabilization and height interfaces; the earlier targeted snapshot’s narrower allocation remains unchanged historically.

The initial full reading covered every line **1–688**, in three complete displayed ranges 1–245,246–490,491–688, of `papers/10_formal_heights/VOL_III_A_MOTIVES_10_formal_heights.tex`, SHA256 **2b104348b555f78665636467124663798b902cd24fbc64ee16cb246da443ac1f**. That reading basis is retained here.

The subsequent complete reading covered every line **1–715**, in complete continuous ranges 1–34,35–185,186–420,421–634,635–715, SHA256 **8b0e74dfe4e3da2e54d6cc85ab105fc0005e62e37ad370e995e824ffc68f701a**. It includes the two additional recent-context references and the explicit partial-attempt Method paragraph. **All line locators below refer to this715-line basis.** The fresh blind worker was not contacted, and its output was not opened.

The final716-line source has SHA256 **3b0f06c69ec9fa5ff55e3483104baa66675ba3972bb836a71c4c46d52258db61**. A separate `LAYOUT_DELTA_ACCEPTANCE.json` verifies that deleting its one added bibliography `\small` line recovers the715-line expert basis byte for byte. No mathematical, citation or bibliography-entry text changes. This worker makes no separate visual/PDF review claim.

Reviewer: **GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode**; numerical reasoning effort not exposed. The result and exposure JSON files record actual preparation timestamps and exact hashes. No manuscript or global table was edited. All fourteen records of the earlier exposed freeze remain unchanged. No mathematical program, simulation or test was executed for this reading. Python was used for metadata extraction, hashing and report production only.

## Complete formal-statement coverage

There are **nine formal environments**, including a definition, one main theorem, a known-input proposition, supporting statements, a corollary and an example. This does not mean nine new mathematical results.

| Printed label | TeX label | Exact scope read and checked | Verdict |
|---|---|---|---|
| Definition 1.1 | `def-height-formal-group` | Infinitesimal multiplicative-cohomology kernel and height convention,70–93 | Compatible with the stated geometric input in the dimensions used |
| TheoremA | `thm-height-prime-field` | Every prime and finite height over the specified prime field; degree/variables p^h+p+1,95–104 and553–590 | PASS |
| Proposition 3.1 | `prop-height-stienstra` | Integral one-dimensional law, specialization and coefficient logarithm for d≥4,216–249 | PASS with the explicit known theorem and source-role interface |
| Lemma 3.2 | `lem-height-truncated-log` | Exact lower-degree vanishing and first valuation imply exact height,251–277 | PASS |
| Proposition 4.1 | `prop-height-stabilization` | Integral coefficients, arbitrary-base smooth family, geometric integrality, cohomology/base change and coefficient embedding,283–385; costs392–397 | PASS |
| Lemma 5.1 | `lem-height-binary-sums` | Full greedy subset-sum statement,408–423 | PASS |
| Proposition 5.2 | `prop-height-seed` | Every-r coefficient identity and valuation,425–534; construction costs536–547 | PASS |
| Corollary 6.1 | `cor-height-larger-degrees` | Every larger d≡1 modp above the stated threshold,592–605 | PASS |
| Example 6.2 | `ex-height-two` | Explicit p=2,h=2 equation and integral logarithm,607–630 | PASS as an illustration of the general proof |

The introduction, both outlines, scope section, Method statement, bibliography and the separate p=2,h=3 illustration were also read. The table does not omit non-environment assertions such as output-sensitive complexity or universal-family base change.

## 1. The geometric formal-group input

Proposition 3.1 is a cited known specialization, not an original theorem. Its assumptions match the recorded Stienstra interface. Z_p is noetherian and flat over Z. A homogeneous equation with nonzero reduction is a nonzero divisor in the polynomial domain. If pA=Ftilde B, reduction modulo p forces B=pB_1 and cancellation gives A=Ftilde B_1. Thus the quotient has no p-torsion and is flat over the DVR. Localization and degree-zero summands give the same flatness on projective charts. This checks the flatness premise directly.

For one degree-d equation in d variables, Stienstra’s parameters are N=d−1 and r=1. His positive exponent vectors of total degree d consist of the single all-ones vector. This gives dimension one and the displayed diagonal coefficient formula. The printed d≥4 scope suffices for every constructed hypersurface. The relevant specialization is the surjection Z_p→F_p, so no descent from an algebraic closure is inserted.

For the constant nilpotent thickening, reduction on units has a section. Its principal-units kernel is therefore a direct factor, and its cohomology is the displayed kernel of Definition 1.1. The cited étale comparison gives the convention used. Integrality belongs to the formal-group law and its p-series, not to every coefficient of the logarithm.

The exact primary theorem and relevant proof were read by the separate source reviewer. This worker read the complete internal `STIENSTRA_INTERFACE.md`, not the external Stienstra or Artin–Mazur PDF. Its locators are Stienstra Theorem 1, pp.907–908; specialization§3.9, p.914; relevant proof§4, pp.914–919; and Artin–Mazur II§1, pp.103–104. These source-role readings are not double-counted as this worker’s primary-source reads or as independent attempts.

## 2. The truncated-logarithm lemma

Put q=p^h and a=B/q. The hypothesis is the full expansion L(T)=T+aT^q+O(T^(q+1)), with every coefficient of degrees2 throughq−1 exactly zero. Formal composition over Q_p gives L^−1(T)=T−aT^q+O(T^(q+1)), hence

[p](T)=pT+(p−p^q)aT^q+O(T^(q+1))
       =pT+(1−p^(q−1))(B/p^(h−1))T^q+O(T^(q+1)).

The coefficient at q is a p-adic unit, including p=2,h=1. All preceding nonlinear coefficients are zero. The integral law makes its p-series integral, so reduction yields first nonzero term at degree p^h. No arbitrary-logarithm recursion is needed.

Vanishing only modulo p, or only at lower p-power indices, would not suffice for this shortened argument. The seed and stabilization supply exact integer vanishing at every lower degree. This is the key hypothesis preserved through the full proof.

## 3. Smooth stabilization and its universal scope

With m=Q−1 and d=Q+1, A_G has degree m and F_G has degree d in exactly d variables. Since Q≥u+2, the padding product is nonempty and includes a variable with index at least two.

For 1≤t≤Q put r=t−1<Q. A factor −x_1z^Q cannot contribute to the target diagonal monomial of F_G^r, because its z exponent is already too large. The only other z-containing term is yzA_G, so every factor must select it. The target exponent of the padding variable x_(u+1) then forces each factor of A_G to select the padded G term. Removing the padding gives B_t(F_G)=B_t(G), with no omitted multiplicity, including r=0 and t=Q. This is a polynomial identity in the coefficients of G, valid universally and after every base change. In particular it gives the old Hasse identity B_p(F_G)=B_p(G) over any F_p-algebra, since Q is a positive p-multiple.

For smoothness, p divides Q, so the derivatives satisfy F_y=zA_G+y^Q, F_z=yA_G and yF_y−zF_z=y^(Q+1). At a common zero of all partials over an algebraic closure, y=0. The remaining partials force x_i^Q=0 for i>1 and x_1^Q=z^Q. At a projective point, x_1 and z must both be nonzero. The padding vanishes, A_G=x_1^m, and F_y=zx_1^m is nonzero, a contradiction. The argument does not infer x_1=z, require Q to be a p-power, or exclude characteristic two. It shows there is no projective common zero of all partials, so the hypersurface Jacobian criterion applies.

Over every F_p-algebra R, monicity in y makes the coordinate ring free over R[x_1,…,x_m,z] with basis 1,y,…,y^(d−1). It is flat over R. Homogeneous localizations remain flat, and their degree-zero components are R-direct summands. The projective family is finitely presented, and the same calculation proves smooth geometric fibres. The flat-fibre criterion, Stacks Tag 01V8, gives smoothness without reducedness or noetherian assumptions on R. Projectivity is built into the construction.

Monicity also makes the hypersurface sequence exact after every base change. Projective-space cohomology over an arbitrary ring gives π_*O_X=R and

R^(d−2)π_*O_X ≅ H^(d−1)(P^(d−1)_R,O(−d)) ≅ R.

The Čech description leaves exactly the Laurent monomial (x_1⋯x_myz)^−1. It gives the specified generator and arbitrary-base-change compatibility. The direct source reading of Tags 01XT and01XV supports precisely these arbitrary-ring assertions.

On a geometric fibre, H^0(O_X) is its ground field, so it is connected. Smoothness implies regularity. Its local rings are domains by Tag 00NP; hence distinct irreducible components cannot meet. A noetherian connected regular fibre has exactly one irreducible component and is reduced, therefore integral. This proves geometric integrality, not only connectedness. The determinant of the conormal sequence, with ambient ω_P=O(−d) and conormal O_X(−d), gives trivial canonical bundle on each fibre.

Distinct monomials of G occupy distinct coefficient positions after multiplication by yz times the padding. None collides with a fixed added monomial. Projection recovers every input coefficient; every other coefficient is fixed. This gives an affine-linear closed embedding, valid on coefficient schemes and over nonreduced algebras, not only an injection of rational points.

The manuscript prints the coefficient identity and the trivialized coherent line. It does not identify Frobenius action on that line. The old introduction alias’s extra action clause is therefore kept outside the fully covered scope.

## 4. The coefficient seed: all parameters and all coefficients

For h≥2 the multiplicity list has s=(2h−1)(p−1) entries and total N=p^h−1. The identities include h=2, when the intermediate range is empty, and p=2, when the last multiplicity p−2 is zero. Removing the distinguished1 leaves w of sum N−1, beginning with 2p−2 ones. Before the first weight p^k, the total of lower weights is2(p^k−1), which verifies the no-gap inequality. Repeated occurrences only increase the preceding total.

Lemma 5.1’s descending-greedy induction is complete. If the largest weight is selected, the remaining target lies in the preceding available range; if it is omitted, the no-gap inequality gives the same conclusion. The prefix times S_j are strictly increasing. Their specified prefix vectors have the required weighted sums, and the greedy vectors at other times do too. Thus every vector is specified and w·u_t=t, with u_0=0 and u_(N−1) the all-ones vector.

Every monomial exponent1+u_(t,j)−u_(t−1,j) belongs to0,1,2. Telescoping gives degree N. M_1 is the only monomial involving x_1. Equality of two other exponent columns would force equality of their binary coordinate histories, starting from u_0=0. A specified prefix vector separates those columns, contradiction. There are exactly s distinct monomials, all with coefficient one.

For a diagonal contribution in G^r, the x_1 exponent forces r=aN and n_1=a. The other multiplicities n′ sum to a(N−1). Each remaining coordinate gives (u_t−u_(t−1))·n′=a. Summing from zero gives u_t·n′=at. Evaluating at prefix times and taking successive differences forces n_(j+1)=aw_j. Conversely n=aν has the correct total and every required exponent. There is exactly one count vector. The multinomial theorem therefore gives the full identity

B_(r+1)(G)=0 if N does not divide r,
and B_(aN+1)(G)=(aN)!/∏(aν_j)! for every a≥0.

This includes r=0. It is an infinite-family proof for every coefficient index, not evidence from arithmetic samples. For 2≤t<p^h,0<t−1<N gives exact integer vanishing. At t=p^h, the coefficient is N!/∏ν_j!. Legendre’s formula yields

v_p(B)=(s−h(p−1))/(p−1)=h−1,

because each ν_j is a p-power and N has h digits all equal to p−1. No cancellation or unproved uniqueness claim remains.

## 5. Representation costs and the main theorem

The seed uses N vectors of length s−1, obtained using O(Ns) comparisons/subtractions on O(logN)-bit integers. Prefix choices and adjacent differences are explicitly computable. Precomputing squares and multiplying monomials gives O(Ns+logN) arithmetic gates. Since ν_j≥1 and the total is N, s≤N. The resulting construction time is polynomial in displayed degree, including bit costs. It is not polynomial in the binary length of varying h, as the paper expressly states.

For stabilization, the least p-multiple Q≥u+2 is less than u+2+p, yielding d=Q+1≤u+p+2. Padding products and repeated squaring add O(d logd) gates. A list of T monomials gains at most m+3 terms. The least-Q assertion concerns only this inequality; it is not a bound on a least p-power or on Q subject to an additional height condition. These are representation bounds, not counting-complexity classifications.

For h≥2, set u=p^h−1 and Q=p^h+p. Then p|Q, Q≥u+2 and Q≥p^h; the padding has p variables. The stabilized degree and variable count are p^h+p+1, and dimension is p^h+p−1. Exact lower integer vanishing and the valuation survive. The integral law and truncated-log lemma prove height h over the stated F_p.

For h=1, G is the Fermat coefficient polynomial of degree p−1 in p−1 variables. No diagonal coefficient occurs for2≤t<p, while B_p=(p−1)! is a unit. At p=2, G=x_1 and the lower range is empty. With Q=2p all bounds hold, giving degree 2p+1. The proof does not attach a smooth variety or a formal group to the intermediate Fermat polynomial; only the final hypersurface receives the formal-group interpretation. It therefore does not rely on the defective height-one Fermat illustration recorded in the external source audit.

For any larger d≡1 modp above p^h+p+1, set Q=d−1. The same inequalities preserve every needed coefficient and prove Corollary 6.1 over the same prime field. The paper claims neither infinite height nor equality of the entire logarithms before and after stabilization.

## 6. Examples, literature, provenance and limits

For p=2,h=2, B_2=B_3=0 and B_4=6. With Q=6 the equation has degree 7 in P^6. Its logarithm is T+(3/2)T^4+O(T^5), and [2](T)=2T−21T^4+O(T^5), so reduction has height 2. The h=3 illustration has7!/(2!2!)=1260, valuation 2, and stabilized degree 11. These hand-checkable finite identities agree with the general proof; they do not replace it. No program replay was needed for this reading.

The comparison correctly separates KTYII’s algebraically closed-field existence from specified prime-field equations. KTYI’s smaller F_2 examples of every even height 2r, degree 2^r+1 and dimension2^r−1, are explicitly acknowledged. The separated-variable mechanism is credited in title, abstract and construction. No firstness, optimality or exhaustive novelty claim is made. The two added K3 references concern bounded prime/height ranges in fixed dimension and supply context only; they are not premises.

This worker read the complete source-role `NOVELTY_AND_CREDIT.md`, `FINAL_SOURCE_AUDIT.md` and `STACKS_SUPPORT_SUPPLEMENT.md`. They retain exact versions and locators, the identified KTY illustrative/typographical defects, and the restricted scope of the computational-source readings. This worker did not repeat those external paper readings or replay their datasets. The seven bibliography entries were checked for consistency with the scoped source-role evidence, not falsely counted as seven new complete primary-paper audits.

The worker personally opened official Stacks sources as logged separately: complete relevant projective-space cohomology and base-change proofs (01XT/01XV), smooth-fibre criterion01V8 and its local algebra00TF, and the regular-local-domain statement/proof00NP. The stable tag avoids numbering drift for01V8. Not every lemma cited inside those proofs was opened. The direct lookups were two targeted foundation queries, not an expanded novelty search.

The Method paragraph explicitly preserves the separate statement-only attempt as PARTIAL at the general prime-field smooth-member step. It distinguishes that record from exposed complete-proof checks and reports its special-case scope. This wording was compared with the parent’s supplied summary; the sealed fresh-worker output itself was deliberately not read. The present review cannot upgrade its verdict or create another independent attempt.

## Disposition

No mathematical repair is requested. The main theorem, full universal stabilization, every-r seed identity, direct height lemma, larger-degree corollary and output-sensitive construction bounds pass this exposed reading. Known inputs retain their hypotheses and credit.

The separately frozen nine-row amendment permits full coverage of four exact old statements. Three other rows are partial, and two broad rows receive only special-case provenance. It does not promote unprinted coherent Frobenius action, arbitrary-logarithm recursion, replica counting formulas, the point-count/complexity parts of height one, or any counting/formal-group aggregate. All historical recorded_checks fields and the original fourteen-file freeze remain unchanged. Registration, inventory application, final visual review and acceptance remain separate parent-controlled actions.
