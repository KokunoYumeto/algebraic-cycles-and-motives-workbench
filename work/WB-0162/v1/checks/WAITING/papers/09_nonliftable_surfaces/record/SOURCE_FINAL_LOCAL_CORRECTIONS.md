# Paper 09: final bounded local-source corrections

Checker: `/root/cyclotomic_citations`, GPT-6 Astra Pro; exact inherited effort setting not exposed. This file supplements, and does not replace, the previously read source reports. It records only the nearest cited proofs and the additional torsor sources expressly requested for this paper. No manuscript has been edited. Source copies remain outside deliverables. Timestamp of this increment: 2026-12-07 03:46 UTC.

## A. Stronger general-ring correction of Achinger–Zdanowicz Proposition 3.5

The parent proposed the following strengthening of the local-ring repair in `SOURCE_LOCAL_PROOF_REPAIRS.md`, §1. The citation auditor independently accepts it.

**Correct statement.** Let A be a commutative ring, and let `rho:P²(F_p)→P²(A)` preserve collinear triples, where collinear means lying on a flat projective line (a projectivization of a locally direct rank-two summand). Suppose the images of `(1:0:0)`, `(0:1:0)`, `(0:0:1)`, `(1:1:1)` form a projective frame: a projective automorphism over A sends these four images to those four standard points. Then `p=0` in A.

**Complete extension of the earlier proof.** Normalize the frame by that automorphism. The intersection giving `(1:1:0)` is the intersection of `x=y` and `z=0`; it is the standard free rank-one summand. In every subsequent line used in the P_n/Q_n induction of the earlier report, the two known points have coordinate columns with a 2-by-2 minor equal to 1 or -1. Thus their span is a direct rank-two summand. Any flat line containing both columns equals that span: locally trivialize the line and write the two columns in its basis; their exterior product is primitive in the ambient module, which forces the local determinant to be a unit. This proves equality locally and therefore globally. The two line pairs have equations `x=nz, y=0` and `x=nz+y, y=z`. Each simultaneous kernel is the free rank-one summand with generator `(n,0,1)` or `(n+1,1,1)`. A projective section contained in that kernel is its unique projective point, a statement that can be checked on localizations of A. Consequently all steps of the induction are global, without a residue-field hypothesis or division by n. At n=p the two equal projective sections `(p:0:1)` and `(0:0:1)` agree on the affine chart z=1, forcing p=0. The previously checked local lifting formulation is a corollary because its four lifted frame columns have unit determinants after reduction.

## B. The exact rigidity and Frobenius scopes behind Achinger–Zdanowicz

The corrected Frobenius assertion is exactly the scope of BTLM Theorem 6 stated in `SOURCE_LOCAL_PROOF_REPAIRS.md`, §3: the listed maximal-parabolic cases, together with the simple type-A flag case excluding projective space. Achinger–Zdanowicz v1, p.2, explicitly imposes those alternatives before Theorem 2.1. The unqualified Proposition 2.2 on p.3 still has the product counterexample already recorded.

The separate rigidity assertion is valid for the projective homogeneous varieties under consideration; it is not restricted by the product counterexample. I have now acquired and personally read the **actual French facsimile** of all eight pages of M. Demazure, *Automorphismes et déformations des variétés de Borel*, Invent. Math. 39 (1977),179–186. Theorem 2, printed p.182/physical PDF p.5 (the archive PDF has a cover page), states `H^i(G/P,T_(G/P))=0` for i>0 in the source's arbitrary-field setting. The proof reduces to simple nonexceptional flag presentations and uses the root filtration in §§4–5, pp.182–185. Its all-characteristic proof has known corrections by **Friedrich Knop**, *Über die Automorphismengruppe von Fahnenvarietäten*, two-page author-uploaded note. I personally opened and read both pages of that primary note through the author's ResearchGate upload; the local PDF download was blocked. Knop corrects the short-root entry in G₂ and the exceptional-characteristic representation argument, and proves that Demazure's conclusion remains valid in every characteristic. These are existing corrections, not new discoveries in this audit. For simple type A the simply-laced part of Demazure's proof already supplies the needed vanishing without that exceptional-characteristic repair.

Demazure URL: https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0039/LOG_0014.pdf ; SHA-256 `e3c7ca6580251ecb83671a58d1a1557226fd740355bbf8cbcf4e08df608b8ba1`, 874,635 bytes, nine archive-PDF pages including cover. The title image verifies the correct article; an earlier guessed archive section was a different article and is excluded from all evidence and bibliography.

Knop primary upload: https://www.researchgate.net/profile/Friedrich-Knop/publication/238697565_Uber_die_Automorphismengruppe_von_Fahnenvarietaten/links/02e7e5262d8f48320d000000/Ueber-die-Automorphismengruppe-von-Fahnenvarietaeten.pdf . Web reading succeeded (two pages); local download returned HTTP403. The upload metadata says January1987, but no precise publication venue/date is inferred beyond that metadata. Known correction, both-page proof read, no local hash claimed.

## C. van Dobben de Bruyn: four further literal issues in arXiv v2

**Version boundary:** arXiv:1902.07885v2, 12 March2019; local SHA-256 `c94d84d7e15e2c573ca69f2f288e7c6d27c1417a99a8d20a095690fee19f988f`. The Duke journal version has not been downloaded and these findings are not attributed to uninspected journal bytes. The parent independently checked the polarization and matrix corrections below. All are external-source issues; the manuscript's invocation of Construction6.1/Theorem6.3 remains supported with these local repairs.

### C1. Lemma5.2, p.21: the other factors are indexed by j

In the `|I|=1` case, the fibre of the projection to the i-th factor is printed as `prod_(j≠i) C'_i`. The correct expression is

\[
\pi_i^{-1}(x'_i)=\prod_{j\ne i}C'_j
   \simeq\prod_{j\ne i}C_j=\pi_i^{-1}(x_i).
\]

The source has just reduced to `C'_j=C_j` for j≠i. The displayed isomorphism therefore follows directly by fixing the i-th coordinate and retaining the remaining coordinates. It also identifies the indicated intersections with the pullback divisor. As a countercheck on the literal expression, for r=3, i=1, `C'_1=P¹`, `C'_2=E` elliptic, `C'_3=P¹`, the actual fibre is `E×P¹`, with first Betti number2, whereas the printed product is `(P¹)²`, with first Betti number0. This is an index error, not a change to the normality argument. The p.21 image and text were inspected; the parent first identified this additional index.

### C2. Theorem4.1, p.17: Rosati involutions depend on the polarization

The source says that on a supersingular abelian variety the Rosati involution does not depend on the rational polarization, and therefore replaces the polarization by a product one. That assertion is false for products. Let `A=E²`, with E supersingular. In `End⁰(A)=M₂(End⁰(E))`, let `dagger_0` be the Rosati involution of the product polarization. The polarization with diagonal matrix `H=diag(1,2)` gives

\[
X^{\dagger_H}=H^{-1}X^{\dagger_0}H.
\]

Thus `e12^(dagger_0)=e21` but `e12^(dagger_H)=(1/2)e21`. Both polarizations exist: use the external product of a principal polarization on the first E and its square on the second.

**Complete repair of the reduction needed for generation.** The source first considers the rational affine space of the algebra and the Zariski-open locus of x for which words in x and its fixed Rosati adjoint span the algebra. This construction is valid for the actual polarization. Nonemptiness may be tested after extending scalars to `Qbar`; the rational points of affine space are Zariski dense, so a nonempty rational open has a rational point. On `M_(2g)(Qbar)`, write the product adjoint as `tau_0(X)=J^(-1)X^tJ`, with `J^t=-J`. If H represents any other polarization, then `tau_0(H)=H`, so

\[
\tau_H(X)=H^{-1}J^{-1}X^tJH=(JH)^{-1}X^t(JH),
\qquad (JH)^t=-JH.
\]

The matrix JH is nondegenerate. A symplectic basis over `Qbar` conjugates its alternating form to J. Hence **after `Qbar`**, the fixed actual involution is conjugate to the product symplectic involution. Generation by x and tau(x) is preserved by simultaneous algebra conjugation. The explicit witness for the product involution, repaired in C3 below, therefore proves nonemptiness for the actual polarization. Zariski density gives the rational witness required by Theorem4.1. No independence of involutions and no conjugacy over Q are asserted or needed. The p.17 image was personally viewed.

### C3. Theorem4.1, p.18: the sign of bab

Write n=2g, `x=sum_(i=1)^(n-1)e_(i,i+1)`, `a=x^(n-1)=e_(1,n)`, and use the source's own expression

\[
b=(x^\dagger)^{n-3}
  =-(e_{n-3,2}+e_{n,1}+e_{n-1,4}).
\]

Then `ab=-e11`, as printed, but

\[
bab=b(-e_{11})=+e_{n,1},
\]

not the printed negative. Use `rho=x+bab` for the asserted unsigned cyclic shift. It satisfies `rho(e_i)=e_(i-1)` for i>1, `rho(e1)=en`, and `rho^n=I`. The nonunital rational algebra generated by x and its adjoint contains `-ab=e11`, rho, and all positive powers of rho, including I. Therefore the elements `rho^i e11 rho^j` run through all matrix units as i,j range through residues modulo n (with exponent0 replaced by n if desired). They span `M_n(Qbar)`. This completes the explicit generation proof for every g>=2. Alternatively `x-bab` is an invertible signed cyclic shift and also suffices, but it is not the unsigned shift described in the source. The p.18 image was personally viewed.

### C4. Lemma3.12, p.16: the line bundle is on the product

The statement writes `L_K in Pic(C_(i,K))` and `L_0 in Pic(C_(i,0))`, although `E_i(L)` is defined for a line bundle on the product `X=prod C_i`. Correct these two domains to `Pic(X_K)` and `Pic(X_0)`. The proof itself decomposes this product line bundle into all single-factor and mixed Hom components using Lemma3.1, and all subsequent equations have exactly that meaning. This is a domain/subscript error; the corrected statement and its proof are unchanged. The source's characteristic-zero convention for “lifts” is supplied in the introduction, so the abbreviated wording of Proposition3.14 is not recorded as a separate mixed/equal-characteristic error.

## D. Florence–Izquierdo–Lucchini Arteche: precise repairs in the torsor comparison

**Inspected version:** arXiv:2206.14119v3, 6 March2023, *On composition of torsors*; SHA-256 `d25212b0e10f59d31ef059a8920ebdb9ddfb04a1ab2028ef91be0dd4c38c0892`. Primary URL https://arxiv.org/pdf/2206.14119v3 . Read the actual Theorem1.2/2.1 hypotheses, the proofs of Theorem2.1 and §3, and Theorem4.1/Proposition4.2 with proof. Images of pp.8 and12 were personally viewed. Paper09 cites this only to distinguish general composition problems from its one abelian-kernel torsor; it does not import either erroneous sentence below.

### D1. Proposition4.2, p.12: a filtration, not a split p-torsion group

The proof asserts that an arbitrary abelian variety satisfies `H[p] ≅ (Z/p)^a × mu_p^b × alpha_p^c`. This is false. For a supersingular elliptic curve E over an algebraically closed field, E[p] is local-local of order p² and has tangent-space dimension1. The asserted decomposition would have a=b=0 and c=2, whereas `alpha_p²` has tangent dimension2. Thus it cannot be E[p].

**Correct input.** A finite commutative p-primary group scheme over an algebraically closed field has a finite filtration whose simple quotients are `Z/p`, `mu_p`, or `alpha_p`. It need not be their direct product. Applying that filtration, rather than a nonexistent splitting, proves the proposition as follows.

First suppose K algebraically closed. The variety Y is smooth proper and connected because X is and G is an abelian variety torsor. The abstract group `G(K)` is divisible: multiplication by every positive integer is a surjective isogeny on G and hence surjective on K-points. Its action on `H¹(Y,Z/p)` and `H¹_fppf(Y,mu_p)` is trivial because these groups are finite and a divisible abelian group has no nontrivial homomorphism to a finite group. For the second group use Kummer theory, `H⁰(Y,O_Y)=K`, and the finite set of K-points of the p-torsion Picard group scheme. For `alpha_p`, the additive Frobenius sequence embeds `H¹_fppf(Y,alpha_p)` in the finite-dimensional vector space `H¹(Y,O_Y)`. The natural action on that vector space is an algebraic representation `G→GL(H¹(Y,O_Y))`, and any homomorphism from a proper connected algebraic group to an affine algebraic group is trivial. Hence the action on the alpha_p cohomology is also trivial.

Now consider a short exact sequence `0→D'→D→D''→0` of finite commutative p-primary group schemes in the filtration. Cohomology is equivariant. If the actions on the H¹ groups of D' and D'' are trivial, put

\[
K_1=\operatorname{im}(H^1(Y,D')\to H^1(Y,D)),
\qquad
I=\operatorname{im}(H^1(Y,D)\to H^1(Y,D'')).
\]

Both actions on K_1 and I are trivial. For an automorphism acting trivially on these two terms, the difference from the identity is a well-defined homomorphism `I→K_1`; composition of such automorphisms adds these homomorphisms. Thus the remaining G(K)-action is a group homomorphism into `Hom(I,K_1)`. This group has bounded p-power exponent, since D has bounded exponent. Every homomorphism from a divisible group to a bounded-exponent group is zero: write an element of the source as that exponent times another element. It follows by induction on the filtration that G(K) acts trivially on `H¹(Y,D)` for every such D, in particular on `H¹(Y,H[p^n])`. The Kummer exact sequence for the abelian variety H makes `H¹(Y,H)[p^n]` an equivariant quotient, so its action is trivial as well. Together with the source's prime-to-p argument and its torsion result this proves the required invariance.

For the source's separably closed K formulation, pass first to its algebraic closure, a purely inseparable extension. The invariance descends: two H-torsors over the proper smooth Y that become isomorphic after that extension were already isomorphic over K. Indeed their isomorphism functor, when nonempty after base extension, is a torsor under the smooth group functor `T↦Hom(Y_T,H_T)`. Choosing a K-point of Y (which exists over a separably closed field for a nonempty smooth variety), the Albanese property identifies this functor with the product of H and the étale, locally constant Hom functor `Hom(Alb_Y,H)`. The torsor is consequently smooth over K; if geometrically nonempty it has a point over the separably closed K. Applying this to a torsor and its translate by any `g in G(K)` proves the stated invariance before base extension. This also explains precisely the smooth/proper descent implicit in the source's initial reduction to an algebraically closed field. The composition theorem's existing representability and descent argument can then be applied with its original hypotheses.

### D2. Proposition2.6 proof, p.8: reductive outer automorphisms are not always finite

The sentence asserting finiteness of `Out(H)` for a reductive H is false, for instance for `H=G_m²`, where inner automorphisms are trivial and `Out(H)=GL₂(Z)`. The required weaker statement is that it has no nontrivial infinitely divisible element. For a connected reductive group, outer automorphisms act faithfully on its based root datum, whose underlying character lattice is a finite-rank free abelian group. Thus `Out(H)` embeds in some `GL_N(Z)`. This group is residually finite via reduction modulo positive integers. If an element has an r-th root for every r, its image in each finite quotient is the identity by taking r divisible by the order of that quotient. Residual finiteness then forces the original element to be the identity. This proves exactly the property used by the source's divisible-group argument. The counterexample only rejects the unnecessary finiteness sentence; it does not reject the ensuing invariance theorem. No assertion about a stronger disconnected-group classification is made here.

## E. Two further literal corrections in the actually cited Milne notes

### E1. Abelian Varieties v2.00, printed p.56/physical PDF p.62

SHA-256 `f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef`. At the end of the proof of Theorem12.1, the target of the integral exterior-power map is printed as `H¹(A,Z_ell)`. The correct target is **`H^r(A,Z_ell)`**:

\[
\bigwedge^r H^1(A,\mathbf Z_\ell)\longrightarrow H^r(A,\mathbf Z_\ell).
\]

The cup product has this degree. The preceding proof gives torsion-freeness and rank `binom(2g,r)` for that target; rationalization gives injectivity and reduction modulo ell gives surjectivity (the finite cokernel vanishes by Nakayama). This is a target-degree typo; the theorem statement is correct. The manuscript's separate extension-of-rational-maps locator must be I Theorem3.2, rather than I Theorem3.1, as already reported.

### E2. Lectures on Étale Cohomology v2.21, p.131, proof of Theorem21.3, Step2

SHA-256 `ac4f122f371d38a44c58c296b7dbf88081d89d2de2334070bff3606771c01077`. A morphism `Y→Y'` over X corresponds to its graph in `Y×_X Y'`, with projection an isomorphism **onto Y**, not onto the printed X. If Y is disconnected, the graph is a **union of connected components**, rather than a single connected component. For example, take `Y=X disjoint-union X` and `Y'=X`; the unique X-morphism has a disconnected graph and its projection has target Y. Correcting both clauses gives the standard proof: graphs of morphisms to a finite étale scheme are open and closed in the product; their projections are isomorphisms onto Y, and these properties are preserved and reflected by analytification and the comparison of connected components established earlier. One can equivalently treat each connected component of Y separately. This establishes full faithfulness without the printed target/component slips.

The prime-to-residue-characteristic coefficient restriction already required for Theorem20.5 is also needed in Remark21.10, p.134. The same supersingular elliptic-curve counterexample recorded earlier excludes constant Z/p coefficients. The current paper explicitly uses ell different from p, so its comparison remains within the corrected scope.

## F. BMM interpretation and locator addendum

For the correction to Proposition13.4 in `SOURCE_LOCAL_PROOF_REPAIRS.md`, add **printed p.76** to the local lower-bound locator: the source explicitly states there that `A_(b×q,a×q)` is not in the local theta image for `dim W<a+b`, with credit to Paul. The parent independently read this sentence. The correction `n=m-2s0+1<=a+b`, together with that lower bound, gives equality.

Equation(13.2), p.101, has paired characters while(13.3) has the m-dimensional standard/base-change parameter. I do **not** register an additional mathematical-error finding merely from counting the paired terms: the preceding parameter takes values in a unitary L-group and the pairs can encode the conjugate-paired W_R description. The source leaves that change of interpretation implicit. The argument actually needed here uses the m-dimensional restriction/base-change expression(13.3), which follows directly from the displayed block-diagonal restriction to C× immediately above. This interpretive limit is explicit; no unproved assertion that(13.2) is false is included in the findings register.

