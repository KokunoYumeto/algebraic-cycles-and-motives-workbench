# Separate independent partial check: the height-zero elliptic-cylinder lemma

## Identity, isolation, logical freeze

Checker: **GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime).**

This is a separate auxiliary record. It does not modify the logically frozen H/I reconstruction.

Statement-only input was delivered by /root/p01_elliptic_fresh after the H/I logical freeze. No J manuscript, proof, audit record, or other agent's derivation was read. The parent later reported that the principal independent checker had completed another mechanism, without transmitting that mechanism, and requested that this auxiliary attempt freeze its current boundary.

An automated web search unexpectedly returned an abstract snippet for an unrelated 2026 Picard/birational-invariance paper on hexagonmath.org. The page was not opened, no proof was viewed, and nothing from it was used. This incidental exposure was promptly disclosed to the parent. Subsequent queries excluded that site. It occurred after the H/I logical freeze and the parent's complete H/I check.

Logical freeze timestamp: **2026-12-06 22:53:58 UTC**. The complete text is retained in tool state. The workspace is offline; this is not a claim that the requested local file or a SHA256 receipt has already been saved. No remote artifact was created.

## 1. Statement tested and verdict

Let U be smooth integral affine of finite type over a finite field k of characteristic p, let K=k(U), and let E/U be an elliptic scheme with j(E) not in K^p. Supersingular fibers are allowed. Put

M = ker[H^1_et(U x A^1,E) -> H^1_et(U,E)]

using evaluation at t=0. The proposed conclusions are

(1) intersection over n of p^n M = 0;

(2) dim_Fp((p^n M)[p]/(p^(n+1) M)[p]) = aleph_0 for every finite n.

Countability and p-primary torsion of M were permitted inputs.

**Verdict of this auxiliary attempt: PARTIAL, NOT A PROOF OR A DISPROOF.** I obtained elementary reductions, a finite-level symbol calculation under explicit field-level hypotheses, and precise checks of two tempting false shortcuts. I did not establish the higher-height obstruction or the global realization needed for the proposed conclusions. No counterexample under the stated j hypothesis was found. This status is independent of the parent's report that another checker has a full mechanism.

## 2. Elementary reductions proved without additional geometry

For any p-primary group M put H_n=(p^n M)[p]. Then

H_n = p^n(M[p^(n+1)]).

Indeed, p^n y in M[p] implies p^(n+1)y=0, and the converse is immediate.

Moreover,

p^omega M=0 if and only if intersection over n of H_n=0.

For the nontrivial direction, take a nonzero x of order p^r in the intersection of p^n M. Then p^(r-1)x is a nonzero element of every H_n. Thus it suffices to control the order-p classes that admit arbitrarily many p-divisions.

Countability gives the upper bound u_n(M) <= aleph_0, but not a lower bound. Infinitude of every H_n does not imply infinitude of H_n/H_(n+1). The difference between these statements is a genuine gate.

A useful invariance for ordinary restriction is also elementary: if an injective homomorphism M -> N is available, p^omega N=0 implies p^omega M=0. Merely knowing that divisibility of a class can be tested after a finite extension would require proof; it is not assumed here.

## 3. A conditional finite-level computation over a field

This section is an independently proved algebraic reduction under the hypotheses explicitly stated here. It is not asserted to settle the passage from the original U to such data.

Let F be a characteristic-p field, let E/F be an elliptic curve, and fix r>=1. Assume that the connected-etale sequence at level r has chosen identifications

0 -> mu_(p^r) -> E[p^r] -> Z/p^r -> 0,

and let b_r in F^*/F^(*)p^r be its extension parameter: the mu_(p^r)-torsor over 1 in the quotient. Since E[p^r] is killed by p^r, trivializing that torsor gives a splitting, so this parameter describes the extension in the category of p^r-killed commutative fppf sheaves. Its connecting map on H^1 is the cup product with b_r, up to the irrelevant common sign.

Write N_F=ker[H^1(A^1_F,E)->H^1(F,E)]. Every map A^1_F -> E extends to P^1_F by properness and is constant, since an elliptic curve has no rational curves. Thus E(F[t])=E(F), and the Kummer sequence identifies

N_F[p^r] = H^1(A^1_F,E[p^r])_0,

where subscript 0 denotes the kernel of evaluation at zero.

For mu_(p^r), the same relative H^1 vanishes: the units of F[t] are the constant units and Pic(F[t])=0. The projection/evaluation pair splits the cohomology complexes, so the exact sequence of the three coefficient sheaves remains exact on relative groups. Therefore

N_F[p^r] =
ker[H^1(A^1_F,Z/p^r)_0
        --cup b_r--> H^2(A^1_F,mu_(p^r))_0].

The flat Kummer sequence identifies the target with the relative p^r-torsion Brauer group because Pic(F[t])=0. Regularity of F[t] makes its Brauer group inject into that of F(t). Thus the displayed condition can be checked by the Artin-Schreier-Witt symbol over F(t).

The Artin-Schreier-Witt sequence and the filtration of W_r by additive groups give

H^1(A^1_F,Z/p^r)_0 =
W_r(F[t])_0 / (F_W-1)W_r(F[t])_0.

This quotient uses Witt addition, and F_W is the Witt Frobenius. Affine quasi-coherent vanishing justifies the cohomology calculation; perfectness of F is not assumed.

### 3.1. Explicit classes at any fixed level

Choose a representative b=b_r in F^*. For m>=1 prime to p, set

a_(r,m) = [b t^(p^r m)] in W_r(F[t]),

where square brackets denote a Teichmueller vector. The symbol identity

[[u],u)_(p^r)=0

and bilinearity in the multiplicative argument imply

[[b t^(p^r m)],b)_(p^r)=0,

because b t^(p^r m) differs from b by a p^r-th power in F(t). Hence a_(r,m) produces a class in N_F[p^r] under the conditional identifications above.

For compatible choices of the etale quotient at levels r and 1, multiplication by p^(r-1) reduces the Artin-Schreier-Witt character to its first coordinate. Its order-p image is represented by b t^(p^r m).

If b is not in F^p, these order-p characters are F_p-linearly independent as m ranges over positive integers prime to p. A nonzero finite linear combination has largest term c b t^(p^r m_0), c in F_p^*. It cannot be h(t)^p-h(t) plus a constant: a positive-degree Artin-Schreier coboundary has p-th-power leading coefficient, whereas cb is not a p-th power. (There is no rational-function escape: a rational h with h^p-h polynomial has no finite pole and hence is polynomial.)

Thus, under the displayed field-level hypotheses and b not in F^p, H_(r-1)(N_F) is infinite. This is a lower bound for H_(r-1), not for its quotient by H_r.

The symbol fact used here is Beli, Lemma 2.2(i), with the definition and cup-product interpretation in Proposition 1.1. These were checked directly in the author's arXiv text; no assertion about local class field theory or a perfect residue field is being substituted.

## 4. Gates not completed

The following points were not proved in this auxiliary attempt and must not be silently promoted to conclusions.

1. **Higher-height separation.** One needs to show that a fixed nonzero order-p relative character cannot have compatible zero-symbol lifts through arbitrarily many levels, or another argument proving the same fact. Producing the zero-symbol characters in Section 3 does not show that they have the exact claimed height. In particular it does not prove that the classes survive in H_n/H_(n+1).

2. **Uniform control of the elliptic extension data.** At an ordinary generic point, finite-level connected and etale factors can be trivialized after suitable separable field extensions, but this attempt did not supply a full compatible construction, nor prove from j(E) not in K^p the precise non-p-th-power condition on all the chosen extension parameters. These are plausible standard elliptic facts, but they were not checked at a sufficiently precise source locator here and are therefore left as gates.

3. **Global realization over U.** Finite-level classes constructed over an auxiliary function field need not automatically extend over U x A^1. Ordinary localization, clearing denominators, finite-etale descent, and behavior at supersingular fibers require arguments. None was supplied here that treats every U in the statement.

4. **Generic injectivity at the full stated scope.** Restricting torsors from a regular base to its generic field is a familiar route, but the higher-dimensional extension theorem for rational sections of abelian torsors was not re-proved or checked here. A curve-only valuative argument is insufficient for the original arbitrary dimension. This attempt does not cite that shortcut as a completed reduction.

One explored idea was to bound the height of an order-p Artin-Schreier polynomial by its t-degree through refined ramification or differential symbols. The necessary higher Witt-level estimate was not proved. Another explored idea used quotients of Weil restrictions along F(b^(1/p^r))/F. No required structure theorem for those unipotent quotients was established. These ideas are approach records, not lemmas.

## 5. Adversarial checks and false variants

### 5.1. Absence of a divisible subgroup is insufficient

Let G have generators x,y_1,y_2,... and relations

p x=0,   p^n y_n=x  (n>=1).

The element x is nonzero: sending x to 1/p and y_n to 1/p^(n+1) in Q_p/Z_p respects all relations. It belongs to p^n G for every n.

On the other hand,

G/<x> = direct sum over n>=1 of Z/p^n.

That direct sum has no nonzero divisible subgroup: any element has finite support, so sufficiently many p-divisions would force its nonzero coordinate in a fixed bounded cyclic group to vanish. The image of any divisible subgroup of G in this quotient is therefore zero. Such a subgroup would lie in finite <x>, so it is zero.

Consequently G is a countable reduced p-primary group with p^omega G nonzero. A proof that merely rules out divisible subgroups of M would not prove conclusion (1).

### 5.2. The condition on j cannot simply be dropped

Take U=A^1_k and E=A x U for a constant elliptic curve A/k. Pullback by the second projection U x A^1 -> A^1 embeds H^1(A^1_k,A) into H^1(U x A^1,E), since the projection has a section obtained by fixing a rational point of U.

Evaluation at t=0 sends that image through H^1(k,A)=0 (Lang). The permitted affine-line theorem therefore gives a divisible subgroup

direct sum of countably many Q_p/Z_p

inside M. Thus p^omega M is nonzero. Here j(E) lies in k and hence in K^p. This verifies that removing the non-p-th-power hypothesis produces an actual geometric false variant.

### 5.3. Imperfect fields cannot be replaced by perfect closures without accounting for the kernel

The parameter b in Section 3 becomes a p^r-th power after a suitable purely inseparable extension. The cup obstruction then vanishes, and the corresponding character group admits many more divisions. Any height calculation after such an extension must control what descended before the extension. The present partial computation deliberately keeps F imperfect.

## 6. Sources and approach origins

- **Beli, C.-N. (2018).** A representation theorem for the p^n torsion of the Brauer group in characteristic p. Author preprint, arXiv:1711.00980v3, 12 October 2018. https://arxiv.org/pdf/1711.00980. Section 1, Proposition 1.1, printed p. 5: symbol and cup product; Section 2, Lemma 2.2(i), printed pp. 6-7: Teichmueller symbol relation. Its Witt-vector definitions on printed pp. 2-3 were also checked. This is a primary author manuscript, not a claim of a located journal publication.

- **Gille, S., & Semenov, N. (2013).** On the Brauer group of the product of a torus and a semisimple algebraic group. Author version dated 4 July 2013. https://www.math.lmu.de/~geldhauser/publ/ComputationsBrGr.pdf. Introduction and Theorem 4.5 were inspected as background on wild polynomial Brauer groups. No theorem from this paper is needed for the partial results above.

- **DeMeyer, F. R. (1975).** The Brauer group of polynomial rings. Pacific Journal of Mathematics, 59(2), 391-400. https://msp.org/pjm/1975/59-2/pjm-v59-n2-p08-s.pdf. Introduction was inspected for possible polynomial-Brauer structure; no additional result from it is used as an unproved height estimate.

- The affine-line abelian-torsor theorem was already a permitted independent lemma in the H/I statement input and is used only for the false variant in Section 5.2. Lang's theorem was independently consulted during H/I.

The symbol route, the elementary filtration reduction, and the presentation of the reduced group with nonzero omega height were developed independently from the residual statement. No other agent's mechanism was received.

## 7. Reproducibility and precise boundary

This record contains no executable code, so there is no delivered code artifact requiring a clean-folder rerun. No computation is offered as mathematical proof.

This attempt neither certifies nor rejects the proposed elliptic-cylinder lemma. It proves the elementary reductions and the explicitly conditional finite-level calculation, identifies why they fall short, and supplies false-variant checks. The higher-height and global-extension gates remain open in this independent record even if another check later resolves them. Subsequent comparison belongs in a separate record.

When access returns, save this exact text to /workspace/scratch/26bba572f9b0/audit_work/records/p01_height_zero_aux_independent.md and create an actual SHA256 receipt. Keep the H/I frozen text unchanged.
