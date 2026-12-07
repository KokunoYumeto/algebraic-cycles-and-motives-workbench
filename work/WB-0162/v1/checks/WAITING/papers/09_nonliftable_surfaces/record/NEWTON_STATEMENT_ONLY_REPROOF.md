# Paper09: independent statement-only re-proof of statements 9, 11 and 12

**Checker:** /root/recover_archive, GPT-6 Astra Pro. **Effort:** inherited setting; its exact value is not exposed by the runtime. **Mathematical date:** December 2026. **Recorded review date:** 7 December 2026 UTC. The final file hash, exact freeze time and retained computation identities are in NEWTON_STATEMENT_ONLY_FREEZE.json.

## 0. Exposure boundary and result

The Newton-proof input was MAIN_STATEMENTS_NEWTON_ONLY.md, SHA-256 33f3bd8cf2f0f2aff44dbf1a21cdb4d6e52d91a50a5776bfd109b9cdc5b7c7a3. Before this report froze, the parent also supplied statement-only tasks for original Proposition 16 and for nonconical density of smooth Picard-preserving surfaces; no proofs or mechanism hints were supplied with those tasks. Proposition 16 is proved in a separate report, and the density strengthening is reserved for its own subsequent protected report. It contains statements 9, 11 and 12, neutral definitions, and statement 1 solely to resolve statement 9's reference. I did not read the paper09 original manuscript, draft proofs, notes, supplied programs, author proof reports, or another worker's proof. Public literature was found independently from the mathematical statements. The calculations below were independently written; they are not a replay of the supplied paper's code.

**Verdict:** all three assigned statements are proved below, with the deep arithmetic input stated precisely. Statement 9 and all negative polygon conclusions need no general Tate conjecture. The two fivefold positive cases containing both thirds and ordinary slopes, and the general unrestricted affirmative algorithm, use full Tate algebraicity. This input is available by the stated December 2026 date: van Hoften–Sempliner, Theorem I and §1.1.3, together with Milne (1999), Theorem 7.1; Milne's December 5, 2026 report states the resulting full Tate theorem as Theorem 3.1. No historical-open-conjecture objection is therefore justified here. The deep CM-Hodge theorem itself is imported, not claimed as independently reproved in this report.

The proof includes the geometric clauses, rather than merely the polygon table: a determinantal construction gives a smooth surface embedded as its Albanese with the entire connected Picard scheme preserved; a separate cup-algebra argument gives the domination bound \(b_1\ge 2g+2\). For statement 9, \(g=4\), this is exactly the \(a=4,b=0\) Picard/domination clause of the supplied statement 1.

The phrase “products of divisors” ordinarily denotes the rational span of such products. Section 5 gives an exact unconditional algorithm for that interpretation and also explains the literal single-product interpretation. This terminology does not create an unresolved mathematical case.

## 1. Arithmetic input and current-status check

The input used is the following precise theorem:

> For an abelian variety over a finite field, every geometric Tate class in each even degree is in the \(\mathbf Q_\ell\)-span of algebraic cycle classes over the algebraic closure, for every \(\ell\ne p\).

I independently located and inspected the primary theorem statements in van Hoften and Sempliner's *The Hodge Conjecture for CM abelian varieties*, Hexagon 2610.00259v2: Theorem I on PDF p.1 and the finite-field consequence in §1.1.3 on PDF p.2. Their work explicitly credits the OpenAI result. I also read Milne's current *On the Hodge, Tate, and standard conjectures for abelian varieties*, dated December 5, 2026: Theorem 2.1, Theorem 3.1 and its deduction in §§3.4–3.5, PDF pp.4–9. The original implication is Milne (1999), Theorem 7.1, author PDF p.25; its nearest argument, Propositions 7.3–7.4, and the author's §7 erratum/addendum were inspected. These are imported published/preprint theorems with their exact scope, not formal-kernel verification.

A search also returned Li's arXiv:2609.27916. Its actual current arXiv page says v2 was withdrawn on October 8, 2026. I do not use that manuscript as the arithmetic foundation. Search snippets alone would have concealed this distinction.

The Honda–Tate classification, including the local-invariant formula for the division-algebra index, is the other deep arithmetic input. Oort's *Abelian varieties over finite fields*, Theorems 1.2 and 5.4, and §21.20 give the needed classification and equivalence between the all-\(1/2\) polygon and supersingularity over an algebraically closed field. The standard divisor case is Tate's theorem. Nothing here assumes that a particular geometric Tate class itself lifts to a characteristic-zero Hodge class; Milne explicitly warns against that stronger assertion.

## 2. Closed incidence loci and a slope-fixed-point reduction

Let \(V\) have dimension \(2g\) over an algebraically closed characteristic-zero field. For a \(g\)-plane \(U\), the equations
\[
 t(u_1,u_2,u_3,v)=0
 \quad(u_i\in U,\ v\in V)
\]
are linear in \(t\in\Lambda^4V^*\). They define a closed incidence subset
\[
 I_g\subset \Lambda^4V^*\times\operatorname{Gr}(g,V).
\]
The second factor is projective, so the first projection is closed. Its image is precisely \(D_g\). In particular \(D_g\) is a closed cone defined over \(\mathbf Q\).

For a decomposition \(V=V_+\oplus V_-\), every \((2,2)\)-form vanishes on \(\Lambda^3V_+\wedge V\). Consequently
\[
 Z_{2,2}(V)\subseteq D_g(V).                                      \tag{2.1}
\]
This inclusion is generally strict; no converse is used.

Give \(V\) a weight decomposition \(V=\bigoplus_s V_s\), where \(s\) runs through distinct Newton slopes, \(\dim V_s=n_s\), and use integral multiples of \(s-\tfrac12\) as one-parameter-subgroup weights. Define
\[
 W_{\mathbf n}
 =\operatorname{span}_{\mathbf Q}
 \{e_{i_1}^*\wedge e_{i_2}^*\wedge e_{i_3}^*\wedge e_{i_4}^*:
            s_{i_1}+s_{i_2}+s_{i_3}+s_{i_4}=2\}.                 \tag{2.2}
\]
These are exactly the weight-zero four-forms.

If \(t\in W_{\mathbf n}\) has any \(g\)-plane satisfying the incidence condition, it has a weight-stable one. Indeed its incidence fibre is a nonempty closed projective subvariety of the Grassmannian, stable under the one-parameter group. The limit at zero of the orbit of any point exists by properness and is fixed. Equivalently, take the lowest nonzero weight term of its Plücker coordinate. A fixed Grassmannian point is a stable subspace, and a stable subspace for a diagonalizable group is
\[
 U=\bigoplus_s U_s,\qquad \dim U_s=u_s,\quad
 0\le u_s\le n_s,\quad \sum_su_s=g.                              \tag{2.3}
\]
This elementary degeneration supplies the needed fixed-point argument; no assumption that the original \(U\) was slope-stable is made.

For a fixed dimension vector \(\mathbf u\), these subspaces form
\[
 G_{\mathbf u}=\prod_s\operatorname{Gr}(u_s,n_s),\qquad
 d(\mathbf u)=\sum_su_s(n_s-u_s).
\]
The block general linear group is transitive on \(G_{\mathbf u}\) and preserves \(W_{\mathbf n}\). Hence the rank \(c(\mathbf u)\) of the incidence equations on \(W_{\mathbf n}\) is constant. In coordinates it is the number of allowed four-subsets containing at least three indices from \(U\). Writing \(\mathbf z\) for the slope counts of an allowed four-subset gives the exact formula
\[
 c(\mathbf u)=
 \sum_{\substack{\sum z_s=4\\ \sum s z_s=2}}
 \left[
   \prod_s {u_s\choose z_s}
   +\sum_j(n_j-u_j)
        {u_j\choose z_j-1}\prod_{s\ne j}{u_s\choose z_s}
 \right],                                                     \tag{2.4}
\]
where a binomial coefficient outside its range is zero. The first term counts four \(U\)-indices; the second counts exactly three and one complementary index. There is no overlap or extra multiplicity.

The incidence over \(G_{\mathbf u}\) is a vector bundle of dimension
\[
 \dim W_{\mathbf n}-c(\mathbf u)+d(\mathbf u).
\]
Thus, if \(c(\mathbf u)>d(\mathbf u)\) for every dimension vector, the union of its finitely many closed projected images is proper, and
\[
 W_{\mathbf n}\not\subseteq D_g.                               \tag{2.5}
\]
The reverse implication from a nonpositive gap is false. The exceptional fivefold case below is an explicit adverse control.

For a completely unrestricted four-form on \(V\), the fixed-\(U\) rank is
\[
 {g\choose4}+g{g\choose3}.
\]
At \(g=4\), this is \(17>16=\dim\operatorname{Gr}(4,8)\), so \(D_4\) is proper in the 70-dimensional space. At \(g=5\), it is \(55>25\), giving codimension at least 30 in the 210-dimensional space.

## 3. Universal slope upper bound, including arbitrary algebraically closed fields

Let \(A/\mathbf F_q\) be an abelian \(g\)-fold. Frobenius on \(H^1\) is semisimple. Label its eigenvalues \(\alpha_1,\ldots,\alpha_{2g}\) in an algebraic number field and choose a place above \(p\); the normalized valuations are its Newton slopes.

If a trace four-form \(t\) is geometric Tate, some positive power of Frobenius satisfies
\[
 t(F^Nv_1,\ldots,F^Nv_4)=q^{2N}t(v_1,\ldots,v_4).
\]
An eigenbasis coefficient can therefore be nonzero only if
\[
 \left(\frac{\alpha_{i_1}\alpha_{i_2}\alpha_{i_3}\alpha_{i_4}}
 {q^2}\right)^N=1.
\]
Taking the chosen valuation gives
\[
 s_{i_1}+s_{i_2}+s_{i_3}+s_{i_4}=2.                             \tag{3.1}
\]
Thus all geometric Tate trace forms, and in particular algebraic surface trace forms, lie in a copy of \(W_{\mathbf n}\). Only this one-way inclusion is asserted for an arbitrary finite-field abelian variety. Slopes alone need not describe its full Frobenius relation space.

For an arbitrary algebraically closed field of characteristic \(p\), spread the abelian variety and each of the finitely many cycles in the rational class over a finite-type integral \(\mathbf F_p\)-scheme. After shrinking, there is an abelian scheme, the cycles specialize with their classes, and the generic Newton polygon is constant. The existence of such an open subset is Newton semicontinuity/stratification. Choose a closed point of this open subset, whose residue field is finite. Smooth proper base change identifies the cohomology and cup pairing, and the cycle class is a section of the corresponding lisse sheaf. A geometric path identifies the two fibres by a linear isomorphism carrying the form. Since \(D_g\) and \(Z_{2,2}\) are closed and invariant under every linear change of basis, any negative inclusion established for \(W_{\mathbf n}\) at that finite-field point transfers to the original class. There is no assumption that the original field or variety itself is algebraic over a finite field.

This argument needs only one specialization with exactly the original Newton polygon; specializing arbitrarily to a higher polygon would not suffice.

## 4. A single explicit Honda–Tate construction attains the upper bound

Fix any prime \(p\). Let \(\pi,\bar\pi\) be the two roots of
\[
 X^2-X+p.
\]
Its discriminant is negative, \(K=\mathbf Q(\pi)\) is imaginary quadratic, and \(p\) splits in \(K\): modulo \(p\), the polynomial is \(X(X-1)\) with distinct roots, including at \(p=2\). At the two primes over \(p\), \(\pi\) and \(\bar\pi\) have valuations \(0,1\) in opposite orders. Their ratio is not a root of unity.

Choose an even positive integer \(L\) divisible by all slope denominators and put \(q=p^L\). For each \(s=c/d<1/2\) in lowest terms, set
\[
 \beta_s=\pi^{L(1-s)}\bar\pi^{Ls}.                              \tag{4.1}
\]
This is an algebraic integer and every complex conjugate has absolute value \(q^{1/2}\). For \(s\ne1/2\) its centre is \(K\), and its two \(p\)-adic invariants modulo \(\mathbf Z\) have denominator \(d\). Honda–Tate therefore gives a simple abelian variety \(B_s/\mathbf F_q\) of dimension \(d\), with characteristic polynomial
\[
 ((X-\beta_s)(X-\bar\beta_s))^d.
\]
For \(s=0\), \(d=1\). For the central slope take a supersingular elliptic curve in the Honda–Tate class of the integer \(p^{L/2}\); its characteristic polynomial is \((X-p^{L/2})^2\).

Since admissibility says \(d\mid n_s\), the product
\[
 B=\prod_{s<1/2} B_s^{\,n_s/d}\times
      E_{\rm ss}^{\,n_{1/2}/2}                                \tag{4.2}
\]
has exactly the required polygon, in every characteristic. This construction specifies isogeny classes by explicit Weil numbers, not equations for a chosen model of every factor. If desired their traces are integers computed from
\(\pi+\bar\pi=1,\ \pi\bar\pi=p\).

For any four labelled eigenvalues in this product,
\[
 \frac{\prod_{i=1}^{4}\beta_{s_i}}{q^2}
       =(\pi/\bar\pi)^{L(2-\sum_i s_i)}.                        \tag{4.3}
\]
The exponent is integral. Because the ratio is not torsion, this is a root of unity if and only if \(\sum_i s_i=2\), and then it equals one. Hence the geometric Tate four-form space of \(B\) is exactly \(W_{\mathbf n}\), after scalar extension and choice of eigenbasis.

Full Tate algebraicity now makes its entire space the scalar span of algebraic surface classes. If this span is not contained in the closed cone \(D_g\), a rational linear combination of actual algebraic cycles also lies outside it: choose finitely many cycle classes spanning the space, restrict a nonzero defining polynomial to their coefficient space, and use Zariski density of rational coefficient vectors. This rational-density step is necessary; an arbitrary algebraic-number eigenbasis vector is not automatically a rational cycle class.

The property is invariant under isogeny, since rational cohomology is preserved and push-pull transports algebraic classes. Thus one may prescribe any abelian variety in the geometric isogeny class (4.2), as claimed. Section 8 turns a suitable class on that chosen variety into an actual smooth embedded surface.

## 5. The general finite tests

### 5.1 Polygon test

The coefficients in (2.2) and the equations defining \(D_g\) are rational. There is an explicit finite elimination procedure to decide
\[
 W_{\mathbf n}\subseteq D_g.                                  \tag{5.1}
\]
Cover \(\operatorname{Gr}(g,2g)\) by its finitely many standard affine charts. In each chart set the chosen \(g\) rows of a \(2g\times g\) matrix to the identity and use the other entries as coordinates. Impose
\[
 t(u_i,u_j,u_k,e_l)=0
 \quad (i<j<k,\ 1\le l\le 2g).
\]
These are polynomials over \(\mathbf Q\), linear in the form coordinates and cubic in the subspace coordinates. A Gröbner elimination computes the ideal of the closure of that chart's image. The union of these finitely many closures is \(D_g\): each lies in \(D_g\), since the global image is closed, and all actual images already cover it. Intersect their ideals to obtain defining equations for the union. Substitute the rational coordinate parametrization of \(W_{\mathbf n}\); inclusion holds exactly when every resulting polynomial is identically zero. This uses finite rational polynomial arithmetic. No numerical approximation to Grassmannians is involved.

A “no” answer is valid for every abelian variety of the polygon by Section 3. A “yes” answer is attained by (4.2), using the current full Tate theorem and rational density, then by a smooth surface using Section 8. Therefore this is an exact test of the stated geometric existence question, and its answer is independent of \(p\).

If \(g<3\), \(\Lambda^3U=0\), so \(D_g\) is the entire form space. If \(g=3\), every four-form lies in \(Z_{2,2}\), as proved in Section 6. These endpoints give “no”; for \(g<2\) there is no embedded surface in the ambient abelian variety in any event.

### 5.2 Individual Frobenius polynomial

Given a valid Frobenius polynomial, form a rational semisimple matrix \(F\) with that characteristic polynomial by taking the appropriate number of companion blocks of each distinct irreducible factor. This is equivalent after scalar extension to the actual Frobenius representation. In its splitting field, test each four-eigenvalue quotient \(\prod\alpha_i/q^2\) for being a root of unity. This is an exact algebraic-number decision, for example by checking whether its minimal polynomial is cyclotomic. Take a common multiple \(N\) of the orders found. The rational space of geometric Tate four-forms is then the kernel of
\[
 (\Lambda^4 F^N)^{\mathsf T}-q^{2N}I
\]
on coefficient vectors. Apply the same elimination to this rational linear subspace. By full Tate algebraicity and rational density, the answer is exact for algebraic surface classes on the given variety, including after a finite extension of its field of definition. A test of mere equality of eigenvalue products without allowing roots of unity would miss geometric Tate classes.

### 5.3 Divisor products, unconditionally

Let
\[
 E_{\mathbf n}=\operatorname{span}\{e_i\wedge e_j:s_i+s_j=1\}
 \subseteq\Lambda^2V.
\]
Form the rational span of all \((g-2)\)-fold wedge products of elements of \(E_{\mathbf n}\), and use a volume form to identify it with a subspace \(L_{\mathbf n}\subseteq\Lambda^4V^*\). Its coordinate monomials are exactly the four-subsets whose complement can be partitioned into slope-complementary pairs. In block language, complementary noncentral multiplicities must match and the remaining central multiplicity must be even. Thus \(L_{\mathbf n}\) is computable by finite exterior linear algebra.

Every divisor-generated surface class on any abelian variety of this polygon lies in this space after the specialization argument. On (4.2), all of \(E_{\mathbf n}\) is algebraic by Tate's divisor theorem alone, so every vector in its product span is an algebraic Lefschetz class. Hence testing \(L_{\mathbf n}\subseteq D_g\) is unconditional and exact for this restricted existence question. The individual-polynomial version uses the degree-two geometric Tate eigenspace instead of \(E_{\mathbf n}\).

If “products” is intended to mean one product rather than their rational span, use the polynomial parametrization
\[
 E_{\mathbf n}^{\,g-2}\longrightarrow\Lambda^{2g-4}V
\]
instead of its linear span. Compose the equations of \(D_g\) with that parametrization and test their polynomial identities. Rational density and Tate's divisor theorem prove exactness in the same way. The two interpretations should not be silently conflated: for example a span can leave a nonlinear closed locus even when every individual generator lies in it.



## 6. Fourfold classification: proof of statement 9

### 6.1 Exhaustion of polygons

A noncentral reduced slope of denominator \(d\) consumes at least \(d\) dimensions of the abelian variety, since it and its dual each occur at least \(d\) times. Thus in dimension four the complete list is:

1. \(0^b,(1/2)^{8-2b},1^b\), for \(0\le b\le4\);
2. \((1/3)^3,(1/2)^2,(2/3)^3\);
3. \(0,(1/3)^3,(2/3)^3,1\);
4. \((1/4)^4,(3/4)^4\).

There are eight polygons. The first with \(b=0\) is supersingular; all seven others will have their full slope form space in the split closure.

For reference, the independently counted dimensions and incidence extrema are:
   
| Fourfold polygon | \(\dim W\) | Number of \(\mathbf u\) | Minimum \(c-d\) | Conclusion |
|---|---:|---:|---:|---|
| central only | 70 | 1 | 1 | outside \(D_4\) exists |
| one ordinary pair, six central slopes | 30 | 4 | -3 | split closure, §6.3 |
| two ordinary pairs, four central slopes | 26 | 9 | 0 | split closure, §6.4 |
| three ordinary pairs, two central slopes | 18 | 10 | -1 | fixed split space |
| four ordinary pairs | 36 | 5 | 0 | fixed split space |
| thirds plus one central pair | 18 | 10 | -1 | fixed split space |
| thirds plus one ordinary pair | 20 | 14 | 0 | split closure, §6.5 |
| quarters | 36 | 5 | 0 | fixed split space |

The negative gap entries are not used as proofs of the negative conclusion.

### 6.2 Immediate split cases and dimensions at most three

If there are only two complementary noncentral slope blocks of dimension \(g\), a zero-weight quartet has two entries in each block. This proves the ordinary and quarter fourfold cases. If two central coordinates are present and all other coordinates lie in complementary equal-dimensional blocks, a quartet uses either no central coordinate or both. Put one central coordinate on either side. Each allowed quartet again has two entries on each side. This handles both 18-dimensional spaces in the table.

The same exterior calculation also settles the lower-dimensional minimality issue. For \(g<3\), \(D_g\) is the whole four-form space. For \(g=3\), identify a four-form on a six-dimensional space with a bivector by a volume form. A generic bivector is nondegenerate, and a Darboux basis shows the corresponding four-form has bidegree \((2,2)\) for a \(3+3\) decomposition. Such bivectors form a dense open subset, so the entire four-form space lies in \(Z_{2,2}\subseteq D_3\). This is a closure argument, not an assertion that every degenerate form has the same normal form.

### 6.3 One ordinary pair and a six-dimensional central space

Write the ordinary dual coordinates \(u,v\) and the central space \(C\), \(\dim C=6\). Every slope-zero form is uniquely
\[
 t=\alpha+u\wedge v\wedge\beta,\qquad
 \alpha\in\Lambda^4C^*,\quad \beta\in\Lambda^2C^*.              \tag{6.1}
\]
Choose a volume form to identify \(\alpha\) with a bivector \(a\). On a dense open subset \(a\) is nondegenerate. Its inverse is a symplectic form \(\omega\). The alternating form \(\beta\) gives an \(\omega\)-selfadjoint endomorphism \(T\): \(\beta(x,y)=\omega(Tx,y)\). On a further nonempty open subset, the Pfaffian polynomial of the pencil \(\beta-z\omega\) has three distinct roots. Then \(C\) is the direct sum of three mutually symplectically orthogonal, nondegenerate two-dimensional eigenspaces. This follows also from
\(\det(\beta-z\omega)=\operatorname{Pf}(\beta-z\omega)^2\): each simple Pfaffian root has a two-dimensional kernel and no Jordan part.

Choose a symplectic pair \(x_i,y_i\) in each eigenspace. Then \(\beta\) is a sum of the \(x_i^*\wedge y_i^*\), and \(\alpha\) is a sum of products of two such pairs. Put the three \(x_i\)'s and the ordinary \(u\)-direction on one side, and the three \(y_i\)'s and the \(v\)-direction on the other. Equation (6.1) is \((2,2)\). The required open subset is nonempty, for example by choosing three distinct diagonal coefficients. Since the split closure is closed, all forms (6.1) lie in it.

### 6.4 Two ordinary pairs and a four-dimensional central space

Let \(P,Q\) be the two-dimensional ordinary blocks and \(C\) the four-dimensional central block. The form consists of:
\[
 \Lambda^4C^*,\qquad
 P^*\otimes Q^*\otimes\Lambda^2C^*,\qquad
 \Lambda^2P^*\otimes\Lambda^2Q^*.                              \tag{6.2}
\]
Thus the middle term supplies four alternating forms on \(C\). For a generic four-tuple, the common isotropic two-planes are the intersection of \(\operatorname{Gr}(2,C)\), the Plücker quadric in \(\mathbf P^5\), with four hyperplanes. Their intersection is a projective line meeting the quadric in two distinct points. The resulting two planes \(L,M\) are complementary: if their Plücker vectors are \(l,m\), the nonzero polar pairing \(l\wedge m\) follows because the line is not contained in the quadric and its two zeros are distinct. Hence \(C=L\oplus M\).

Every one of the four alternating forms is of bidegree \((1,1)\) for this decomposition. Choose the \(4+4\) decomposition \((P\oplus L)\oplus(Q\oplus M)\). All three terms in (6.2) have bidegree \((2,2)\). The generic hypothesis is a nonempty open condition on four-tuples, so closure proves the claim for every form.

### 6.5 Thirds and one ordinary pair

Let \(A,B\) be the three-dimensional \(1/3,2/3\) blocks and \(u,v\) the ordinary coordinates of slopes \(0,1\), respectively. With dual coordinates \(a_i,b_i\), the entire space is
\[
 t=q+u v\,r+c\,a_1a_2a_3v+d\,b_1b_2b_3u,                     \tag{6.3}
\]
where wedge symbols are suppressed,
\[
 q\in\Lambda^2A^*\otimes\Lambda^2B^*,\qquad
 r\in A^*\otimes B^*.
\]
The two nine-dimensional summands and two volume terms give dimension 20. Omitting the \(uv\,r\) term would give the wrong space.

On a dense open subset \(r\) is a perfect pairing. Identify \(B\) with \(A^*\). Under this identification \(q\) is an endomorphism on a three-dimensional exterior-square space. A generic such endomorphism is diagonalizable with distinct eigenvalues. The exterior-square representation of \(\mathrm{GL}_3\) allows the requisite change of basis. Consequently one can choose bases such that
\[
 r=\sum_i a_i b_i,\qquad
 q=\sum_{i<j}q_{ij}a_i a_j b_i b_j.                           \tag{6.4}
\]
Take one side to have dual-coordinate span
\[
 \langle a_1,a_2,b_3,u\rangle
\]
and the other
\[
 \langle b_1,b_2,a_3,v\rangle.
\]
Every displayed monomial in (6.3)–(6.4) contains exactly two coordinates from either side. Thus the generic form is split; all forms belong to its closure. This proves the last nontrivial negative case without supposing that the Newton lower/upper decomposition itself is a splitting.

### 6.6 Algebraicity and the implications

If \(A\) is supersingular, an isogeny from a power of a supersingular elliptic curve transports rational algebraic classes. Over a sufficiently large finite field, Frobenius on the elliptic power is scalar; Tate's divisor theorem makes all its degree-two cohomology algebraic. Products then span all its degree-four cohomology, and this transports to \(A\), over any algebraically closed field. Since \(D_4\) is proper by §2, an algebraic rational surface class outside it exists. Section 8 realizes it by a smooth surface preserving the full connected Picard scheme, and §9 gives the domination bound \(b_1\ge10\).

Conversely, if \(A\) is not supersingular, its polygon is one of the seven negative cases just proved. Section 3 puts every algebraic trace form in \(Z_{2,2}\), over an arbitrary algebraically closed field. Over \(\overline{\mathbf F}_p\) the same reasoning applies to every geometric Tate four-form. Together with (2.1), this gives
\[
 \text{supersingular}\Longrightarrow t\notin D_4
 \Longrightarrow t\notin Z_{2,2}
 \Longrightarrow\text{supersingular}.
\]
This proves every clause of statement 9.

## 7. Fivefold classification: proof of statement 11

### 7.1 Exhaustion and the negative cases

A denominator \(d\ge3\) uses at least \(d\) of the five dimensions. Two such blocks cannot coexist, nor can one occur twice. The only lower fractions are \(1/3,1/4,1/5,2/5\). The remaining dimensions are ordinary or central pairs. Therefore the list is exactly:

- six polygons \(0^b,(1/2)^{10-2b},1^b\), \(0\le b\le5\);
- three thirds polygons, with zero, one or two ordinary pairs among the remaining two pairs;
- two quarters polygons, with the remaining pair central or ordinary;
- the two denominator-five polygons.

This gives thirteen, with no omission from a denominator or multiplicity convention.

For \(b=4,5\), every weight-zero quartet is \((2,2)\) for the lower/upper decomposition, splitting the two central coordinates one on each side when present. For quarters plus a central pair the same argument applies. For quarters plus an ordinary pair, multiply the shifted slopes by four: the weights are \(\pm1\), each four times, and \(\pm2\), once each. A zero-weight quartet contains either neither ordinary coordinate or both; exactly one is impossible by parity. It is consequently balanced for the lower/upper decomposition. Finally both denominator-five polygons have only two complementary blocks of dimension five, so every quartet has two indices in either block.

These are six negative polygons, and all their forms lie in an actual fixed split space, not merely its closure. Section 3 gives the required arbitrary-field negative conclusion.

### 7.2 Strict incidence inequalities

For the affirmative cases, (2.4) gives the following complete finite table. “Ordinary pairs” counts only the pairs left after the noncentral block, when such a block is present.

| Fivefold polygon | \(\dim W\) | \(\#\mathbf u\) | \(\min(c-d)\) | Answer |
|---|---:|---:|---:|---|
| central only | 210 | 1 | 30 | yes |
| one ordinary pair, eight central slopes | 98 | 4 | 7 | yes |
| two ordinary pairs, six central slopes | 76 | 9 | 6 | yes |
| three ordinary pairs, four central slopes | 64 | 14 | 5 | yes |
| four ordinary pairs, two central slopes | 52 | 13 | -1 | no |
| five ordinary pairs | 100 | 6 | 0 | no |
| thirds, two central pairs | 64 | 14 | 5 | yes |
| thirds, one ordinary and one central pair | 30 | 38 | 0 | yes, §7.3 |
| thirds, two ordinary pairs | 50 | 28 | 2 | yes |
| quarters, central pair | 52 | 13 | -1 | no |
| quarters, ordinary pair | 52 | 18 | 0 | no |
| fifths \(1/5,4/5\) | 100 | 6 | 0 | no |
| fifths \(2/5,3/5\) | 100 | 6 | 0 | no |

The six strictly positive minima prove six of the seven affirmative answers by (2.5). Every dimension vector, every constraint count and every base dimension is retained in the independent computation output. The multinomial formula is also directly checkable from this finite list; the program independently counts actual four-subsets and agrees with it.

### 7.3 The equality case

Order the slope blocks as
\[
 (0,\tfrac13,\tfrac12,\tfrac23,1),\qquad
 \mathbf n=(1,3,2,3,1).
\]
The only vectors with \(c-d\le0\) are
\[
 (0,0,1,3,1),\ (0,3,1,0,1),\
 (1,0,1,3,0),\ (1,3,1,0,0),                                  \tag{7.1}
\]
and each has \(c=d=1\). Every other vector has positive gap.

The form space contains the two exceptional monomials
\[
 c\,a_1a_2a_3v,\qquad d\,b_1b_2b_3u,                           \tag{7.2}
\]
where \(A,B\) are the thirds blocks and \(u,v\) the ordinary coordinates. Every subspace with a vector in (7.1) contains the whole \(A\)-block or the whole \(B\)-block. If it contains \(A\), evaluate the incidence condition on its three \(A\)-vectors and \(v\); it forces \(c=0\), independently of the chosen line in the central block. If it contains \(B\), it forces \(d=0\). Thus the projected incidence images for these four families lie in one of two proper coordinate hyperplanes.

Choose \(c,d\ne0\) and avoid the finitely many proper incidence images coming from all positive-gap vectors. Their union with the two coordinate hyperplanes is a proper closed subset of the irreducible vector space \(W\). A form outside this union is outside \(D_5\), by the fixed-point reduction. This proves the seventh affirmative answer. It also explains precisely why counting a one-dimensional parameter space against one equation is insufficient here: the equation is a fixed coefficient, not an equation that varies with that parameter.

### 7.4 Geometry, factor statement and minimal dimension

Use the explicit product (4.2) for each affirmative polygon. Its whole \(W\) is Tate and hence algebraic by the current theorem in §1. The rational-density step chooses an algebraic rational class outside \(D_5\). Isogeny transport and §8 realize it on any selected abelian variety in that isogeny class as a smooth embedded surface with the same full connected Picard scheme. Section 9 excludes a liftable dominating variety with \(b_1=10\); dominance already gives \(b_1\ge10\), and \(b_1\) is even, so \(b_1\ge12\).

For
\[
 0^2,(1/3)^3,(2/3)^3,1^2,
\]
the polygon has no central slope at all. An isogeny factor that were supersingular would contribute central slopes, so none exists. The surface just constructed is nonliftable. In dimensions at most three every four-form lies in \(D_g\), while statement 9 rules out a fourfold obstruction unless the fourfold is itself supersingular. Therefore dimension five is the smallest dimension for an obstruction detected by this four-form on an Albanese variety without a supersingular isogeny factor.

There are seven affirmative and six negative fivefold polygons. The rank-gap criterion alone proves six affirmative cases; the seventh requires §7.3. This count is distinct from the divisor-generated restriction.

### 7.5 An arithmetic-input adverse control

For thirds plus one ordinary and one central pair, the full form space has dimension 30, but its divisor-generated subspace has dimension 28. For thirds plus two ordinary pairs, these dimensions are 50 and 46. The missing terms are precisely the exceptional volume quartics of the form (7.2), with the corresponding ordinary-coordinate choices.

In each case the divisor-generated subspace is contained in the fixed lower/upper split space, whereas the full space is not contained in \(D_5\). Thus these two positive cases cannot be justified merely by Tate's divisor theorem or by silently replacing all Tate classes by products of divisors. The report's full-Tate input is substantive. In the other five affirmative fivefold cases the full slope space equals the divisor-generated space, and the affirmative proof already follows from the divisor theorem.



## 8. Smooth embedded realization and the whole Picard scheme

The following construction is independent of the supplied statement 1. It is a standard K-theoretic/determinantal method with the details needed here supplied explicitly; no novelty claim is made for those ingredients.

Let \(A\) be an abelian \(g\)-fold, \(g\ge3\), over any algebraically closed field, let \(r=g-2\), and suppose a rational algebraic codimension-\(r\) class has trace form outside a specified closed cone \(Z\), where \(Z\) may be \(D_g\). We construct a smooth connected projective surface \(S\hookrightarrow A\) whose trace also avoids \(Z\), with
\[
 \operatorname{Pic}^0(A)\xrightarrow{\sim}\operatorname{Pic}^0(S)
\]
as group schemes.

### 8.1 A vector bundle with only the required low Chern class

Clear denominators and write the chosen cycle as \(\alpha=\sum_i a_i[Z_i]\), with \(Z_i\) of codimension \(r\). In \(K_0(A)\) put
\[
 x=\sum_i a_i[\mathcal O_{Z_i}].
\]
The usual codimension filtration and Riemann–Roch give
\[
 \operatorname{ch}_j(x)=0\quad(j<r),\qquad
 \operatorname{ch}_r(x)=\alpha.
\]
Represent \(x=[E]-[F]\) by vector bundles; regularity and the resolution property of the projective smooth variety supply such a representation. Choose a sufficiently ample line bundle \(M\) so that \(F\otimes M^{-1}\) embeds as a subbundle of a trivial bundle \(\mathcal O^N\). This is obtained by dualizing a generating surjection for \(F^*\otimes M\). Let \(C\) be its locally free cokernel. Then
\[
 x\otimes M^{-1}=[E\otimes M^{-1}\oplus C]-[\mathcal O^N].
\]
The first nonzero Chern-character term remains \(\alpha\) after this twist. Thus the actual bundle
\(E_0=E\otimes M^{-1}\oplus C\) has rank \(N\) and
\[
 c_j(E_0)=0\quad(1\le j<r),\qquad
 c_r(E_0)=(-1)^{r-1}(r-1)!\,\alpha                             \tag{8.1}
\]
in rational Chow/cohomology. Add trivial summands if necessary to ensure \(N\ge r\). Multiplying by the nonzero rational factor in (8.1) preserves avoidance of the cone.

Fix a very ample line bundle \(H\), and set \(E_m=E_0\otimes H^m\). The Chern-root formula gives
\[
 c_r(E_m)=c_r(E_0)+{N\choose r}m^r c_1(H)^r.                  \tag{8.2}
\]
A defining polynomial of \(Z\) nonzero on the trace of \(c_r(E_0)\), evaluated on this polynomial curve, is a nonzero polynomial in \(m\). Hence for all but finitely many integers \(m\), (8.2) remains outside \(Z\). This uses characteristic-zero cohomology coefficients, even when the geometric characteristic is \(p\); there is no reduction of the integer \(m\) modulo \(p\).

### 8.2 A smooth determinantal surface

Put \(s=N-r+1=N-g+3\). A general map
\[
 \phi:\mathcal O_A^s\longrightarrow E_m
\]
has rank-drop locus of expected codimension \(r\). For \(m\) large, the bundle is generated by first jets. The locus of maps with rank at most \(s-2\) has codimension
\[
 2(N-s+2)=2(g-1)>g,
\]
so a general map has no such points.

More explicitly, on
\[
 X=A\times\mathbf P^{s-1}
\]
the matrix gives a section of \(E_m\boxtimes\mathcal O(1)\), of rank \(N\), on a variety of dimension \(N+2\). Its general zero scheme is smooth of dimension two: first-jet generation makes the universal singular-zero condition have codimension at least \(\dim X+1\) in the space of point-and-section pairs. This argument works in every characteristic. At a zero the kernel line of \(\phi\) is unique, because the larger rank drop was excluded. Therefore the zero scheme projects isomorphically to a closed surface \(S\subset A\). This is a genuine embedding, not merely a generically finite surface map.

Pushing forward its top Chern class along \(X\to A\) selects the coefficient of \(h^{s-1}\), where \(h=c_1(\mathcal O(1))\), and gives
\[
 [S]=c_{N-s+1}(E_m)=c_r(E_m).                                 \tag{8.3}
\]
Its trace form therefore avoids \(Z\) for the chosen sufficiently large \(m\).

### 8.3 Uniform vanishing and the Picard group scheme

For every \(P\in\operatorname{Pic}^0(A)\), consider the Koszul resolution of the ideal of \(S\) in \(X\), twisted by the pullback of \(P\). Its terms, indexed by \(1\le j\le N\), are
\[
 K_j=\Lambda^jE_0^*\otimes H^{-jm}\otimes P
          \ \boxtimes\ \mathcal O(-j).
\]
On \(A\), Serre duality (\(\omega_A=\mathcal O_A\)) and uniform Serre vanishing over the proper parameter scheme \(\operatorname{Pic}^0(A)\) imply
\[
 H^a(A,\Lambda^jE_0^*\otimes H^{-jm}\otimes P)=0
 \quad(a<g)
\]
for all \(P\) and all the finitely many \(j\), once \(m\) is large. Uniformity follows by applying relative Serre vanishing to the Poincaré line bundle on \(A\times\operatorname{Pic}^0(A)\).

On \(\mathbf P^{s-1}\), \(\mathcal O(-j)\) has no cohomology unless \(j\ge s\), in which case only degree \(s-1\) can occur. Künneth therefore puts all possible cohomology of \(K_j\) in degree \(g+s-1=N+2\). In the resolution
\[
 0\longrightarrow K_N\longrightarrow\cdots\longrightarrow K_1
 \longrightarrow I_S\otimes P\longrightarrow0,
\]
a contribution to \(H^i(I_S\otimes P)\) would require degree \(i+j-1=N+2\). Since \(j\le N\), this forces \(i\ge3\). Consequently
\[
 H^i(X,I_S\otimes P)=0\quad(i=0,1,2).                          \tag{8.4}
\]

Taking \(P=\mathcal O\) shows \(H^0(S,\mathcal O_S)=k\) and
\(H^1(A,\mathcal O_A)\cong H^1(S,\mathcal O_S)\). Thus \(S\) is connected; being smooth, it is geometrically integral. For every \(P\), (8.4) also gives
\[
 H^0(S,P|_S)=H^0(A,P).
\]
A nontrivial algebraically trivial line bundle on an abelian variety has no global section. Therefore the restriction homomorphism
\[
 f:\operatorname{Pic}^0(A)\longrightarrow\operatorname{Pic}^0(S)
\]
has no nontrivial geometric point in its kernel. Its differential is an isomorphism by the \(H^1(\mathcal O)\) calculation. The image has dimension \(g\), while the target has tangent dimension \(g\), so the target is smooth of dimension \(g\) and \(f\) is surjective. Its kernel is finite étale because its tangent space is zero. It has only the identity geometric point, so the kernel is trivial. Hence \(f\) is an isomorphism of the entire connected group schemes, not just of their reduced parts.

Dualizing identifies \(\operatorname{Alb}(S)\) with \(A\). After fixing a point and translating, the inclusion \(S\hookrightarrow A\) is its Albanese morphism. The construction is preserved over algebraically closed extensions. Over \(\overline{\mathbf F}_p\), all the finitely many choices descend to some finite extension, because a nonempty open set of section choices has a point over that algebraic closure.

## 9. Domination by a liftable variety

Let \(S\hookrightarrow A\) be a smooth projective surface with \(\operatorname{Alb}(S)=A\), \(\dim A=g\), and trace form outside \(D_g\). I prove
\[
 Y\dashrightarrow S\ \text{dominant and }Y\text{ smooth proper liftable}
 \quad\Longrightarrow\quad b_1(Y)\ge2g+2.                     \tag{9.1}
\]
The argument is unchanged over an algebraically closed extension.

The composite rational map \(Y\dashrightarrow A\) extends to a morphism by the extension theorem for rational maps from a smooth variety to an abelian variety. Since its image lies in the closed subvariety \(S\) on a dense open, it factors through a dominant proper morphism \(Y\to S\). Dominance induces a surjection on Albanese varieties, so \(b_1(Y)\ge2g\). First Betti numbers of smooth proper varieties are twice the dimensions of their reduced Picard varieties, hence even.

Suppose for contradiction that \(b_1(Y)=2g\). Then
\[
 H^1(A,\mathbf Q_\ell)\cong H^1(S,\mathbf Q_\ell)
                    \cong H^1(Y,\mathbf Q_\ell).
\]
Since these degree-one classes factor through a surface,
\[
 \Lambda^5H^1(Y,\mathbf Q_\ell)\longrightarrow
 H^5(Y,\mathbf Q_\ell)
\]
is zero. A smooth proper mixed-characteristic lift preserves this cup algebra by smooth proper base change. Descend its characteristic-zero geometric fibre to a finitely generated field and embed that field in \(\mathbf C\). Comparison then gives the same vanishing on a smooth proper complex algebraic variety \(Y_{\mathbf C}\).

Its Albanese image has dimension at most two. To see this without assuming that \(Y_{\mathbf C}\) itself is projective, take a smooth projective birational model by Chow's lemma and characteristic-zero resolution. If the Albanese image had dimension at least three, three invariant holomorphic one-forms would pull back with a nonzero wedge \(\eta\). On the projective model, Hodge positivity gives
\(\eta\wedge\bar\eta\ne0\) in \(H^6\), after pairing with a suitable ample power. This is a sixfold cup product of degree-one classes, contradicting the preceding fivefold-cup vanishing and its pullback. The Albanese and \(H^1\) are unchanged by this birational modification.

It follows that the \(g\)-dimensional subspace
\[
 F^1H^1(Y_{\mathbf C},\mathbf C)=H^{1,0}(Y_{\mathbf C})
\]
has zero triple cup product in \(H^3(Y_{\mathbf C},\mathbf C)\): all its one-forms come from the Albanese, whose image has dimension at most two. Existence of such a \(g\)-plane is a polynomial incidence condition defined over \(\mathbf Q\) in Betti cohomology. A complex point gives an algebraic-closure point, which may be transported to \(\overline{\mathbf Q}_\ell\), then through comparison and smooth proper base change. Thus \(H^1(Y,\overline{\mathbf Q}_\ell)\) contains a \(g\)-plane \(U\) with zero triple cup product.

Pullback \(H^3(S)\to H^3(Y)\) is injective. For completeness, take a smooth projective alteration of a projective modification of \(Y\), cut it by general sufficiently ample hypersurfaces to obtain a smooth projective surface dominating \(S\) generically finitely, and apply the trace identity \(f_*f^*=\deg(f)\). The degree is nonzero in \(\mathbf Q_\ell\), including for an inseparable generically finite map. Injectivity of the composite implies injectivity of the original pullback.

Transporting \(U\) back to \(H^1(A)\), its triple cup product is therefore zero already on \(S\). Pairing with any fourth degree-one class gives
\[
 t_S(\Lambda^3U\wedge H^1(A))=0,
\]
contradicting \(t_S\notin D_g\). This proves (9.1). Taking \(Y=S\) proves nonliftability, and the same proof over every algebraically closed extension proves the stated extension-stable assertion.

The standard inputs in this geometric argument are smooth proper base change, comparison and pure Hodge theory for smooth proper complex algebraic varieties, resolution in characteristic zero, alterations in positive characteristic, and the rational-map extension theorem for abelian targets. They are used at their usual stated scopes. No resolution of arbitrary positive-characteristic varieties is assumed.

## 10. Independent computation, adverse controls and reproducibility

The delivered independent program is in
\[
 \texttt{deliverables/code/nonliftable\_surfaces/independent\_newton/}.
\]
It enumerates the eight and thirteen polygons from admissible denominator multiplicities, rather than importing a supplied list. It records all 228 full-space dimension vectors and all 228 divisor-space dimension vectors. For each of the 456 rows, it counts actual allowed four-subsets with at least three chosen \(U\)-indices and checks equality with formula (2.4).

Actual results:

- one affirmative fourfold polygon;
- seven affirmative and six negative fivefold polygons;
- five affirmative fivefold polygons for the divisor-generated span;
- four equality patterns retained in the exceptional positive polygon;
- every direct rank equals the multinomial rank.

The deterministic output is 108,634 bytes, SHA-256
\[
 \texttt{4d718e0988f6fbc33875ab7bda2e8de1ca70b53f521b2eedb3ce8b5b1e00a442}.
\]
The main execution and two fresh-directory executions passed: the checker was rerun with only its delivered program and cases.json, and the delivered replay driver was itself run from a fresh directory containing only the delivered checker, cases, driver and requirements. The driver creates a further fresh checker directory and records its actual path. Exit codes were zero and stderr empty. All commands, actual temporary paths, input/output hashes and timestamps are in REPLAY.json. The script uses only the Python standard library. The replay record's SHA-256 is
\[
 \texttt{fb78bd412ddbd5beb5c4633feabd013bca55fa79dd9d1f9df26b6c923d948bfe}.
\]

The following failed shortcuts are explicitly rejected:

1. **Nonpositive gap implies a negative answer.** False: §7.3 has minimum gap zero but an affirmative answer. Its four problematic families impose fixed coefficient hyperplanes.
2. **All Tate classes are divisor-generated.** False for the two mixed-third positive spaces: dimensions \(30\ne28\) and \(50\ne46\), with opposite obstruction outcomes.
3. **A particular variety's Tate space is determined by slopes.** Not asserted. Slopes give an upper bound; equality is proved only for the explicit maximally related product.
4. **A slope decomposition is automatically a \((2,2)\) splitting.** False in the mixed-third fourfold case. The simultaneous normal form in §6.5 is needed.
5. **Properness of the Grassmannian permits discarding nonstable planes without proof.** The one-parameter degeneration in §2 supplies that proof.
6. **A scalar-extended Tate vector is automatically a rational cycle.** The finite spanning set and rational-density step in §4 supply the missing descent.
7. **A smooth surface with the right reduced Picard variety suffices.** The uniform twisted Koszul vanishing in §8 proves the whole group-scheme isomorphism.
8. **A smooth proper lift is automatically projective.** Not used; §9 takes a projective birational model only after passing to characteristic zero.
9. **One may ignore \(p=2\) or denominator multiples of \(p\).** Formula (4.1), Honda–Tate indices and the determinantal construction work in all characteristics; the auxiliary polynomial has distinct roots modulo every \(p\).
10. **Older search snippets determine the December 2026 conjecture status.** Rejected by the actual current primary statements and the explicit withdrawn-preprint check.

These finite computations do not implement the general Gröbner algorithm, prove the deep Tate theorem, certify a proof assistant kernel, or replace the geometric proofs. Their exact scope is the exhaustive finite incidence arithmetic and the stated adverse controls.

## 11. Source-use and literature boundary

The following independently found primary sources support the named imports and current-status assertions. Exact downloaded PDF hashes and URLs, where saved, are in record/independent_newton_sources/DOWNLOADS.json. Third-party PDFs and their extractions are stored outside deliverables under /tmp/audit_geometry_inputs/sources/independent_newton/. Search snippets and secondary catalogues were used only to discover primary sources, not as the proof of a theorem.

- Milne, J. S. (1999). *Lefschetz motives and the Tate conjecture*. Compositio Mathematica, 117(1), 45–76. Author version: https://jmilne.org/math/articles/1999bP.pdf . Theorem7.1 and Propositions7.3–7.4, author PDF pp.25–28; the author's corrections at https://www.jmilne.org/math/articles/add/1999b.pdf were also inspected. The no-pointwise-Hodge-lift warning and the distinction between the theorem and an overoptimistic introductory category-construction claim are respected.
- Milne, J. S. (2026, December 5). *On the Hodge, Tate, and standard conjectures for abelian varieties*. https://www.jmilne.org/math/xnotes/HTS.pdf . Theorems2.1/3.1 and §§3.4–3.5. This is the current primary confirmation of the all-dimensional finite-field Tate input, with its CM-Hodge dependence explicit.
- OpenAI. (2026, October 6). *The rational Hodge conjecture for CM abelian varieties*. https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf . Theorem1.1 and Corollary8.3; its primary README confirms author, date and revision. The theorem is imported, not claimed as independently rederived here, and no Lean scope or kernel certification is asserted.
- van Hoften, P., & Sempliner, J. (2026). *The Hodge Conjecture for CM abelian varieties* (Hexagon2610.00259v2). https://hexagonmath.org/2610.00259v2 ; PDF https://hexagonmath.org/pdf/2610.00259v2 . TheoremI, §1.1.3 and the proof overview were independently read. The page identifies this as the current v2 and explicitly credits the preceding OpenAI result.
- Oort, F. (2007 course manuscript). *Abelian varieties over finite fields*. https://math.nyu.edu/~tschinke/books/finite-fields/final/05_oort.pdf . Honda–Tate Theorem1.2; division-algebra dimension/invariant Theorem5.4, PDF pp.12–13; supersingularity equivalence §21.20, PDF p.61. These are standard deep inputs, with the particular construction and eigenvalue-relation calculation proved explicitly in §4.
- Li, N. (2026). *The Tate conjecture for powers of abelian fourfolds and the Hodge conjecture for powers of CM fourfolds* (arXiv2609.27916v2). https://arxiv.org/abs/2609.27916 . The actual current page records withdrawal on October8,2026. Recorded as a rejected foundation, not a supporting theorem.

This was a bounded independent current-literature check needed to prove the assigned statements, not a claim of exhaustive novelty review of the later full manuscript. The general smooth-realization argument and exterior algebra were formed independently from the packet. The numerical source claims were not substituted for proofs of algebraicity or geometric realization.

## 12. Acceptance scope

Statement9: all three conditions equivalent; the arbitrary-field and geometric-Tate negative assertions hold; the smooth realization and the specialized \(b_1\ge10\) domination clause are proved.

Statement11: all thirteen polygons exhausted; seven affirmative, six negative; both thirds-plus-ordinary positive cases retain the full-Tate input; prescribed isogeny-class realization, whole Picard scheme, \(b_1\ge12\), absence of a supersingular factor in the specified polygon and dimension-five minimality are proved.

Statement12: an exact finite rational elimination test is supplied for every polygon and for an individual Frobenius polynomial; its answer is characteristic-independent and attained by the explicit Honda–Tate product; the divisor-generated restriction is exact without the new full-Tate theorem. The literal single-product interpretation has an explicit parallel parameter test.

No mathematical counterexample to the assigned statements was found. The report's independence is a same-model statement-only independence boundary, not human checking, different-model verification, or recursive reproof of the deep imported theorems.

