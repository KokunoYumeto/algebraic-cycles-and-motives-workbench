# Paper01 C–E: comparison after the frozen independent reconstruction

**Date:** 6 December 2026. **Status:** completed; no substantive gap found in C, D, or E in the compared manuscript. No manuscript edit was made.

## 1. Independence boundary and files

The independent reconstruction was frozen before manuscript exposure:

- File: `/workspace/scratch/26bba572f9b0/audit_work/records/p01_cde_fresh_independent.md`.
- SHA-256: `94a212ed2e39601721f5253cc5dc18fb44fd1fd084ae8d4d6e359d9a518c87fd`.
- Extent: 6,914 words, reconstructing all assertions C, D, and E, including the arbitrary-base reverse implications and full localized groups.

Only after that freeze did the parent authorize comparison with

`/workspace/scratch/26bba572f9b0/audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex`.

The manuscript hash when this comparison was finalized was `f52bdc41d3333061841add20cc99dd8f7c83a58bf04504fd79c240bad052217c`. Detailed reading was confined to the C/D/E proof blocks and their dependencies: elementary cohomological controls; the Kummer splitting; arithmetic unit cups; descent of the full localized Brauer quotient; and the universal equivalences/torsor lattice. An initial broad locator search also emitted titles and short nearby snippets from other sections. No independent-proof status or review result is claimed here for those other sections.

The frozen file was not modified; its hash was checked again after comparison. This second record is manuscript-exposed. It must not be presented as an additional independent reconstruction.

## 2. Result of the comparison

The manuscript proves the same conclusions by arguments that agree in some places and differ substantially at the principal independence bottlenecks.

| Component | Frozen reconstruction | Manuscript | Assessment |
|---|---|---|---|
| Section lattice and rational completion | Generic-point restriction on a reduced base; Lang–Néron; nilpotent p-primary errors | Restriction to finitely many smooth locally closed pieces; Lang–Néron; nilpotent p-primary errors | Both valid. Dense generic-point detection and the finite stratification are two ways to establish the required section injection. Neither requires injectivity on H¹ itself. |
| Smooth-base Kummer splitting | Reconstruct the smooth divisor retraction from Kahn, alterations, and boundary weights; extract the `[m]^*` eigenvalue m on the dual abelian scheme | Invoke Ertl–Keller–Qin, Proposition 2.6, then use the same multiplication-eigenspace extraction | The key extraction is the same. The manuscript correctly attributes the already known divisor splitting. |
| Uniform smooth Brauer quotient | Katz–Lang on boundary characters; one integral intersection matrix; Smith normal form | Qin's one-prime-to-all-primes geometric theorem; Hochschild–Serre arithmetic unit calculation; integral Gysin trace for alterations | Genuinely different simultaneous-prime arguments. The manuscript's cited hypotheses were checked below. |
| Full localized H² on arbitrary bases | Dimension induction; a uniform thick exceptional divisor controls relative Picard; normal finite norm; conductor and open Mayer–Vietoris | Perfection; Bhatt–Scholze v-descent for line bundles; étale-to-v injection in degree 2; first two Čech overlaps; uniform unit equalizer | Genuinely different routes through the main all-base bottleneck. Both retain the full H²(G_m), not just its torsion. |
| Full localized H¹ of an abelian scheme | Zero-section derived splitting; relative NS embeds in Hom; global NS kernel finitely generated | Zero-section normalization; inversion provides `P→A` with composite `[2]`; finite coefficients control the 2-kernel | Genuinely different control of the kernel of H¹(A)→H¹(P). The manuscript's inversion argument is sharper. Neither inverts 2 when p≠2. |
| Surface converse | A smooth pencil with a section after finite extension | Same pencil construction | Valid; no Lefschetz condition on singular fibres is needed. |
| Jacobian comparison in the converse | Whole relative Brauer comparison only over regular opens of P¹ | Prime-to-p comparison on arbitrary bases, using relative Kummer and torsion-freeness of H¹(S,Z) | The manuscript uses a stronger but valid auxiliary statement. It does not falsely set H¹(S,Z)=0 on a singular base. |

No correction to the theorem statements is indicated by this comparison. The following sections explain the checks most relevant to that verdict.

## 3. C: comparison and source verification

The manuscript's `lem-brauer-sections-reduced` proves finite generation of the geometric section group modulo torsion by a finite collection of smooth pieces. Equality of sections is detected after their jointly surjective pullback because the base is reduced and the target separated. If restrictions are torsion, one common integer kills their finitely many restrictions, hence kills the original section. This justifies the injection modulo torsion as well.

Finite l-torsion makes the l-primary part a finite-cotype group, a finite group plus finitely many copies of Q_l/Z_l. Its rationalized completion vanishes. The free finite-rank quotient lifts abstractly, establishing the *natural* rational-completion comparison without claiming that the chosen abstract splitting is canonical. Nilpotent reduction contributes bounded p-primary kernels and cokernels on H⁰ and H¹, so it leaves the l-primary comparison unchanged for l≠p.

The multiplication-eigenspace proof in `lem-brauer-smooth-kummer-splitting` agrees with the independent reconstruction. The scalars `1,a,a²` in total degree 2 are distinct over every Q_l. Leray differentials commute with `[a]^*`, so different fibre degrees force them to vanish. The manuscript explicitly checks compatibility of the Poincaré line bundle with the Kummer cocycle; it does not merely compare dimensions. Its `e_1 r e_1` construction does not require the divisor retraction r to commute with `[a]^*`.

I opened Ertl–Keller–Qin's primary [arXiv:2012.01337v4](https://arxiv.org/pdf/2012.01337v4). **Proposition 2.6, author p. 14**, is exactly the split geometric Picard/Kummer sequence for a smooth geometrically connected variety over a finite field, at every l≠p. Their **notation on p. 7** defines a variety to be separated and finite type, without a quasi-projectivity restriction. Thus it applies to the smooth separated total space of the dual abelian scheme. Handling finitely many components by finite extension and averaging is legitimate.

The passage to arbitrary bases uses only injection of the section subspace into the one on the smooth pieces. It does not use a cohomological restriction injection, which could be unavailable. The Weil exclusion of eigenvalue 1 on global Tate-module sections kills the degree-zero Hochschild–Serre coinvariants. The resulting rational comparison is natural and induces the displayed restriction map on rational Tate modules. Finite cotype then gives finite integral kernel and cokernel, not merely equality of coranks. This closes all parts of C, including l=2 and the absence of a Tate or complementary-semisimplicity assumption.

## 4. D: the manuscript's simultaneous-prime smooth argument

### 4.1. Exact primary hypotheses

I opened Qin's primary [arXiv:2012.01681v2](https://arxiv.org/pdf/2012.01681). **Theorem 5.2, author p. 14**, applies to a smooth geometrically connected variety over a finite field, with no properness requirement. It says that finiteness of the geometric Galois-invariant Brauer group at one l≠p implies finiteness of its entire prime-to-p part. The manuscript uses it on precisely such a smooth open. This is stronger than a sequence of separate l-primary conclusions, and the proof is not relying on the latter in place of it.

The Ertl–Keller–Qin smooth-open comparison also applies with the stated smoothness and finite-field hypotheses. Kahn's surface reduction is explicitly used as a deep theorem, with the corrected de Jong–Morrow route; the manuscript does not assert the invalid reduced-divisor Picard weak-Lefschetz shortcut.

### 4.2. Arithmetic units in Hochschild–Serre

For `U⊂Y` with Y smooth projective, the group of geometric units fits into `0→k_bar^×→E→N→0`, where N is a finite-rank lattice with finite Galois action. Hilbert 90 lifts N^G to E^G. The higher cohomology of k_bar^× vanishes in the degrees used, and the rational lattice has no positive cohomology by averaging continuous cochains through finite quotients. Thus

`H²(G,E)=H²(G,N)=H¹(G,N⊗Q/Z)=(N⊗Q/Z)_G`.

The map N^G→N_G is rationally onto and has finite cokernel. Tensoring that finite cokernel with D kills it. Hence E^G⊗D generates the prime-to-p part of this arithmetic filtration term. The manuscript's cyclic two-cocycle calculation identifies its image with the actual arithmetic unit cups, with the fixed character/cup convention.

The other filtration term is finite: the boundary removes a finitely generated subgroup from Pic(Y_bar); its intersection with Pic⁰(Y_bar) is finite. Lang and finite-field cohomological dimension handle that Pic⁰ quotient, and the finite-action lattice/finite group quotient has finite H¹. These arguments control the finite remainder after removing C_U; they do not assume the arithmetic kernel itself is finite.

### 4.3. Alteration degrees, including primes dividing them

I opened Riou's primary [Exposé XVI](https://www.numdam.org/item/AST_2014__363-364__301_0.pdf). **Proposition 2.5.13 and Remark 2.5.14, p. 323**, identify the proper Gysin map with the flat trace on the finite-flat locus. **Corollary 3.1.2, p. 323**, applies to finite-type morphisms between regular schemes admitting ample invertible sheaves, with the coefficient integer invertible on them. Those hypotheses hold for the two smooth quasi-projective schemes in the manuscript.

The degree identity is integral modulo n: the composition on the constant coefficient object is a global scalar on the connected target, and on the dense finite-flat locus it is the generic degree d. No assumption `gcd(d,n)=1` occurs. Passing to the Brauer group is justified by generic-point injectivity: the trace of a Kummer class of a line bundle is generically trivial and hence Brauer-trivial on the regular target. The field norm of an upstairs unit is a global downstairs unit by properness and normality, so the trace preserves the arithmetic-unit subgroup.

The resulting quotient is killed by one degree multiple. Divisibility of C then lifts every bounded-order quotient class to the finite n-torsion of the original Brauer group. This handles all degree-dividing primes without inverting them.

The independent reconstruction bypassed this trace route by its boundary-character proof and a finite normal norm in a dimension induction. The two arguments are therefore not merely rewritings of the same unchecked step.

## 5. D: the manuscript's full-cohomology descent is sound

### 5.1. What Bhatt–Scholze actually supplies

I reopened the primary [Bhatt–Scholze author PDF](https://people.mpim-bonn.mpg.de/scholze/Witt.pdf). **Theorem 4.1(ii), printed p. 15**, says that the vector-bundle groupoid on W_n(X), for perfect X, is a v-stack. At n=1 this is effective v-descent for ordinary vector bundles; rank is checked on points, so it restricts to line bundles. **Proposition 4.5, pp. 15–16**, relates the perfect-scheme v-sheaf formulation to composition with perfection.

Thus a v-torsor under G_m gives an actual line bundle, and conversely every line bundle is already Zariski locally trivial. This proves `H¹_v(U_perf,G_m)=Pic(U_perf)` and the v-sheaf condition on G_m. The manuscript uses these degree-zero and degree-one statements; it does **not** silently promote them to equality of H² in the two topologies.

### 5.2. Why the degree-two injection is enough

Let ε be the change-of-topology morphism from the v-site of perfect qcqs schemes over U_perf to its small étale site. The preceding descent gives `ε_*G_m=G_m`. The first higher direct image is the étale sheafification of `V↦Pic(V)` and is zero, since line bundles are locally trivial. The low-degree comparison sequence therefore injects

`H²_et(U_perf,G_m)→H²_v(U_perf,G_m)`.

Only this injection is used. It is valid for full G_m cohomology, including nontorsion classes. Perfection and filtered-colimit cohomology identify the left side with `H²_et(U,G_m)⊗Z[1/p]`, since the successive Frobenius coefficient maps on G_m are pth powers.

### 5.3. The Čech restriction kernel

For the perfected v-cover, the degree-two restriction kernel is the F¹ step in the first-quadrant Čech-to-cohomology spectral sequence. Its graded pieces E∞^{1,1} and E∞^{2,0} are subquotients of

`Pic(T_1)⊗R`, and `U(T_2)⊗R`.

Jaffe's theorem and unit finite generation make these R-modules finitely generated. R is noetherian, so subquotients and their extension are finitely generated. By the natural étale-to-v injections the étale restriction kernel embeds into this v-kernel. This proves the manuscript's full localized restriction-kernel lemma.

This filtration does not need control of every higher Čech term or a full cohomology-descent theorem for G_m. The first two overlaps suffice in total degree 2. All their original schemes are finite type, so Jaffe applies even when the base is nonseparated.

### 5.4. The overlap condition for cup classes

The perfected unit sheaf has an exact equalizer. On finite free unit lattices this gives middle exactness after tensoring with Q. Clearing denominators and Smith normal form give a single finite middle homology group after tensoring with D.

For `a∈B_S`, choose u with `Nq^*a=c_T(u)`, where one N annihilates the finite smooth quotient. The difference of u's pullbacks lies in the single finite cup kernel on T_1. One fixed M kills it; one fixed L from the unit-equalizer error descends LMu. Thus `LMNa-c_S(v)` lies in the finitely generated restriction kernel. All constants are independent of a and of its prime support.

The image of `B_S/C_S→B_T/q^*C_S` is therefore bounded exponent. Since q*C_S is divisible, its bounded-order classes lift to bounded-order elements of B_T, which are finite by Kummer. The kernel is a quotient of the restriction kernel. This is a valid proof of finite generation of the **whole** quotient on arbitrary finite-type schemes, inverting only p.

## 6. Requested checks on the independent alternative

The parent asked for three specific source checks after reading the frozen §§5–6. All were confirmed.

1. **Every integral projective birational morphism over the normal affine base is the required blowup.** EGA III_1 **2.3.5** gives a coherent fractional ideal without assuming that the source is itself a preselected blowup. Corollary **2.3.6** replaces it with an ordinary ideal when the base admits an ample line bundle; an affine base does. These exact statements were read in the supplied EGA text before freezing. This is not a claim that every proper birational morphism is automatically projective: the chosen good alteration is quasi-projective and proper over an affine base, so projective, and the Stein factor map inherits projectivity.

2. **The strict-local formula has the required scope.** [Stacks Project, Theorem 59.53.1](https://stacks.math.columbia.edu/tag/03Q7) computes stalks of higher direct images for a qcqs morphism and an arbitrary abelian étale sheaf. For G_m, finite-presentation descent of line bundles identifies the étale-neighbourhood limit with Pic(Y_R). This is a strict-henselization formula, not a proper-base-change-to-the-closed-fibre assertion for nontorsion coefficients. The frozen proof uses Pic(Y_R) and Pic(E_{N,R}), exactly the right objects.

3. **Finite pushforward is exact for full G_m.** [Stacks Project, Proposition 59.55.2](https://stacks.math.columbia.edu/tag/03QN) states `R^qg_*F=0` for every abelian étale sheaf F and q>0 when g is finite. Its proof decomposes a finite scheme over a strict henselization into finitely many strictly henselian local schemes; global sections on each is the exact closed-stalk functor, by Lemma 59.55.1. There is no torsion-coefficient restriction. The independent norm and conductor arguments therefore apply to the entire H²(G_m).

The parent reported an independent line-by-line reading of the frozen uniform-N, compatible-trivialization, H⁰ evaluation, and faithful-flat descent argument, with no gap found. That report is a subsequent check, distinct from this agent's independent reconstruction and from the manuscript comparison.

## 7. E: why the manuscript controls the entire torsor module

The zero section splits the base contribution in full G_m cohomology. The manuscript's spectral-sequence normalization lemma is equivalent to the derived truncation argument in the frozen proof. The section annihilates differentials into the b=0 row, and `E∞^{1,1}=H¹(S,P)`. Subtracting the pullback of a class's restriction to the section gives a unique normalized lift; an n-torsion class has an n-torsion normalized lift. This is stronger than a statement about rational Tate modules.

For `P=Pic_{A^∨/S}`, the manuscript defines `d(L)=L⊗([-1]^*L)^{-1}`. Inversion is trivial on the relative NS quotient and acts as −1 on Pic⁰; hence d lands in A and `d∘i=[2]`. One can check the landing without any hidden reducedness assumption using the relative homomorphism `φ_L`: the identity `φ_{[-1]^*L}=φ_L` makes φ_{d(L)} zero, and the arbitrary-base kernel of φ is Pic⁰. This agrees with Poonen–Rains, §3.1, equation (13), already opened during the independent reconstruction.

Consequently `ker(H¹(S,A)→H¹(S,P))` is killed by 2. If p≠2 it is finite by finite coefficients; if p=2 it disappears after the permitted localization. The image is a submodule of the finitely generated full relative Brauer quotient. This proves finite generation of the whole localized H¹, and the torsion/localization lemma gives the finite torsion subgroup and finite free quotient. No assertion that singular-base torsors are all torsion is present.

The frozen proof instead used the finite generation of global relative NS, via injection into the generic Hom lattices. It did not use this inversion retraction. The stronger two-torsion control in the manuscript is valid, including at the prime 2 without a global polarization.

For the converse, the manuscript's sectioned-curve lemma avoids asserting `H¹(S,Z)=0` on a singular base. It proves only torsion-freeness by surjectivity of `H⁰(S,Z)→H⁰(S,Z/n)`, and relative Kummer shows that `R²f_*G_m` has no prime-to-p torsion. This is enough for the normalized prime-to-p comparison and the pencil converse. The independent proof used regular U and the classical curve vanishing only there; both proofs establish the needed implication.

## 8. Final disposition

**Completed comparison: pass for C, D, and E as stated.** No outstanding mathematical gap or necessary manuscript change was found. The strongest prior-exposure boundary is closed by the frozen independent proof of the arbitrary-base reverse implications, with a different descent construction from the manuscript's. The subsequent comparison also verifies the actual v-descent construction from its primary input, rather than treating the independent alternative as a substitute for checking the written proof.

This verdict has its stated scope: these three main statements and their examined dependencies. It is not a review of every later theorem, a claim of human verification, or a new proof of the deep external surface-reduction and finiteness theorems.

The frozen independent file remains immutable at SHA-256 `94a212ed2e39601721f5253cc5dc18fb44fd1fd084ae8d4d6e359d9a518c87fd`.
