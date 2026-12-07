# Paper09: protected statement-only proof of nonconical smooth-surface density

**Checker:** /root/recover_archive. **Model:** GPT-6 Astra Pro. **Effort:** inherited setting; its exact value is not exposed by the runtime. **Date:** 7 December 2026 UTC. The exact freeze time, byte count and hash are recorded in SMOOTH_DENSITY_STATEMENT_ONLY_FREEZE.json.

## 0. Statement, exposure boundary and verdict

The parent supplied the following statement only:

> Let \(A\) be an abelian variety of dimension \(g\ge3\) over an algebraically closed field \(k\) of characteristic \(p>0\). Fix \(\ell\ne p\), let \(F=\overline{\mathbf Q}_\ell\), and let \(M\) be the \(F\)-linear span of algebraic surface classes in \(H^{2g-4}(A,F(g-2))\). The actual classes of smooth connected embedded surfaces \(S\subset A\) for which \(\operatorname{Pic}^0(A)\to\operatorname{Pic}^0(S)\) is an isomorphism of the entire group schemes are Zariski dense in \(M\). Consequently every nonempty Zariski-open subset of \(M\), without a conicality hypothesis, contains such a surface class. When \(k=\overline{\mathbf F}_p\), a surface may be chosen to descend to a finite field.

Before freezing this report, I read no paper09 draft, original proof, notes, supplied program, root proof report, or other worker's proof. My prior paper09 inputs were the Newton statement packet, SHA-256 33f3bd8cf2f0f2aff44dbf1a21cdb4d6e52d91a50a5776bfd109b9cdc5b7c7a3, and the separately supplied statement of Proposition 16. My own Newton report was already frozen at 03:21:26.200418 UTC, SHA-256 b3a23b969a2e3f3e17479223ebc64ce1c983bf52be16fa4a4b4d00588ff8d854; its smooth-realization argument had been derived before this additional density request. The present proof extends that independently formed construction by a polynomial constant-term argument. This is independence from the manuscript and other workers, not independence from my own earlier proof.

Only standard-input searches restricted to the primary Stacks Project domain were performed for this added task. No rstation/workbench domain, manuscript-indexing snippet, or another worker's explanatory material was queried or read. The query strings and actual source locators are recorded below.

**Verdict: the complete statement is proved, including arbitrary nonconical open sets, all positive characteristics, the whole Picard group scheme, and finite-field descent.** No conjectural Tate or Hodge input is used. The result is stronger than density of rays or an assertion only about homogeneous equations.

## 1. Reduction to a polynomial family for each integral algebraic class

Put \(r=g-2\). Thus \(r\ge1\). Fix an ample line bundle \(H\) on \(A\), and write \(h=c_1(H)\). Write
\[
 \Gamma=\operatorname{im}\bigl(\mathrm{CH}^r(A)\longrightarrow
 H^{2r}(A,F(r))\bigr).
\]
Here \(\mathrm{CH}^r(A)\) has integral coefficients, and its elements may be signed integral sums of integral surfaces. By definition \(M=F\Gamma\).

I prove the following stronger construction for every \(\gamma\in\Gamma\). There is an integer \(N\ge r\), depending on the chosen cycle representing \(\gamma\), such that for every sufficiently large integer \(m\) there is a smooth connected embedded surface \(S_m\subset A\), with the whole Picard group scheme preserved, satisfying
\[
 [S_m]=c_r\gamma+\binom Nr m^r h^r,\qquad
 c_r=(-1)^{r-1}(r-1)! .                                      \tag{1.1}
\]
The scalar \(c_r\) depends only on \(g\), is independent of \(\gamma,N,m\), and is nonzero in the characteristic-zero coefficient field \(F\).

Once (1.1) is established, let \(f\) be any polynomial function on the finite-dimensional affine space \(M\) that vanishes on all the smooth Picard-preserving surface classes. For fixed \(\gamma\), the polynomial in one variable
\[
 T\longmapsto
 f\!\left(c_r\gamma+\binom Nr T^r h^r\right)                    \tag{1.2}
\]
vanishes at every sufficiently large positive integer \(m\), viewed as an element of \(F\). These are infinitely many distinct elements of \(F\), even though the variety is defined in characteristic \(p\). Hence (1.2) is identically zero. Evaluating at \(T=0\) gives
\[
 f(c_r\gamma)=0\quad\text{for every }\gamma\in\Gamma.             \tag{1.3}
\]

Choose \(\gamma_1,\ldots,\gamma_d\in\Gamma\) that form an \(F\)-basis of \(M\). The set
\[
 \left\{c_r\sum_{i=1}^{d}a_i\gamma_i:\ (a_1,\ldots,a_d)
          \in\mathbf Z^d\right\}
\]
is Zariski dense in \(M\). Indeed, a polynomial over a characteristic-zero field vanishing on \(\mathbf Z^d\) is zero, by induction on \(d\) using the infinitely many roots of each one-variable specialization. Equation (1.3) therefore implies \(f=0\). This proves the claimed density.

The argument evaluates a polynomial at \(T=0\); it does **not** claim that the formal constant term is itself the class of an effective or smooth surface. It requires no homogeneity of \(f\), and it does not identify a projective cone with its affine space.

## 2. A vector bundle encoding an arbitrary signed surface cycle

Choose an integral cycle
\[
 z=\sum_i a_i[Z_i]\in Z^r(A),\qquad \operatorname{cl}(z)=\gamma,
\]
where each \(Z_i\) is an integral closed surface and \(a_i\in\mathbf Z\). Since \(A\) is regular and projective, each coherent sheaf \(\mathcal O_{Z_i}\) has a class in the Grothendieck group of vector bundles. Set
\[
 x=\sum_i a_i[\mathcal O_{Z_i}]\in K_0(A).
\]
Its rank is zero. The support-filtration property of the Chern character gives
\[
 \operatorname{ch}_j(x)=0\ (0\le j<r),\qquad
 \operatorname{ch}_r(x)=z
 \quad\text{in }\mathrm{CH}^r(A)_{\mathbf Q}.                   \tag{2.1}
\]
This holds for singular \(Z_i\) as well: the coherent-sheaf Chern character is supported in codimension at least \(r\), and its leading term is the generic length-one fundamental cycle. A source for this precise leading-term statement, with proof, is Stacks Project, Proposition 42.57.1, tag 0FEV. The passage from coherent-sheaf classes to vector bundles on regular projective \(A\) is covered by Lemmas 36.38.4–36.38.5, tag 0FDE.

Represent \(x=[E]-[G]\) with vector bundles \(E,G\); their ranks are equal. Choose an ample line bundle \(L\) sufficiently positive that \(G^\vee\otimes L\) is generated by finitely many global sections. Dualizing a generating surjection gives
\[
 0\longrightarrow G\otimes L^{-1}
   \longrightarrow\mathcal O_A^{N}
   \longrightarrow C\longrightarrow0,                         \tag{2.2}
\]
where \(C\) is locally free: the original surjection onto a vector bundle splits locally, as does its dual inclusion. Let
\[
 E_0=(E\otimes L^{-1})\oplus C.
\]
It has rank \(N\), and
\[
 [E_0]-[\mathcal O_A^N]=x\otimes L^{-1}.                        \tag{2.3}
\]
If necessary, add trivial summands to \(E_0\) and to the displayed trivial bundle, so that \(N\ge r\).

Tensoring \(x\) by a line bundle multiplies its Chern character by an exponential and leaves the first nonzero term (2.1) unchanged. Thus
\[
 \operatorname{ch}_j(E_0)=0\ (1\le j<r),\qquad
 \operatorname{ch}_r(E_0)=z.
\]
Newton's identities between Chern classes and the Chern character yield
\[
 c_j(E_0)=0\ (1\le j<r),\qquad
 c_r(E_0)=(-1)^{r-1}(r-1)!\,z
 \quad\text{in }\mathrm{CH}^r(A)_{\mathbf Q}.                   \tag{2.4}
\]
For \(r=1\), this simply says \(c_1(E_0)=z\); the range of lower vanishings is empty.

Put \(E_m=E_0\otimes H^{\otimes m}\). The splitting principle gives
\[
 c_r(E_m)=
 \sum_{j=0}^{r}\binom{N-j}{r-j}
       (mh)^{r-j}c_j(E_0)
 =c_r z+\binom Nr m^r h^r.                                    \tag{2.5}
\]
Equations (2.4)–(2.5) are rational Chow identities and hence identities in the stated \(F\)-cohomology. There is no reduction of \(m\), the factorial, or the binomial coefficient modulo \(p\) in these cohomological formulas.

## 3. Smooth embedded degeneracy surfaces in every characteristic

Set
\[
 s=N-r+1=N-g+3\ge1.
\]
For each sufficiently large \(m\), consider a general map of vector bundles
\[
 \varphi_m:\mathcal O_A^s\longrightarrow E_m.                    \tag{3.1}
\]
I give the smoothness and embeddedness argument explicitly, to avoid using a characteristic-zero generic-smoothness shortcut.

### 3.1. Uniform generation of first jets

For every vector bundle \(B\) on a projective smooth variety and every ample \(H\), the bundles \(B\otimes H^m\) are generated by global first jets for all sufficiently large \(m\). Here is a direct proof. On \(A\times A\), use the square of the ideal of the diagonal and project to the second factor. Relative Serre vanishing, applied to the first-factor ample twist, makes the first higher direct image of
\[
 \operatorname{pr}_1^*(B\otimes H^m)\otimes I_\Delta^2
\]
vanish for all sufficiently large \(m\). The diagonal first-neighborhood quotient is finite locally free over the second factor because \(A\) is smooth. The kernel is flat over that factor, as follows from the flatness of the ambient vector bundle and the finite locally free quotient. Cohomology and base change, or the derived proper base-change theorem for this flat family, then makes
\[
 H^0(A,B\otimes H^m)\longrightarrow
 (B\otimes H^m)_a/
       \mathfrak m_a^2(B\otimes H^m)_a
\]
surjective for every closed point \(a\), with one common lower bound on \(m\). This also implies global generation.

Let
\[
 X=A\times\mathbf P^{s-1},\qquad
 B_m=\operatorname{pr}_A^*E_m\otimes
              \operatorname{pr}_{\mathbf P}^*\mathcal O(1).
\]
The space \(H^0(X,B_m)\) is exactly the space of maps (3.1). Sections of \(\mathcal O(1)\) span values and all first derivatives at every point of projective space. Tensoring these with the first-jet-spanning sections of \(E_m\) proves that \(B_m\) spans first jets on \(X\).

### 3.2. The zero scheme is smooth of dimension two

The rank of \(B_m\) is \(N\), while
\[
 \dim X=g+s-1=N+2.
\]
At a fixed \(x\in X\), first-jet surjectivity makes the conditions
\[
 \sigma(x)=0,\qquad
 \operatorname{rank}(d\sigma_x)<N
\]
a subset of section space of codimension at least
\[
 N+\bigl((N+2)-N+1\bigr)=N+3.
\]
The second term is the elementary determinantal codimension for nonsurjective maps from an \((N+2)\)-dimensional space to an \(N\)-dimensional space. Allowing \(x\) to vary adds at most \(N+2\) dimensions. Consequently the bad sections lie in a proper closed subset of section space: the bad incidence is closed and its projection is closed because \(X\) is projective. A general section therefore has smooth zero scheme of dimension two, or has empty zero scheme.

This calculation works in characteristic \(2\) and in arbitrary characteristic \(p\); it uses the tangent-space Jacobian criterion and explicit first jets, not the characteristic-zero form of generic smoothness. Section 4 will show that the zero scheme is nonempty and connected.

### 3.3. Projection identifies it with an embedded surface in \(A\)

Global generation of \(E_m\) makes evaluation of the matrix in (3.1) surjective onto the full matrix space at every \(a\in A\). If \(s\ge2\), the locus of matrices of rank at most \(s-2\) has codimension
\[
 (N-(s-2))(s-(s-2))
   =2(N-s+2)=2(g-1)>g.
\]
Its incidence over \(A\) therefore has image contained in a proper closed subset of the space of maps. Choose \(\varphi_m\) avoiding it as well as the preceding first-jet bad locus. For \(s=1\), the rank-at-most-\(-1\) condition is empty and needs no avoidance.

The zero scheme
\[
 T_m=\{(a,[v])\in A\times\mathbf P^{s-1}:\varphi_m(a)v=0\}
\]
then projects isomorphically to the rank-at-most-\(s-1\) degeneracy scheme \(S_m\subset A\). Indeed, at each point of that scheme the kernel has dimension exactly one. Scheme-theoretically, on a chart where an \((s-1)\)-minor is invertible, row and column reduction gives an identity block and one remaining column. The \(N-s+1\) entries of that column cut out the degeneracy scheme, and the kernel line is uniquely and regularly determined there. This is a local inverse to the projection. For \(s=1\), \(X=A\) and the assertion is immediate.

Thus \(S_m\subset A\) is a smooth embedded surface whenever it is nonempty. On \(X\), its class is \(c_N(B_m)\). Writing \(\xi=c_1(\mathcal O_{\mathbf P}(1))\),
\[
 c_N(B_m)=\sum_{j=0}^{N}
                 \operatorname{pr}_A^*c_j(E_m)\,\xi^{N-j}.
\]
Pushforward along \(\operatorname{pr}_A\) selects the exponent \(s-1\), so
\[
 [S_m]=c_{N-s+1}(E_m)=c_r(E_m).                                \tag{3.2}
\]
Combining (3.2) with (2.5) gives exactly (1.1).

## 4. Connectedness and the entire Picard group scheme

I prove a uniform vanishing statement for all \(P\in\operatorname{Pic}^0(A)(k)\), not merely the untwisted \(H^1\) equality. This rules out finite étale kernels as well as infinitesimal kernels.

Choose \(m\) still larger if needed. Since \(A\) is abelian, \(\omega_A\simeq\mathcal O_A\). For each \(1\le j\le N\), Serre duality and uniform Serre vanishing give
\[
 H^a\!\left(A,\,
    \Lambda^jE_0^\vee\otimes H^{-jm}\otimes P\right)=0
 \quad(a<g,\ P\in\operatorname{Pic}^0(A)(k)).                   \tag{4.1}
\]
Uniformity follows by applying relative Serre vanishing to the Poincaré line bundle on \(A\times\operatorname{Pic}^0(A)\) and the finitely many vector bundles \(\Lambda^jE_0\). The parameter scheme is proper and of finite type, so one common threshold works. The family is locally free and the projection is smooth projective, so cohomology and base change gives the corresponding fiber vanishings. Equivalently, relative derived pushforward has no positive cohomology for large twists; derived restriction to a point cannot introduce positive cohomology when it is represented in degree zero.

Let \(I_{T_m}\) denote the ideal of \(T_m\) in \(X\). The regular section of \(B_m\) has a Koszul resolution. Its \(j\)-th nontrivial term, after twisting by \(\operatorname{pr}_A^*P\), is
\[
 K_j(P)=
 \left(\Lambda^jE_0^\vee\otimes H^{-jm}\otimes P\right)
 \boxtimes\mathcal O_{\mathbf P^{s-1}}(-j).
\]
The projective-space line bundle has no cohomology for \(1\le j<s\); for \(j\ge s\), its only possible cohomology is in degree \(s-1\). When \(s=1\), the latter convention gives degree zero for every \(j\ge1\), exactly as required for \(\mathbf P^0\). By (4.1) and the Künneth formula, each \(K_j(P)\) has possible cohomology only in degree
\[
 g+s-1=N+2.
\]
In the Koszul resolution of the ideal, \(K_j(P)\) sits in resolution degree \(1-j\). Hence the least possible total degree is
\[
 (N+2)+(1-N)=3.
\]
The hypercohomology spectral sequence consequently yields
\[
 H^i(X,I_{T_m}\otimes\operatorname{pr}_A^*P)=0
       \quad\text{for }i=0,1,2,\text{ for every }P.             \tag{4.2}
\]

For \(P=\mathcal O_A\), the ideal sequence and (4.2) show
\[
 H^0(T_m,\mathcal O_{T_m})=k,\qquad
 H^1(X,\mathcal O_X)\xrightarrow{\sim}
                   H^1(T_m,\mathcal O_{T_m}).                  \tag{4.3}
\]
The first equality proves nonemptiness and connectedness. Since \(T_m\) is smooth over the algebraically closed field \(k\), its irreducible components are disjoint; connectedness makes it integral. The projection isomorphism transfers these assertions to \(S_m\).

For every \(P\in\operatorname{Pic}^0(A)(k)\), (4.2) also gives
\[
 H^0(S_m,P|_{S_m})=H^0(A,P).                                  \tag{4.4}
\]
A nontrivial algebraically trivial line bundle on an abelian variety has no nonzero global section: an effective nonzero divisor has positive intersection with a high power of an ample divisor, whereas an algebraically trivial divisor has intersection zero; a nowhere-vanishing section would trivialize the line bundle. Thus (4.4) implies that the restriction homomorphism
\[
 f:\operatorname{Pic}^0(A)\longrightarrow\operatorname{Pic}^0(S_m)
\]
has no nonidentity geometric point in its kernel.

The tangent map at the identity is the \(H^1(\mathcal O)\) map, which is an isomorphism by (4.3) and \(H^1(X,\mathcal O_X)=H^1(A,\mathcal O_A)\). In particular the tangent space of the kernel is zero. The kernel is a proper zero-dimensional group scheme, hence finite; a finite group scheme over the algebraically closed field with zero tangent space is étale. Having only one geometric point, it is the trivial group scheme.

The image of \(f\) therefore has dimension \(g\). On the other hand, the target has tangent dimension \(h^1(S_m,\mathcal O_{S_m})=g\). Its local dimension is at least \(g\), owing to the image, and at most its tangent dimension. The local ring at the identity is regular, so the target is smooth there and hence smooth everywhere by translations. Its connected component has dimension \(g\). The image of \(f\) is closed, is connected, and has the full dimension of the smooth connected target; it is the whole target. Thus \(f\) is an isomorphism of group schemes.

This proof establishes the entire connected Picard scheme. It does not merely compare its reduction, its \(\ell\)-adic Tate module, or its dimension. The induced identification of Albanese varieties, after choosing a base point and translating the inclusion, is also available, although only the Picard assertion is needed for the assigned statement.

## 5. Descent over \(\overline{\mathbf F}_p\)

Suppose \(k=\overline{\mathbf F}_p\). Any chosen integral cycle, finite locally free resolution, line bundle, map of vector bundles, and section in the preceding construction is described by finitely many elements of \(k\). All such data therefore descend to one finite extension of \(\mathbf F_p\). The nonempty open subset of section space used in Section 3 has a \(k\)-point; because that point has finitely many coordinates, it too is defined over a finite extension.

The resulting smooth connected embedded surface descends to a finite field. The geometric Picard isomorphism remains the one proved above after algebraic closure. If a finite-field model of \(A\) is fixed at the outset, the descent field can be chosen to be a finite extension of that field. There is no need to find a rational point over a predetermined finite field, and no counting assertion of that kind is made.

The polynomial-density step concerns the characteristic-zero cohomology coefficients, while this descent step concerns the equations of the geometric objects. These two uses of fields are distinct.

## 6. Boundary and adverse checks

1. **Nonconical open sets.** The proof uses arbitrary polynomial functions and evaluation at \(T=0\), not homogeneous equations. It therefore proves actual affine Zariski density.
2. **Signed classes and positivity.** The constant term \(c_r\gamma\) may be negative or noneffective. Large positive twists supply the actual surfaces; no effectivity is claimed for the constant term.
3. **Characteristic \(2\) and small primes.** First-jet surjectivity and matrix-rank codimension prove smoothness without characteristic-zero generic smoothness. The Chern formulas are in rational Chow groups and \(F\)-cohomology; a factor divisible by \(p\) is still nonzero in \(F\).
4. **Countability of \(\overline{\mathbf F}_p\).** Only a nonempty finite-type open set is chosen for each sufficiently large integer \(m\). No intersection of countably many open conditions on one parameter point is used.
5. **The \(g=3\) endpoint.** Here \(r=1\), \(c_r=1\), and the class formula is \(\gamma+Nm h\). The rank-drop and Koszul arguments still work, including \(s=1\) when it occurs.
6. **Picard scheme versus reduction.** The tangent-space calculation removes local kernels; the twisted \(H^0\) calculation removes finite étale kernels; the dimension argument proves smoothness of the entire target.
7. **Dependence of rank on the class.** \(N\) may vary with \(\gamma\). The constant term in (1.2) is always the same fixed nonzero multiple \(c_r\gamma\), which is the only uniformity needed.
8. **A spanning set is not automatically dense.** Density is proved by the full integral lattice and a polynomial identity, not merely by linear spanning of a finite set of surface classes.
9. **No conjectural arithmetic input.** The argument starts with algebraic classes and uses vector bundles, coherent cohomology and elementary polynomial algebra. No assertion identifying algebraic classes with all Tate classes is required.
10. **Scope.** The claim is Zariski density, not that every class is realized, not analytic density, and not a uniform finite field of definition for all surfaces.

No numerical program is necessary for this symbolic construction. No supplied code was read, and no artificial computation/replay claim is attached to this proof.

## 7. Primary-source checks and search record

The proof mechanism and the constant-term argument were formed before these source checks. The searches were restricted to the Stacks Project domain to verify standard imports; no search for the paper's title, realization claim, or indexed explanatory text was used.

Actual query strings:

- site:stacks.math.columbia.edu smooth projective resolution property vector bundles coherent sheaf K group
- site:stacks.math.columbia.edu relatively ample uniform Serre vanishing finite type base cohomology
- site:stacks.math.columbia.edu first infinitesimal neighbourhood diagonal ample very ample jet sections Bertini

Actual primary sections opened and relevant material read:

- The Stacks Project Authors. (2026, accessed 7 December). *K-groups*, Section 36.38, tag 0FDE. https://stacks.math.columbia.edu/tag/0FDE . Lemmas 36.38.4–36.38.5 identify coherent and vector-bundle \(K_0\) in the regular/resolution-property setting; the corresponding proof construction by finite complexes was inspected. The exact hypotheses apply because \(A\) is regular and projective.
- The Stacks Project Authors. (2026, accessed 7 December). *Chow groups and K-groups revisited*, Section 42.57, tag 0FEV. https://stacks.math.columbia.edu/tag/0FEV . Proposition 42.57.1 and its entire short proof were read, including the support and leading fundamental-cycle assertions. These give (2.1).
- The Stacks Project Authors. (2026, accessed 7 December). *Higher direct images along projective morphisms*, Section 30.16, tag 0B5S. https://stacks.math.columbia.edu/tag/0B5S . Lemmas 30.16.1–30.16.2 and their proofs supply Serre and relative Serre vanishing. The flat Poincaré family and smooth proper projection explain the uniform fiber consequence actually needed here.
- The Stacks Project Authors. (2026, accessed 7 December). *Bertini theorems*, Section 33.47, tag 0FD4. https://stacks.math.columbia.edu/tag/0FD4 . Lemma 33.47.3 and the first-jet dimension argument in its proof were inspected as the line-bundle model. It is not cited as a black-box vector-bundle theorem: Section 3 above proves the needed higher-rank statement directly.

The bibliographic date here is the access date of the current online reference, not a claim that the underlying standard lemmas originated in 2026. All substantive new steps in this report are displayed. No novelty priority claim is made for standard determinantal or \(K\)-theoretic constructions.

## 8. Final acceptance

The assigned density statement is accepted in full. Every nonempty Zariski-open subset of \(M\) contains the actual class of a smooth connected surface embedded in the fixed \(A\), with an isomorphism of the entire connected Picard group schemes. The proof holds for every positive characteristic and descends over \(\overline{\mathbf F}_p\) as specified.

This report closes the requested statement-only attempt without exposure to the original manuscript's realization proof or another worker's proof. It is a same-model independent derivation relative to those sources, with explicit reuse only of this agent's own already-frozen construction.

