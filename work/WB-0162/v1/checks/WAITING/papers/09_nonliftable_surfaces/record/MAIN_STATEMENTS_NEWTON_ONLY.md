# Protected statement-only packet: paper09

Prepared from original statements, with neutral definitions only. The worker must not read the original proof, draft, notes, programs, or other workers' proof reports until the independent report is frozen with its hash. This is a same-model independent re-proof, not human or formal verification.

Definitions: k is algebraically closed, a variety is geometrically integral, and b_1 denotes rational ell-adic first Betti number for ell invertible in k. A smooth proper lift means a smooth proper scheme over a mixed-characteristic discrete valuation ring with the specified special fibre. Supersingular means isogenous over the algebraic closure to a power of a supersingular elliptic curve. Pic^0 means the whole connected Picard group scheme. An Albanese embedding is the Albanese morphism after choosing an origin.

For a finite-dimensional vector space V over an algebraically closed field of characteristic zero, D_r(V) consists of t in exterior^4 V^* for which some r-dimensional U in V satisfies t(exterior^3 U wedge V)=0. A split four-form on a 2g-dimensional V is one of bidegree (2,2) for some decomposition V=V_+ directsum V_- into g-dimensional spaces. Z_{2,2}(V) is the Zariski closure of these split forms. For an abelian g-fold A and an algebraic surface class alpha in H^{2g-4}(A,Q_ell(g-2)), its trace form is (v1,v2,v3,v4) -> integral_A alpha v1 v2 v3 v4. A geometric Tate class is fixed by a suitable power of Frobenius after the standard Tate twist. A symmetric admissible Newton polygon is the slope multiset of a principally quasi-polarizable isocrystal of height 2g: slopes in [0,1], symmetric under lambda -> 1-lambda, with the multiplicity of a reduced slope c/d divisible by d.

The fivefold existence question is: does some abelian fivefold of that polygon carry an algebraic surface class whose trace form lies outside D_5? Missing slopes have multiplicity zero, and every displayed noncentral slope has its dual with the same multiplicity.

The mathematical date is December 2026. Verify current primary literature where needed; do not assume a conjecture's historical status settles its present status. The packet supplies no author proofs or source hints.

## Original formal statement 9

\begin{theorem}\label{thm-surface-newton-fourfold}
Let $A$ be an abelian fourfold over an algebraically closed field of characteristic $p>0$, and let $\ell\ne p$. The following are equivalent:
\begin{enumerate}
\item $A$ is supersingular.
\item Some rational algebraic surface class on $A$ has trace four-form outside $D_4(H^1(A,\overline{\Q}_\ell))$.
\item Some rational algebraic surface class on $A$ has trace four-form outside $Z_{2,2}(H^1(A,\overline{\Q}_\ell))$.
\end{enumerate}
In (2) one can take a smooth surface with the Picard and domination conclusions of Theorem~\ref{thm-prescribed-albanese}. Over $\overline{\mathbf F}_p$ the inclusion in $Z_{2,2}$ for nonsupersingular fourfolds holds for every geometric Tate four-form.
\end{theorem}

## Original formal statement 11

\begin{theorem}\label{thm-surface-newton-fivefold}
In each characteristic $p>0$ the following list gives all thirteen possibilities. In every affirmative case one can prescribe the Albanese fivefold within at least one isogeny class over $\overline{\mathbf F}_p$ and realize the obstruction by a smooth surface with the same connected Picard scheme. Any liftable smooth proper variety dominating this surface rationally has $b_1\ge12$. In each negative case the trace four-form of every algebraic surface class on every abelian fivefold of the indicated polygon belongs to the closure of the split forms, over any algebraically closed field of characteristic $p$.
\[
\begin{array}{lll}
\text{lower slopes shown}&\text{remaining pairs}&\text{existence}\\ \hline
0^b& (1/2)^{2(5-b)} &\text{yes for }0\le b\le3,\ \text{no for }b=4,5\\
(1/3)^3 &\text{two, ordinary or central}&\text{yes}\\
(1/4)^4 &\text{one, ordinary or central}&\text{no}\\
(1/5)^5\ \text{or }(2/5)^5 &\text{none}&\text{no}.
\end{array}
\]
In particular the polygon $0^2,(1/3)^3,(2/3)^3,1^2$ gives smooth nonliftable surfaces whose Albanese varieties have no supersingular isogeny factor. Dimension five is the smallest possible for this phenomenon as detected by the trace four-form.
\end{theorem}

## Original formal statement 12

\begin{theorem}\label{thm-surface-computable-newton}
For every symmetric admissible Newton polygon of height $2g$, there is a finite test over the rational numbers for the existence, in that stratum, of an abelian variety with an algebraic surface class whose trace form lies outside $D_g$. The answer is the same in every characteristic. In the affirmative case an explicit product of Honda--Tate isogeny classes in that characteristic admits such a smooth surface with the prescribed Albanese map and connected Picard scheme. There is also a finite test for the same question on an individual abelian variety over a finite field given its Frobenius polynomial. The polygon test restricted to products of divisors is unconditional and also exact for that restricted question.
\end{theorem}

## Statement 1, supplied only to resolve its reference in statement 9

\begin{theorem}\label{thm-prescribed-albanese}
Let $k$ be algebraically closed of characteristic $p>0$. Suppose that an abelian variety $A/k$ is isogenous to $B\times C$, where $B$ is supersingular of dimension $a$, $C$ has dimension $b$, and $a\ge4$. Put $g=a+b$. There is a smooth connected projective surface $i:S\hookrightarrow A$ for which
\[
 i^*:\Pic^0_{A/k}\ \xrightarrow{\;\sim\;}\ \Pic^0_{S/k}
\]
is an isomorphism of group schemes. Up to translation, $i$ is its Albanese morphism. Over every algebraically closed extension of $k$, any smooth proper variety admitting a smooth proper lift and a dominant rational map to $S$ has $b_1\ge4a+2b-6$. In particular $S$ has no lift over such an extension.
\end{theorem}
