# Post-freeze exposed proof comparison

**Date:** 30 November 2026. Frozen-artifact and source hashes checked at 2026-11-30T10:05:26.797869+00:00.

**Reviewer:** GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort not exposed. This is a same-model exposed proof check, not a successful statement-only reconstruction of G, human review, or formal verification.

**Manuscript checked:** `papers/06_jacobian_summands/VOL_III_A_MOTIVES_06_jacobian_summands.tex`, SHA256 `f9d8ffa4faf1aa75044df6463be31d58458861a9ba0ef1f38b2286cf87f762d4`.

**Frozen record preserved:** all six files in `SHA256SUMS` still match that manifest. The manifest's own SHA256 remains `810bc173fde25286e946a4f96ad50699fc5f9e3ed26ac172a88f1b9b6371078a`. No frozen byte or pre-comparison verdict was changed.

## 1. Verdict

The manuscript's Lemma `lem-jac-chern-extraction` closes the missing implication in G in every positive dimension. Its integral K-class and virtual Chern-class construction is valid. After exposure to this argument, I find no mathematical gap in the chain

\[
\delta_1\text{ integrally algebraic}
\Longrightarrow
R_A\text{ integrally algebraic}
\Longrightarrow
A\text{ an actual summand of a product of Jacobians}.
\]

Together with the reverse implication already established in the frozen reconstruction, this verifies the full equivalence claimed by Theorem A at the level of this same-model exposed check. The conclusion is not based on assuming an integral Chow Fourier transform.

The manuscript's original algebraic proof of H is also valid. The newly transcribed torus K-theory proof matches the frozen proof and is valid. The two Gram determinants differ exactly by change of basis, not by a mathematical discrepancy.

The frozen statement-only result remains what it was: H proved, G reconstructed only as (2)⇔(3)⇒(1). This later acceptance of G must not be backdated into that record. The parent reported that another fresh worker independently found the extraction; this report did not read or rely on that worker's record.

## 2. What the blind reconstruction missed

The frozen gap discussion considered a Fourier transform that takes the first-projector class directly to a curve class. That approach encounters the ordinary-integral Fourier-kernel problem described there.

The manuscript uses the other factor. With δ₁ of bidegree (1,2g−1), partial Fourier transformation in the **second** factor sends δ₁ to the divisor P. Higher Chern-character terms move strictly to one side of the equal-bidegree line. Taking the ordinary integral total Chern class then exponentiates the surviving P term. The needed divided power appears as a component of an already integral Chern class.

This is the decisive distinction. The earlier gap was a limitation of that reconstruction, not a refutation of the manuscript's alternative K-theoretic argument.

## 3. Reconstruction and audit of the extraction in all dimensions

### 3.1. Lifting a cycle to integral K-theory

Choose a representative

\[
Z=\sum_i n_i Z_i\in\mathrm{CH}^g(A\times A),
\qquad n_i\in\mathbb Z,
\qquad \operatorname{cl}(Z)=\delta_1,
\]

with each Z_i integral of codimension g. Set

\[
K=\sum_i n_i[\mathcal O_{Z_i}].
\]

On a smooth projective variety coherent sheaves have finite locally free resolutions, so K is an integral class in vector-bundle K-theory. Negative coefficients simply make it virtual. No claim that this construction is independent of the chosen Chow representative is needed; existence of one lift suffices.

The leading-term theorem gives

\[
\operatorname{ch}_j(K)=0\;(j<g),
\qquad
\operatorname{ch}_g(K)=\delta_1.
\tag{3.1}
\]

The coefficient in the second identity is one, not (g−1)! or its reciprocal. I directly viewed Fulton, *Intersection Theory*, printed p.294, Example 15.2.16(a): the formula is the fundamental cycle plus lower-dimensional terms. This is precisely (3.1) after converting dimension grading to codimension grading.

### 3.2. The partial transform is integral in K-theory

On A_a×A_x×Â_y, define

\[
E=R(q_{a,y})_*\bigl(p_{a,x}^*K\otimes\mathcal P_{x,y}\bigr).
\]

The projection is smooth and proper. Derived pullback, tensor product with a line bundle, and proper pushforward give an integral perfect K-class. In particular, no cohomological-concentration or locally-free Fourier-transform hypothesis is required.

Grothendieck–Riemann–Roch applies to the smooth varieties involved. Their tangent bundles are trivial, so the Todd factor is one. Consequently

\[
\operatorname{ch}(E)
=(q_{a,y})_*\bigl(p_{a,x}^*\operatorname{ch}(K)\exp(P_{x,y})\bigr).
\tag{3.2}
\]

This identity is used in rational Chow groups or rational Betti cohomology. The integral object is E itself; no term of exp(P) is assumed to be an ordinary integral algebraic class. Fulton's Theorem 15.2 on printed p.286 and the relative form, Example 15.2.8 on p.291, were directly viewed and support exactly this operation.

### 3.3. Every unwanted term has strictly positive degree difference

For a component of bidegree (a,b) on A_a×A_x, the kernel term that can survive integration over A_x has degree 2g−b in both x and y. Its output bidegree is therefore

\[
(a,2g-b).
\]

For an input from ch_j(K), a+b=2j. The output degree difference is

\[
a-(2g-b)=2(j-g).
\tag{3.3}
\]

By (3.1), j<g contributes nothing. The j=g term consists **only** of δ₁, because the entire degree-g Chern character equals that projector, not merely a class acting as the identity on H¹. Every j>g term has strictly positive output difference. Thus there are no negative-difference terms that could later combine with positive ones to produce an equal-bidegree contribution.

This point is dimension independent. It uses the full purity of the stated projector class. Replacing the hypothesis by an arbitrary correspondence acting as identity on H¹ would not suffice.

### 3.4. The sign and unit normalization of the P term

The manuscript gives an exterior-algebra computation. There is also a short geometric verification that avoids all orientation ambiguity.

The normal bundle of the diagonal in A×A is the trivial tangent bundle of A. Thus ch(O_Δ)=[Δ]. Partial Fourier transformation of O_Δ in the second factor is exactly the normalized Poincaré line bundle on A×Â: on the support x=a, the projection to (a,y) is an isomorphism and the kernel restricts to P_{a,y}. There is no derived shift.

It follows that

\[
\mathcal F_x([\Delta])=\exp(P).
\]

The diagonal component of bidegree (i,2g−i) is δ_i, and its image has bidegree (i,i). Comparing those components gives

\[
\mathcal F_x(\delta_i)=\frac{P^i}{i!},
\qquad \mathcal F_x(\delta_1)=P.
\tag{3.4}
\]

This checks the sign and the absence of a scalar multiplier for every g. It is consistent with the manuscript's formula using the diagonal product ∏(x_i−a_i). The remaining universal sign in the mixed curve-to-homomorphism convention is separately fixed as in the packet and causes no denominator.

Combining (3.3) and (3.4),

\[
\operatorname{ch}(E)=P+\eta,
\]

where every Künneth component of η has strictly positive first-minus-second degree.

### 3.5. Virtual Chern classes are integral; the factorial appears only in cohomological identification

For a virtual vector-bundle class E=E⁺−E⁻, the definition

\[
c_t(E)=c_t(E^+)c_t(E^-)^{-1}
\]

has coefficients in the ordinary integral Chow ring. The inverse of a power series with constant coefficient one is obtained recursively by integer polynomials. Nilpotence of positive codimension makes every coefficient relevant here finite.

The familiar identity

\[
c_t(E)=\exp\left(\sum_{j\ge1}(-1)^{j-1}(j-1)!
\operatorname{ch}_j(E)t^j\right)
\tag{3.5}
\]

holds in rational cohomology for these same integral classes. I directly viewed Fulton p.284, Example 15.1.2(d), which extends the Chern-character/Newton identities to arbitrary K-classes. Formula (3.5) is their formal logarithmic form.

Give a Künneth component (a,b) weight a−b. All terms present here have nonnegative weight, and weight is additive under multiplication. The strictly positive weight terms form an ideal in this nonnegative-weight subalgebra. Passing to the weight-zero quotient in (3.5) leaves only ch₁(E)=P, hence

\[
\bigl(c_t(E)\bigr)_{\mathrm{weight}\,0}=\exp(Pt).
\tag{3.6}
\]

Therefore the bidegree (2g−1,2g−1) component of the integral class c_{2g−1}(E) is exactly P^(2g−1)/(2g−1)!.

There is no division by a factorial in the Chow group. The output c_{2g−1}(E) is integral before its Betti class is identified. The exponential in (3.6) is the standard rational formula for its cohomology class.

The transform E has virtual rank zero. This is not an objection: a rank-zero virtual class can have nonzero higher Chern classes. For example c_t([O]−[L])=(1+c₁(L)t)^−1. Treating E as an actual rank-zero bundle would be an invalid replacement, and the manuscript correctly avoids it.

### 3.6. Extracting the pure mixed curve class uses only integral operations

The codimension 2g−1 Chern class is a one-cycle on X=A×Â. In cohomological degree 4g−2 the factor dimensions allow only

\[
(2g-2,2g),\quad(2g-1,2g-1),\quad(2g,2g-2).
\]

Let p,q be the two projections and i,j the zero-section inclusions. For the integral cycle z=c_{2g−1}(E), set

\[
z'=z-i_*p_*z-j_*q_*z.
\]

The two subtractions remove the two pure homology components and leave the mixed component unchanged. The composites p∘i and q∘j are identities; the cross composites are constant and have zero pushforward on one-cycles. All four maps are algebraic and all coefficients are integers.

This step does not assume that arbitrary Künneth projection on algebraic cycles is integral. It works because a one-cycle on a product has only the two pure components and one mixed component, and the pure projections have the displayed integral geometric realizations.

The rational computation gives cl(z')=R_A in rational cohomology. Both classes are integral and the Betti cohomology of A×Â is torsion free, so the equality is also integral. That last torsion-free observation is implicit in the manuscript's Künneth argument; adding it as one explicit sentence would help readers but is not a missing hypothesis.

### 3.7. Endpoint and stress checks

- **g=1:** c_{2g−1}=c₁ is legitimate; the same three bidegrees and axis subtraction apply. No argument requires g≥2.
- **Nonprincipal A:** no polarization is chosen in the extraction. The normalized Poincaré bundle exists for A×Â and the diagonal normalization is intrinsic.
- **Signed or singular cycle components:** coherent structure-sheaf classes and the leading-term theorem apply; negative multiplicities are handled in K₀.
- **Higher Chern-character terms:** they may be arbitrary and need not vanish. Equation (3.3), not a special form of those terms, excludes their contribution to weight zero.
- **Odd Künneth degrees:** the weight bookkeeping remains valid. Koszul signs may alter coefficients of positive-weight terms but cannot change their weight.
- **A general identity-on-H¹ correspondence:** the proof is not applicable unless its entire degree-g class is δ₁. This prevents a false deduction that the diagonal automatically gives a retraction for every A.
- **The diagonal check:** its transform is a line bundle, whose higher Chern classes vanish. Its full degree-g input has all δ_i, so its balanced transformed character is exp(P), not just P. The extra balanced terms cancel the higher total Chern classes, as they should.
- **Integral curve to retraction:** the previously frozen mixed-curve argument applies verbatim. Normalization of each curve and the Picard/Albanese maps give an actual integral homomorphism; faithfulness of integral H₁ identifies it with id_A.

These checks support the full-dimensional lemma and Theorem A. No correction to their mathematical statements or core proof is required by this review.

## 4. Comparison of the two proofs of H

### 4.1. Notation and Gram matrices

The original manuscript uses the determinant coefficients

\[
c_1(E)=a\ell_1+bP+c\ell_2,
\]

whereas the frozen proof and the manuscript's second proof use slope coefficients

\[
c_1(E)/r=x\ell_1+y\ell_2+zP.
\]

Thus a=rx, b=rz and c=ry. The original valuation inequality 2v₂(b)>v₂(r) is exactly the extra divisibility v₂(r)+2v₂(z)>0 that appears in the frozen argument.

The frozen degree-two basis is

\[
(\ell_1^2/4,\ell_2^2/4,\ell_1P,\ell_2P,\ell_1\ell_2,P^2/2),
\]

while the manuscript uses the unscaled monomials in another order. Up to permutation, the basis scales are 4,4,1,1,1,2. A Gram determinant scales by the square of their product, so

\[
(4\cdot4\cdot2)^2\cdot5120
=1024\cdot5120
=5\,242\,880.
\]

Both matrices and both determinants are correct.

### 4.2. The original algebraic arithmetic proof

The three numerical integrality conditions used in the manuscript are valid: the two restrictions of c₂ have the stated integral degrees, and Riemann–Roch on the abelian fourfold gives χ(E)=(2ac−b²)²/r³.

For even rank, the restriction inequalities imply 2v₂(a)+1≥v₂(r) and 2v₂(c)+1≥v₂(r). Assuming 2v₂(b)≤v₂(r) makes b² the unique term of smallest valuation in 2ac−b², contradicting the Euler-characteristic condition. The remaining possible failure of v₂(a)+v₂(c)≥v₂(r) occurs only at the stated odd valuation endpoint and is likewise excluded by χ(E). The resulting four degree-two coefficients belong to Z_(2).

For c₃, the case v₂(r)≥2 uses v₂(r−2)=1, and the displayed lower bound is two. For v₂(r)=1, either r=2 and c₃=0, or v₂(r−2)≥2. The odd-rank case is immediate. Products c₂·c₁ and triple c₁ products are covered by the listed coefficients and cubic mixed scalars. Finally, the mixed map of an actual integral curve is an integer endomorphism, so membership in 2Z_(2) proves evenness. No odd-prime denominator is improperly discarded in this last step.

This is a full proof of H. It uses only the structure theorem, ordinary Chern-class integrality, Riemann–Roch and the explicit divisor algebra.

### 4.3. The transcribed topological proof

I checked the `lem-jac-torus-character` statement and its proof, followed by the entire second proof of `prop-jac-semihom`, in the manuscript with the source hash stated above. The transcription preserves all substantive parts of the frozen argument:

1. The circle generator is normalized by (2πi)⁻¹z⁻¹dz, with integral one, and the K-theory exterior basis maps to the integral cohomology exterior basis.
2. The claim is explicitly confined to Betti Chern-character integrality and does not assert integral algebraicity of its components.
3. The block patterns are (x,2y,z,z) and (2x,y,z,z), with Pfaffian q=2xy−z².
4. The integrality of rxy, rxz, ryz, rz² and rzq is correctly extracted from distinct exterior coefficients.
5. The minimum-valuation argument includes q=0 through the convention v₂(0)=+∞.
6. The three cases proving r(r−1)z²∈2ℤ cover all ranks and slopes.
7. The last-coordinate obstruction uses the already proved numerical independence, so the different scaled basis causes no ambiguity.
8. The formulas m(c₃(E))=−r(r−1)(r−2)zq and the displayed m(Hc₂(E)) agree exactly with the frozen exterior computation.
9. The three kinds of degree-three ring generators are exhausted.

No transcription error or mathematical discrepancy was found.

### 4.4. Do both proofs add value?

Yes, provided their different inputs are made clear, as the current text does. The first proof is an algebraic arithmetic argument from a small set of Chern-number integrality conditions and Euler characteristic. It avoids importing torus K-theory. The second isolates the stronger integral lattice condition r exp(D)∈H^even(X,ℤ), yields an even **integer** P²/2 coordinate, and makes the c₃ parity a short consequence of consecutive factors (r−1)(r−2).

They establish the same restricted construction obstruction by materially different integrality inputs. Keeping both full proofs is defensible in this paper, especially because the topological input is stated and proved separately. They should not be counted as different-model or human checks. Both remain proofs about the indicated Chern ring, and neither limits arbitrary algebraic cycles.

There is no conflict with the K-class used in Theorem A: that class is an arbitrary integral virtual transform, not a virtual combination known to be generated by semihomogeneous bundles. The manuscript's virtual-semihomogeneous corollary correctly retains that distinction.

## 5. Source and exposure supplement after freeze

The parent expressly authorized reading the candidate manuscript and comparing it to the frozen record. I read the candidate in that exposed phase, first through an initial full-text tool output with a truncated middle and then through targeted complete windows. That first read was not separately hashed. The source was subsequently updated to include the second H proof; the complete targeted comparison was repeated against the stable SHA256 recorded at the head of this report.

The parent source worker supplied only the four Fulton primary-source image locators. I directly viewed every image below with the image tool. No source-worker proof analysis or sibling reconstruction was read.

| Printed page | Exact result checked | Source image SHA256 |
|---|---|---|
| 284 | Example 15.1.2(d): extension of Chern and character identities to virtual K-classes | `dcb32f6a49cfbf54b2056b91a4c64b6158e06f80943b35ded31a6606acb4f1a5` |
| 286 | Theorem 15.2: GRR; coherent/perfect K-class discussion on the same page | `4f48de4955dac7164440ae223ccda10dfdfdecbd538185e16e204848c386a8c7` |
| 291 | Example 15.2.8: relative GRR, and the abelian Euler-characteristic formula above it | `ef309e3d3a3564b3b91fd19b6bbce89656e3576997aba27bced75b7800837ba5` |
| 294 | Example 15.2.16(a): leading term of ch(O_V) | `06f8fe5e2e66f081678602feaf80ab8ed6f7a4a06dfd6ba349980222795dc79c` |

The exact local source-image files are `/tmp/VOL_III_A_MOTIVES_sources/jacobian/fulton_p284.webp`, `fulton_p286.webp`, `fulton_p291.webp` and `fulton_p294.webp`. Their public source URLs are respectively:

- <https://djvu.online/jpg2/P/l/4/Pl4avuZzLcI6I/298.webp>
- <https://djvu.online/jpg2/P/l/4/Pl4avuZzLcI6I/300.webp>
- <https://djvu.online/jpg2/P/l/4/Pl4avuZzLcI6I/305.webp>
- <https://djvu.online/jpg2/P/l/4/Pl4avuZzLcI6I/308.webp>

Before receiving these source locators, attempts to open guessed Edinburgh `fulton.pdf` and `mukai.pdf` URLs returned no content. They supplied no mathematical input.

## 6. Review boundary

This report verifies the targeted G extraction/Theorem A and both H proofs in the source version identified above. It is not an audit of every other theorem or historical claim in Paper06. No manuscript edit was made by this worker.

The parent separately requested a visual audit of rendered pages 14–26 and then paused that work for a new definitive render. No manuscript PDF page has been claimed visually inspected in this proof report; only the four primary-source Fulton images were viewed. The later visual audit, when performed, will receive its own exact source/PDF/image hashes and page observations.
