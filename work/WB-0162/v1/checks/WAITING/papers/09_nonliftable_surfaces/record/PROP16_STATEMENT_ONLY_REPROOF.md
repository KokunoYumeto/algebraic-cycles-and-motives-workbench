# Paper09: independent statement-only re-proof of original Proposition 16

**Checker:** /root/recover_archive, GPT-6 Astra Pro; inherited effort setting, exact value not exposed by the runtime. **Date:** 7 December 2026 UTC. Exact freeze time and SHA-256 are in PROP16_STATEMENT_ONLY_FREEZE.json.

## Exposure and statement

The parent supplied only the following additional statement in chat, after assigning the Newton packet: for an \(n\)-dimensional vector space \(V\), \(n\ge8\), over an algebraically closed characteristic-zero field and any \(t\in\Lambda^4V^*\), every codimension-three subspace \(W\) contains a three-plane \(P\) such that \(t(\Lambda^3P\wedge V)=0\); two such planes can be chosen disjoint; consequently \(t\) is the pullback of a \((2,2)\)-form on \(H_+\oplus H_-\), with \(\dim H_\pm=n-3\) and an injective map from \(V\). For real \(V,t\), the complex construction may have conjugation exchange the two factors, with a real extending form.

Before this report froze I read no paper09 draft, original proof, notes, supplied program, root proof report or another worker's proof. My other allowed paper09 input consisted of the statement-only Newton packet SHA33f3bd8cf2f0f2aff44dbf1a21cdb4d6e52d91a50a5776bfd109b9cdc5b7c7a3 and, after this proof was formed, the parent's statement-only request concerning nonconical density of smooth Picard-preserving surfaces. No proof or mechanism hint accompanied either additional statement. The proof here was derived directly from the additional statement. It does not import a proof from a public manuscript.

**Verdict: all clauses are proved.** The proof of the real clause needs a component-and-density argument; merely producing two unrelated complex planes would not suffice.

## 1. Universal incidence for a fixed codimension-three subspace

Fix \(W\subset V\), \(\dim W=m=n-3\ge5\), and set \(G=\operatorname{Gr}(3,W)\). For \(P\in G\), evaluation of a four-form on three vectors in \(P\) gives a vector in
\[
 E_P=(\Lambda^3P)^*\otimes(V/P)^*.
\]
It factors through \(V/P\) by alternation. These spaces form a vector bundle \(E\) of rank \(n-3=m\) on \(G\). Evaluation
\[
 \Lambda^4V^*\otimes\mathcal O_G\longrightarrow E
\]
is surjective: extend a basis of \(P\) to \(V\), and assign the coefficients with precisely those three \(P\)-indices and a fourth complementary index.

Therefore the universal zero incidence
\[
 I=\{(t,P):t(\Lambda^3P\wedge V)=0\}
 \subset \Lambda^4V^*\times G
\]
is the total space of a vector bundle over the smooth irreducible variety \(G\). Its projection \(\pi:I\to\Lambda^4V^*\) is proper, since \(G\) is projective.

It suffices to find one point \((t,P)\) where the derivative of the section in the \(P\)-directions is surjective onto \(E_P\). At such a point any first-order change of \(t\) can be offset by a change of \(P\), so \(d\pi\) is surjective. A morphism between these smooth varieties is then smooth at the point, hence dominant. Its proper image is closed, so dominance makes its image the entire affine form space. This establishes existence for every form, including degenerate forms; dimension expectation alone is not being used as existence.

## 2. A full-rank derivative in every required dimension

Choose
\[
 W=P\oplus Q,\qquad V=P\oplus Q\oplus Z,
\]
with \(\dim P=3\), \(\dim Q=k=n-6\ge2\), and \(\dim Z=3\). A Grassmannian neighbourhood of \(P\) consists of graphs of
\[
 L:P\longrightarrow Q,
\]
so the tangent space is \(\operatorname{Hom}(P,Q)\), of dimension \(3k\). The target is naturally \(Q^*\oplus Z^*\), up to the fixed one-dimensional volume factor, and has dimension \(k+3\).

Choose dual basis \(p_1^*,p_2^*,p_3^*\) on \(P\). The part of \(t\) in
\(\Lambda^2P^*\otimes\Lambda^2Q^*\) is equivalent to three alternating forms \(\beta_1,\beta_2,\beta_3\) on \(Q\). Differentiating
\(t(p_1+L_1,p_2+L_2,p_3+L_3,q)\) gives, with signs absorbed into the \(\beta_i\),
\[
 D_Q(L_1,L_2,L_3)=\sum_{i=1}^{3}\iota_{L_i}\beta_i
       \quad\text{in }Q^*.                                   \tag{2.1}
\]
Choose the forms so their contraction images span \(Q^*\).

- If \(k\) is even, choose \(\beta_1\) nondegenerate and \(\beta_2=\beta_3=0\).
- If \(k\) is odd, then \(k\ge3\). Choose two rank-\((k-1)\) alternating forms with distinct one-dimensional radicals. Their contraction images are distinct hyperplanes, whose sum is \(Q^*\); take \(\beta_3=0\).

Thus \(D_Q\) is surjective and its kernel has dimension \(2k\ge4\).

The independent components of \(t\) in
\[
 \Lambda^2P^*\otimes Q^*\otimes Z^*
\]
give an arbitrary linear map
\[
 D_Z:\operatorname{Hom}(P,Q)\longrightarrow Z^*.               \tag{2.2}
\]
Indeed for each fixed basis vector of \(Z\), its three groups of coefficients pair independently with \(L_1,L_2,L_3\). Choose these three linear functionals so that their restrictions to \(\ker D_Q\) are independent. This is possible because that kernel has dimension at least four. Then
\[
 (D_Q,D_Z):\operatorname{Hom}(P,Q)\longrightarrow Q^*\oplus Z^*
\]
is surjective.

Every chosen component of \(t\) contains exactly two \(P\)-coordinates. It follows that \(t(\Lambda^3P\wedge V)=0\) at the initial plane, as required for the point of \(I\). The two kinds of coefficients are independent, so selecting \(D_Z\) does not spoil (2.1). The surjective derivative completes the proof in §1.

For the borderline \(n=8\), take \(Q=\langle q_1,q_2\rangle\) and \(\beta_1=q_1^*q_2^*\). The two coordinates of \(L_1\) map onto \(Q^*\); select three of the four coordinates of \(L_2,L_3\) for \(Z^*\). This explicitly gives a rank-five derivative from a six-dimensional tangent space. It checks the smallest permitted dimension without appealing to a generic high-dimensional count.

## 3. Two disjoint planes

Find one such plane \(P_1\) by §§1–2. Choose a vector-space complement \(W_2\) of \(P_1\), which has codimension three. Applying the just-proved assertion to \(W_2\) gives \(P_2\subset W_2\) with the same triple-annihilation property. Then
\[
 P_1\cap P_2=0.
\]
This step is valid for each individual form, not merely a generic one.

## 4. Extending to a split four-form

Put
\[
 H_+=V/P_1,\qquad H_-=V/P_2,\qquad
 j(v)=(v\bmod P_1,\ v\bmod P_2).
\]
The two planes are disjoint, so \(j\) is injective, and both quotient dimensions are \(n-3\).

Choose \(V=P_1\oplus P_2\oplus R\). The conditions
\(t(\Lambda^3P_i\wedge V)=0\) mean exactly that every coordinate monomial of \(t\) contains at most two \(P_1\)-coordinates and at most two \(P_2\)-coordinates. On the other hand,
\[
 H_+^*=\operatorname{Ann}(P_1)=P_2^*\oplus R^*,\qquad
 H_-^*=\operatorname{Ann}(P_2)=P_1^*\oplus R^*.
\]
A monomial containing \(a\le2\) coordinates from \(P_1^*\) and \(b\le2\) from \(P_2^*\) can be obtained from a \((2,2)\)-monomial: assign its \(P_1\)-coordinates to \(H_-^*\), its \(P_2\)-coordinates to \(H_+^*\), and divide its \(4-a-b\) distinct \(R\)-coordinates into \(2-a\) assigned to the former factor and \(2-b\) to the latter. These numbers are nonnegative and have the correct sum. Adjust the wedge-order sign.

Doing this for each monomial proves that
\[
 j^*:\Lambda^2H_+^*\otimes\Lambda^2H_-^*
       \longrightarrow\Lambda^4V^*
\]
has image exactly the forms with the two triple-annihilation conditions. Thus a \((2,2)\)-extension of \(t\) exists. No claim that \(t\) itself is split on the original \(V\) is made.

## 5. Conjugate disjoint planes for a real form

Now let \(V_{\mathbf R},t_{\mathbf R}\) be real and complexify. Let
\[
 X_t=\{P\in\operatorname{Gr}(3,V_{\mathbf C}):
                  t(\Lambda^3P\wedge V_{\mathbf C})=0\}.
\]
It is a projective variety, stable under complex conjugation, with finitely many irreducible components \(X_1,\ldots,X_s\).

For each component, consider the incidence of \(P\in X_i\) and codimension-three \(W\) containing \(P\). Its projection to \(\operatorname{Gr}(n-3,V_{\mathbf C})\) has closed image. By §§1–2 the union of these finitely many images is the entire irreducible Grassmannian. At least one component, say \(X_0\), must therefore have the following property:

> For every codimension-three \(W\), some \(P\in X_0\) is contained in \(W\).

Its conjugate component \(\bar X_0\) has the same property. Choose any \(P\in X_0\) and a complement \(W\) of \(P\). There is \(Q\in\bar X_0\) contained in \(W\), so \(P\cap Q=0\). Therefore disjointness defines a nonempty Zariski-open subset
\[
 O\subset X_0\times\bar X_0.
\]

The conjugation graph
\[
 \Gamma=\{(P,\bar P):P\in X_0\}
\]
is Zariski dense in \(X_0\times\bar X_0\). Here is a justification avoiding an unproved assertion about real points. At a smooth point of \(X_0\), choose local holomorphic coordinates \(z\); the conjugate component has coordinates \(w\). A regular function on a product affine neighbourhood is holomorphic in \((z,w)\). If it vanishes on \(w=\bar z\), its power series in \(z\) and \(w\) vanishes after substituting \(w=\bar z\). Independence of the real-analytic monomials \(z^\alpha\bar z^\beta\) forces every coefficient to vanish. It therefore vanishes on a product analytic neighbourhood and, by irreducibility, algebraically. This proves the claimed density. The zero-dimensional case of the density statement is immediate.

Consequently \(\Gamma\) meets \(O\). We obtain a plane \(P\) with
\[
 P\cap\bar P=0
\]
and the required triple-annihilation property. This is stronger than the unrelated disjoint-pair conclusion of §3 and is the necessary point for the real clause.

Set \(H_+=V_{\mathbf C}/P\) and \(H_-=V_{\mathbf C}/\bar P\). Conjugation exchanges these quotients and \(j\) is conjugation-equivariant. Take any extension \(T\) from §4 and replace it by
\[
 T_{\mathbf R}=\tfrac12(T+\bar T),
\]
where the conjugation includes the exchange of the two factors. It preserves bidegree \((2,2)\), and \(j^*T_{\mathbf R}=t_{\mathbf R}\) after complexification. Thus the extension is real on the fixed real form of \(H_+\oplus H_-\), as claimed. Swapping two degree-two blocks has sign \(+1\), so no hidden sign occurs in this averaging.

## 6. Extremes and rejected shortcuts

- The threshold \(n=8\) is necessary for the statement about every codimension-three \(W\). At \(n=7\), take a four-dimensional \(W\) and a four-form whose restriction to \(W\) is a volume form. Every three-plane in \(W\) has some fourth vector with nonzero evaluation; the required plane does not exist.
- Mere dimension count of a zero scheme would not establish nonemptiness. The full-rank differential at an actual zero plus properness establishes surjectivity for all forms.
- Two arbitrary complex disjoint planes do not automatically form a conjugate pair. The universal component and density argument in §5 supplies the extra step.
- Averaging before obtaining conjugate kernels would not produce the required real quotient decomposition. Here the quotient factors are already exchanged by conjugation.
- The extension need not be unique. Only existence and the prescribed dimensions are asserted and proved.
- No numerical experiment, third-party proof, current-draft argument or formal verification was used for this result.

All clauses of the supplied Proposition16 are therefore independently proved at the stated dimension and field scope. This report is frozen separately from the Newton report so that the later additional statement and its exposure boundary remain explicit.

