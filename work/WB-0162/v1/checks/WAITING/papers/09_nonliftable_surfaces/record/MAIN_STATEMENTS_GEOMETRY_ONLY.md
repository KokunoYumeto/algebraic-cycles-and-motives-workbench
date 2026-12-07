# Protected statement-only packet: paper09

Prepared from original statements, with neutral definitions only. The worker must not read the original proof, draft, notes, programs, or other workers' proof reports until the independent report is frozen with its hash. This is a same-model independent re-proof, not human or formal verification.

Definitions: k is algebraically closed, a variety is geometrically integral, and b_1 denotes rational ell-adic first Betti number for ell invertible in k. A smooth proper lift means a smooth proper scheme over a mixed-characteristic discrete valuation ring with the specified special fibre. Supersingular means isogenous over the algebraic closure to a power of a supersingular elliptic curve. Pic^0 means the whole connected Picard group scheme. An Albanese embedding is the Albanese morphism after choosing an origin.

For a finite-dimensional vector space V over an algebraically closed field of characteristic zero, D_r(V) consists of t in exterior^4 V^* for which some r-dimensional U in V satisfies t(exterior^3 U wedge V)=0. A split four-form on a 2g-dimensional V is one of bidegree (2,2) for some decomposition V=V_+ directsum V_- into g-dimensional spaces. Z_{2,2}(V) is the Zariski closure of these split forms. For an abelian g-fold A and an algebraic surface class alpha in H^{2g-4}(A,Q_ell(g-2)), its trace form is (v1,v2,v3,v4) -> integral_A alpha v1 v2 v3 v4. A geometric Tate class is fixed by a suitable power of Frobenius after the standard Tate twist. A symmetric admissible Newton polygon is the slope multiset of a principally quasi-polarizable isocrystal of height 2g: slopes in [0,1], symmetric under lambda -> 1-lambda, with the multiplicity of a reduced slope c/d divisible by d.

The fivefold existence question is: does some abelian fivefold of that polygon carry an algebraic surface class whose trace form lies outside D_5? Missing slopes have multiplicity zero, and every displayed noncentral slope has its dual with the same multiplicity.

The mathematical date is December 2026. Verify current primary literature where needed; do not assume a conjecture's historical status settles its present status. The packet supplies no author proofs or source hints.

## Original formal statement 1

\begin{theorem}\label{thm-prescribed-albanese}
Let $k$ be algebraically closed of characteristic $p>0$. Suppose that an abelian variety $A/k$ is isogenous to $B\times C$, where $B$ is supersingular of dimension $a$, $C$ has dimension $b$, and $a\ge4$. Put $g=a+b$. There is a smooth connected projective surface $i:S\hookrightarrow A$ for which
\[
 i^*:\Pic^0_{A/k}\ \xrightarrow{\;\sim\;}\ \Pic^0_{S/k}
\]
is an isomorphism of group schemes. Up to translation, $i$ is its Albanese morphism. Over every algebraically closed extension of $k$, any smooth proper variety admitting a smooth proper lift and a dominant rational map to $S$ has $b_1\ge4a+2b-6$. In particular $S$ has no lift over such an extension.
\end{theorem}

## Original formal statement 7

\begin{theorem}\label{thm-surface-two-three-factor}
The prescribed Albanese and Picard conclusions of Theorem~\ref{thm-prescribed-albanese} also hold if $A$ is isogenous to a product with any of the following factors:
\begin{enumerate}
\item a supersingular threefold times three elliptic curves, or a supersingular abelian surface times five elliptic curves;
\item a supersingular threefold times $O^2$, or a supersingular abelian surface times $O^3$, where $O$ is an ordinary elliptic curve with imaginary quadratic endomorphism algebra.
\end{enumerate}
Any further abelian isogeny factor is allowed. Write $g=\dim A$. The smooth surface $S$ so obtained satisfies $b_1(S)=2g$. Every smooth proper liftable variety rationally dominating it after any algebraically closed field extension has $b_1\ge 2g+2$. In particular the second construction gives fivefolds with supersingular multiplicity two or three in every positive characteristic, using an ordinary elliptic curve over a finite field.
\end{theorem}

## Original formal statement 10

\begin{theorem}[Smooth surfaces in prescribed open sets of algebraic classes]\label{thm-surface-algebraic-realization}
Let $A$ be an abelian $d$-fold over an algebraically closed field, $d\ge3$, and put $c=d-2$. Fix a very ample class $h$ and a prime $\ell$ different from the characteristic. In the $\overline{\mathbf Q}_\ell$-span $M$ of the classes of algebraic surfaces in $H^{2c}(A,\overline{\mathbf Q}_\ell(c))$, every nonempty conical Zariski open subset contains the class of a smooth connected surface $S\subset A$ for which $\operatorname{Pic}^0(A)\to\operatorname{Pic}^0(S)$ is an isomorphism of group schemes. After choosing a point as origin, the embedding identifies $A$ with the Albanese of $S$. Over $\overline{\mathbf F}_p$ the surface, embedding and bundles descend to some finite field.
\end{theorem}

## Original formal statement 14

\begin{theorem}\label{thm-surface-higher-dimensional}
Let $s\ge3$, $g\ge2s-1$, and let $A$ be a supersingular abelian
$g$-fold. In any prescribed nonempty open cone of ample directions
one can choose defining bundles for a smooth connected $s$-fold
$X\hookrightarrow A$ whose inclusion is its Albanese map up to
translation and identifies the connected Picard schemes. For any
smooth proper liftable variety $Y$ rationally dominating $X$,
\[
 b_1(Y)\ \ge \begin{cases}
 4g-8,&s=3,\quad g=5,6,\\
 4g-2s,&\text{otherwise}.
 \end{cases}
\]
In particular $X$ admits no smooth proper lift after any
algebraically closed extension.
\end{theorem}
