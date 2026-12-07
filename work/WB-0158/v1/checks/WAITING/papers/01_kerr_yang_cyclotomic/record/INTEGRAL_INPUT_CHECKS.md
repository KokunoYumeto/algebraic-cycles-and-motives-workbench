# Earlier proofs of the two-primary input

These proofs from the supplied manuscript are preserved here, with their source references. The main article now cites Kolderup–Röndigs–Østvær Theorem10.1 directly for this known calculation; it keeps the integral comparison needed for its normalization. This record was recovered from the original source with SHA-256 e563a3e64234b78c21bf259c7c9e92c0f262d5a90c906ae2a2138bdc547b31c7.

```latex
\begin{proof}
Geisser's comparison from Zariski to étale motivic cohomology in degrees at most \(m+1\) and his localization sequence apply to a regular Dedekind base \cite[Theorems~1.2(2), 3.2 and Corollary~3.3(a)]{ky-geis}; the required norm-residue comparison is now a theorem \cite[Theorems~6.16--6.18]{ky-voev}. For the restriction in degree one to an open obtained by deleting finitely many primes, the groups on the two sides are sums of the degree \(-1\) and degree zero groups of their residue fields in weight \(m-1>0\). They are zero. Passing to the limit over these opens gives the asserted integral isomorphism: each finite collection of cycle equations, admissibility conditions, and boundary relations over \(\mathbf Q\) spreads out after finitely many primes are removed. Over the field, degree one of the weight-\(m\) cycle complex is \(CH^m(\mathbf Q,2m-1)\). The point here is the assertion for the integral groups. The ordinary cubical and simplicial higher Chow complexes over a field have the same integral homology by Levine \cite[Theorem~4.7]{ky-lev}. The alternating comparison in his Theorem~4.11 is a separate assertion. Beshenov's restriction argument in \cite[proof of Lemma~6.4]{ky-besh} likewise gives the isomorphism for dense opens of the number ring.

The rank and finiteness of degree two are given by \cite[\S5.8.3, pp.~1503--1504]{ky-fm}; for the torsion order in degree one see \cite[Example~5.1]{ky-kl} at \(F=\mathbf Q\), \(m\) odd. To see that the finite order in degree two is odd, use the same localization at \(2\). Degree two on \(X\) embeds into degree two on \(U\) with cokernel contained in \(\mathbf Z/(2^{m-1}-1)\). Degree three on \(X\) is \(\mathbf Z/2\) at the unique real place in odd weight \cite[p.~1504]{ky-fm}. Its restriction to \(U\) is an isomorphism: the preceding residue-field group has odd order and the succeeding one is zero. On \(U\) the mod-two motivic complex is the étale sheaf \(\mu_2^{\otimes m}\simeq\mathbf Z/2\) by \cite[Theorem~1.2(4)]{ky-geis}. The computation of Rognes and Weibel \cite[proof of Proposition~6.13]{ky-rw} gives
\(\dim_{\mathbf F_2} H^2_{\rm et}(U,\mathbf Z/2)=r_1+s+t-1=1\): the rational field has one real place, one dyadic prime, and trivial class group of its 2-integers. The coefficient exact sequence therefore reads
\[
 0\longrightarrow H^2(U,\mathbf Z(m))/2\longrightarrow
 \mathbf Z/2\longrightarrow H^3(U,\mathbf Z(m))[2]\longrightarrow0.
\]
The right-hand group is \(\mathbf Z/2\); the first group vanishes. Finiteness of degree two on \(U\) follows from its localization just described. Its subgroup in degree two on \(X\) thus has odd order.
\end{proof}

There is a second, elementary way to make the two-primary calculation in Lemma~\ref{lem-cyclotomic-lattice}, once its degree-one group is known. Localization gives \(H^1(U,\mathbf Z(m))\simeq\mathbf Z\oplus\mathbf Z/2\) and the injection in degree two. In the preceding degree of the mod-two coefficient sequence one has
\[
 0\longrightarrow H^1(U,\mathbf Z(m))/2\longrightarrow
 H^1_{\rm et}(U,\mu_2^{\otimes m})\longrightarrow
 H^2(U,\mathbf Z(m))[2]\longrightarrow0 .
\]
The first group has order four. The middle sheaf equals \(\mu_2\) on the 2-integers. The Kummer exact sequence and \(\operatorname{Pic}(U)=0\) identify its degree-one cohomology with the units modulo squares: the four classes are \(1,-1,2,-2\). Thus the right-hand group vanishes and so does the two-torsion on \(X\). This proof avoids using the degree-three computation at the real place.


```
