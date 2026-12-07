# Fresh independent reconstruction: relative curves and constant abelian torsors

## Identity, isolation, verdict

Checker: **GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime).**

Only manuscript input before logical freeze:
/workspace/scratch/26bba572f9b0/tmp/p01_relative_affine_statements_only.tex

The affine-line theorem in that file is a permitted lemma. No other manuscript, draft, agent audit, or proof record was opened. The parent supplied only locations of EGA/SGA source texts and subsequently independently confirmed the exact scope of the published local Brauer input. The reconstruction was completed before that confirmation; the explicit finite-étale/henselization argument below was already present in the attempted record.

**Verdict:** Both target statements reconstruct in their stated all-prime scope. No counterexample to either was found. The essential arbitrary-base gate is torsion-local Brauer vanishing, proved using local projectivity, Gabber, and an Azumaya specialization theorem whose hypotheses do not require regularity. Neither full \(H^2(-,\mathbf G_m)\) nor full \(H^1(X,A)\) is assumed torsion. Full \(R^2f_*\mathbf G_m=0\) on singular bases is not asserted or needed.

The first attempted filesystem write failed when the environment became offline. This text is retained verbatim in the tool store pending reconnection. A saved, file-hash-verified freeze is not claimed until the requested file and receipt have actually been written. No remote artifact or recovery operation was initiated.

Conventions: \(\operatorname{Br}(T)=H^2_{\mathrm{et}}(T,\mathbf G_m)_{\mathrm{tors}}\), \(M\{\ell\}\) is the \(\ell\)-primary torsion subgroup, and the zero torsor has order \(1\). Quotient by a pullback group means quotient by its image unless injectivity is separately proved.

## 1. Relative foundations, with their exact scope

### 1.1. Picard sheaves and the Leray edge

For \(f:Y\to S\) smooth proper with geometrically connected curve fibers,
\[
 f_*\mathbf G_m=\mathbf G_m,\qquad
 R^1f_*\mathbf G_m=P=\operatorname{Pic}_{Y/S},
\]
and there is an exact sequence of étale sheaves
\[
 0\longrightarrow J\longrightarrow P
 \xrightarrow{\deg}\underline{\mathbf Z}\longrightarrow0. \tag{1}
\]
The assertions follow from universal \(f_*\mathcal O_Y=\mathcal O_S\), the relative Picard construction, and étale-local sections of the smooth surjection \(f\). Such a section gives a relative degree-one Cartier divisor, proving étale-local surjectivity of degree. Picard representability and Jacobian formation can be used after that étale-local projective presentation and descended. Nilpotents and nonseparatedness of the base do not affect these statements.

Define
\[
 F^1H^2(Y,\mathbf G_m)=
 \ker\bigl(H^2(Y,\mathbf G_m)\to H^0(S,R^2f_*\mathbf G_m)\bigr).
\]
The Leray filtration gives the exact segment
\[
 P(S)\xrightarrow{\delta}H^2(S,\mathbf G_m)
 \xrightarrow{f^*}F^1H^2(Y,\mathbf G_m)
 \xrightarrow{\epsilon}H^1(S,P)
 \xrightarrow{d_2^{1,1}}H^3(S,\mathbf G_m). \tag{2}
\]
Indeed \(F^2\) is the image of base cohomology and
\(F^1/F^2=E_\infty^{1,1}=\ker d_2^{1,1}\); no later differential enters or leaves \((1,1)\). Also
\[
 \ker(H^2(S,\mathbf G_m)\to H^2(Y,\mathbf G_m))
 =\operatorname{im}\delta. \tag{3}
\]
These are full-group assertions and need no vanishing of \(R^2f_*\mathbf G_m\). The spectral-sequence foundations are SGA 4, Exposé V, Propositions 5.1 and 5.3.

### 1.2. All-prime torsion-local Brauer vanishing on a possibly singular base

**Lemma.** For \(S\) of finite type over a field, every \(\beta\in\operatorname{Br}(Y)\) vanishes after an étale covering of \(S\). Thus
\[
 \operatorname{Br}(Y)\subset F^1H^2(Y,\mathbf G_m). \tag{4}
\]

**Proof.** Fix a geometric point of \(S\). On an affine étale neighborhood \(U\), choose a section \(\sigma\) of \(Y_U\to U\). The invertible sheaf \(\mathcal O(\sigma)\) has fiber degree \(1\). EGA III, Théorème 4.7.1 makes it relatively ample; since \(U\) is affine, \(Y_U\) has an ample invertible sheaf. Gabber's theorem, in de Jong's Theorem 1.1, therefore represents \(\beta|_{Y_U}\) by an Azumaya algebra \(\mathcal A\). This theorem identifies Azumaya classes with torsion in \(H^2\), and does not assume regularity or reducedness.

The geometric curve fiber has zero Brauer group, including over a separably closed residue field. The relevant statement is Grothendieck, Brauer III, Corollary 5.8, explicitly invoked in Colliot-Thélène–Ojanguren–Parimala, Corollary 1.9. A splitting vector bundle for the fiber and its splitting isomorphism descend to a finite separable residue-field extension. Realize that extension by a pointed étale neighborhood \(V\to U\), and put \(R=\mathcal O^h_{V,v}\).

Now \(R\) is the henselization, at a prime ideal, of an algebra of finite type over a field. The special-fiber restriction of \(\mathcal A_R\) is split. **Colliot-Thélène–Ojanguren–Parimala (2002), Theorem 1.8(a)** says that for a proper scheme over exactly such a henselization, with special fiber of dimension at most one, the restriction map on Azumaya Brauer groups is an isomorphism. Its part (a) has no regularity or total-dimension restriction. Hence \(\mathcal A_R\) is split. The splitting bundle and algebra isomorphism are finite-presentation data and descend to a further étale neighborhood of \(v\). This kills \(\beta\) locally over the original point.

This argument does **not** apply Theorem 1.8(a) directly to an arbitrary strict henselization. The finite separable residue extension, finite-type étale neighborhood, ordinary henselization, and finite-presentation descent are precisely what put the proof inside the theorem's stated scope. It also does not use the theorem's separate regularity-dependent full-cohomology clauses. The construction is local on \(S\), so nonseparatedness presents no problem. This proves (4). \(\square\)

### 1.3. Determinant weight and the full base-kernel bound

For \(x\in P^r(S)\), let \(\mathcal G_x\) be the \(\mathbf G_m\)-gerbe of line bundles representing \(x\). Its class is \(\delta(x)\in H^2(S,\mathbf G_m)\). On \(Y\times_S\mathcal G_x\) there is a tautological line bundle \(\mathcal M\). Proper-flat finite-presentation pushforward is perfect and compatible with base change. Thus determinant of cohomology gives a line bundle \(\det Rf_*\mathcal M\) on \(\mathcal G_x\). A scalar \(\lambda\) acts on it by
\[
 \lambda^{\chi(\mathcal M_s)}=\lambda^{r+1-g}.
\]
A weight-\(w\) line bundle on a \(\mathbf G_m\)-gerbe of class \(\alpha\) trivializes \(w\alpha\). Equivalently, on a hypercover its scalar descent cocycle \(c_{ijk}\) becomes \(c_{ijk}^w\) under determinant. Hence, in full cohomology,
\[
 (r+1-g)\delta(x)=0. \tag{5}
\]
The determinant functor is Knudsen–Mumford (1976), §1, Theorem 1; proper-flat perfection is also explicitly recorded in Stacks, Lemma 36.30.4. The displayed weight computation is the argument here.

If \(L\) is an actual line bundle of degree \(d\), then
\(\delta(x+[L])=\delta(x)\). Applying (5) twice and subtracting gives
\(d\delta(x)=0\). By (3),
\[
 d\ker\bigl(H^2(S,\mathbf G_m)\to H^2(Y,\mathbf G_m)\bigr)=0. \tag{6}
\]
This holds for \(p\)-divisible \(d\), singular and nonreduced bases, and full \(H^2\).

### 1.4. Normalized Leray splitting with a section

Let \(q:Z\to S\) have \(q_*\mathbf G_m=\mathbf G_m\) and a section \(s\). The section induces a morphism from its Leray spectral sequence to that of \(\operatorname{id}_S\), equal to the identity on the bottom row. Thus all differentials into that row vanish. In particular,
\[
 0\to H^2(S,\mathbf G_m)\xrightarrow{q^*}
 F^1H^2(Z,\mathbf G_m)\xrightarrow{\epsilon_Z}
 H^1(S,\operatorname{Pic}_{Z/S})\to0 \tag{7}
\]
is exact, and \(s^*\) retracts \(q^*\).

There is a unique additive lift
\[
 \kappa_Z:H^1(S,\operatorname{Pic}_{Z/S})\to F^1H^2(Z,\mathbf G_m),
 \quad \epsilon_Z\kappa_Z=1,\quad s^*\kappa_Z=0. \tag{8}
\]
Subtract \(q^*s^*\gamma\) from any lift \(\gamma\). Exactness proves independence and uniqueness. Since this is an additive homomorphism, it preserves torsion. No torsion assertion for the base cohomology is needed. Bhatt's Appendix A.1 to Krashen–Lieblich (2008) records this construction for an abelian scheme with its zero section; the spectral-sequence proof above explains its arbitrary-base scope.

## 2. Relative curves of finite Picard period

Put \(c=[P^1]\in H^1(S,J)\), and let \(n=\operatorname{ord}(c)<\infty\).

### 2.1. Finite period and an actual positive-degree line bundle

For \(g\ne1\), \(\omega_{Y/S}\) has degree \(2g-2\). Thus \(n\mid |2g-2|\), and an actual positive-degree line bundle is \(\omega_{Y/S}\) for \(g>1\), or its inverse for \(g=0\).

For \(g=1\), the degree-one Abel map \(Y\to P^1\), \(y\mapsto\mathcal O(y)\), is an isomorphism of \(J\)-torsors; check it after an étale local section. Consequently finite Picard period is precisely finite period of the original torsor \(Y\). Choose \(x\in P^n(S)\), which exists by (1). Equation (5) becomes \(n\delta(x)=0\), so \(nx\) is represented by an actual line bundle of degree \(n^2>0\). Conversely, an actual line bundle of nonzero relative degree \(d\) implies \(dc=0\). This proves both asserted genus-one equivalences.

Thus in every case under the target hypothesis there is an actual line bundle of some positive degree \(d\), and (6) is available. The comparison errors below are controlled by \(n\), whereas \(d\) is needed to justify saturation of the image of full base cohomology by torsion.

### 2.2. The canonical surjection \(u\) and its exact kernel

The sequence
\[
 0\to\underline{\mathbf Z}\xrightarrow{m}\underline{\mathbf Z}
 \to\underline{\mathbf Z/m}\to0
\]
shows that \(H^1(S,\mathbf Z)\) has no \(m\)-torsion: since \(S\) is connected, global sections give the surjection \(\mathbf Z\to\mathbf Z/m\). Therefore
\[
 H^1(S,\mathbf Z)_{\mathrm{tors}}=0. \tag{9}
\]
The whole group need not vanish.

The boundary \(\mathbf Z=H^0(S,\mathbf Z)\to H^1(S,J)\) in (1) sends \(1\) to \(c\), up to a common connecting-map sign, so its image is the cyclic subgroup \(\langle c\rangle\) of exact order \(n\). If a torsion element \(q\in H^1(S,P)\), killed by \(m\), is given, (9) first supplies a lift \(a\in H^1(S,J)\). Then \(ma\in\langle c\rangle\), so \(nma=0\); the lift is torsion. Hence
\[
 0\to\langle c\rangle\to
 G=H^1(S,J)_{\mathrm{tors}}\xrightarrow{u}
 Q=H^1(S,P)_{\mathrm{tors}}\to0 \tag{10}
\]
is exact. This is the required canonical \(u\), including the explicit torsion-lifting argument.

### 2.3. The canonical injection \(e\)

By (4), the Leray edge is defined on all \(\operatorname{Br}(Y)\). If a Brauer class \(\beta\) has zero edge, then \(\beta=f^*\alpha\) for some \(\alpha\in H^2(S,\mathbf G_m)\). For \(m\beta=0\), equation (6) gives \(dm\alpha=0\). Thus \(\alpha\in\operatorname{Br}(S)\). Conversely pulled-back Brauer classes have zero edge. We obtain the canonical injection
\[
 e:B=\operatorname{Br}(Y)/f^*\operatorname{Br}(S)
 \lhook\joinrel\longrightarrow Q. \tag{11}
\]
The use of (6) is essential: full Leray alone does not establish that a torsion pullback comes from a torsion base class.

### 2.4. The Abel construction and canonicity of \(\Phi\)

For any \(x\in P^n(S)\), the relative diagonal gives a morphism
\[
 a_x:Y\to J,\qquad y\mapsto n[y]-x. \tag{12}
\]
No actual line-bundle representative for \(x\) is required.

Define \(\eta:J\to J^\vee=\operatorname{Pic}^0_{J/S}\) as the inverse of pullback along an ordinary degree-one Abel map \(i_{y_0}(y)=[y]-[y_0]\), after an étale local section \(y_0\) of \(Y\). Jacobian autoduality makes this an isomorphism. Changing \(y_0\) translates the Abel map, and translation acts trivially on \(\operatorname{Pic}^0\); hence these isomorphisms descend and are independent of \(y_0\). The relative assertion follows from relative Picard functoriality and the geometric-fiber autoduality isomorphism, including over nilpotents. The field theorem is Milne, Jacobian Varieties, §6, Theorem 6.6 and Lemma 6.9.

This definition fixes the polarization sign explicitly. For the convention \(a\mapsto t_a^*L\otimes L^{-1}\), inverse Abel pullback may be the negative of the map called the theta polarization. Only the characterization \(i_{y_0}^*\eta=1\) is used.

Étale locally,
\[
 a_x=t_{\,n[y_0]-x}\circ[n]\circ i_{y_0},
 \qquad
 a_x^*\eta=n(J\hookrightarrow P), \tag{13}
\]
because \([n]^*\) acts as \(n\) on \(\operatorname{Pic}^0\).

Use the zero section of \(J\to S\) in (8). The composite
\[
 G\xrightarrow{H^1(\eta)}H^1(S,J^\vee)
 \to H^1(S,\operatorname{Pic}_{J/S})
 \xrightarrow{\kappa_J}H^2(J,\mathbf G_m)
 \xrightarrow{a_x^*}H^2(Y,\mathbf G_m)\to B \tag{14}
\]
has torsion image at every step, by additivity. Call it \(\Phi_x\). Functoriality of the Leray edge and (13) give
\[
 e\Phi_x=nu. \tag{15}
\]
Since \(e\) is injective, at most one homomorphism can satisfy this identity. All choices of \(x\) therefore give the same map \(\Phi\), and (15) characterizes it.

This canonicity uses no chosen decomposition of a divisible group, no chosen theta divisor, and no unspecified polarization sign. It is relative to the integer \(n\) intrinsic to the original family. After base change the same construction can use that integer; if the minimal period drops, the minimal-period normalization is correspondingly different. One should not claim an unqualified base-change compatibility for changing minimal-period integers.

### 2.5. Error exponents and primary isomorphisms

Surjectivity of \(u\) and (15) give \(nQ\subset e(B)\), so \(\operatorname{coker}e\) is killed by \(n\). If \(a\in\ker\Phi\), then \(na\in\ker u=\langle c\rangle\), hence \(n^2a=0\).

For \(b\in B\), choose \(a\in G\) such that \(u(a)=e(b)\). Then
\(e\Phi(a)=ne(b)=e(nb)\), so \(\Phi(a)=nb\). Thus \(\operatorname{coker}\Phi\) is killed by \(n\).

These are all-prime annihilators. At any prime \(\ell\nmid n\), exactness of primary decomposition of torsion groups gives canonical isomorphisms
\[
 G\{\ell\}\xrightarrow[\sim]{u}Q\{\ell\}
 \xleftarrow[\sim]{e}B\{\ell\}. \tag{16}
\]
In particular this includes \(p\) when \(p\nmid n\).

### 2.6. Finiteness of all combined prime-to-\(p\) errors

For \(\ell\ne p\), Kummer gives
\[
 H^1(S,J[\ell^r])\twoheadrightarrow H^1(S,J)[\ell^r].
\]
The source is finite in the present arbitrary-base scope. Here is a reduction that uses SGA 4's finiteness statement with its actual hypotheses.

For smooth separated finite-type schemes over the finite field, geometric finiteness for finite locally constant prime-to-characteristic coefficients is SGA 4, Exposé XVI, Theorem 5.2; Hochschild–Serre gives arithmetic finiteness. For arbitrary finite-type \(S\), first discard nilpotents for finite étale coefficients. Its normalization \(\nu:\widetilde S\to S_{\mathrm{red}}\) is finite by excellence. On a normal component, restriction of a finite étale torsor to a dense smooth separated open is injective: a generic section extends because a finite birational component over a normal scheme is an isomorphism. Thus \(H^1(\widetilde S,\nu^*F)\) is finite.

The exact sequence
\[
 0\to F\to\nu_*\nu^*F\to D\to0
\]
has constructible finite cokernel \(D\), so \(H^0(S,D)\) is finite. Finite pushforward is cohomologically exact for finite torsion étale sheaves. The long exact sequence proves \(H^1(S,F)\) finite. This works also for nonseparated \(S\), choosing the dense separated open on each normal component. It follows that \(G[\ell^r]\) is finite. From (10), \(Q[\ell^r]\) is finite, since its additional lifting obstruction lies in the finite cyclic group \(\langle c\rangle/\ell^r\langle c\rangle\); and \(B[\ell^r]\) is finite by (11).

If \(M\) is an \(\ell\)-primary torsion group with finite \(M[\ell^r]\), then \(M/\ell^rM\) is finite, of cardinality at most \(|M[\ell^r]|\). Any finite set of cosets is represented in a finite subgroup \(F\), and
\(|F/\ell^rF|=|F[\ell^r]|\le |M[\ell^r]|\).
This elementary observation proves finiteness of the \(\ell\)-primary parts of both bounded cokernels. The \(\ell\)-primary kernel of \(\Phi\) lies in \(G[\ell^{2v_\ell(n)}]\), and \(\ker u\) is finite cyclic. Only the finitely many primes dividing \(n\) occur. Their combined prime-to-\(p\) parts are therefore finite, not merely finite at one selected prime.

Every assertion of the first target is now proved. In particular (6) supplies its final full-cohomology kernel assertion.

## 3. Constant torsors on any positive-dimensional affine base

Let \(X=\operatorname{Spec}R\) be any finite-type affine \(k\)-scheme with positive dimension, and \(A/k\) a positive-dimensional abelian variety. Use the permitted lemma
\[
 D=H^1(\mathbf A^1_k,A)\simeq
 \bigoplus_{j\ge1}\mathbf Q_p/\mathbf Z_p. \tag{17}
\]

### 3.1. A finite curve controlled by a global function

Choose a positive-dimensional integral component \(W=\operatorname{Spec}(R/\mathfrak p)\), of dimension \(d\). Noether normalization gives
\(k[t_1,\ldots,t_d]\subset R/\mathfrak p\) finite. Choose a prime above
\((t_2,\ldots,t_d)\). Its quotient defines an integral closed curve \(Z\subset X\), finite dominant over \(\operatorname{Spec}k[t_1]\).

Lift \(t_1\) to \(t\in R\), obtaining \(h:X\to\mathbf A^1_k\). Write
\(m=[k(Z):k(t)]>0\). This construction requires neither Bertini nor separable normalization nor a smooth curve inside \(X\). It works on a component of a disconnected or nonreduced affine scheme. The finite curve is in fact flat over \(\mathbf A^1_k\), being torsion-free over a PID, although only its generic degree is needed.

### 3.2. Bounded pullback kernel, with inseparability checked

The restriction
\[
 H^1(\mathbf A^1_k,A)\longrightarrow H^1(k(t),A) \tag{18}
\]
is injective. A generic section of an \(A\)-torsor extends across every DVR of this regular curve by properness and glues by separatedness. One may use the valuative criterion for algebraic spaces, avoiding any assumption that an arbitrary abelian torsor was already a scheme.

For a finite field extension \(L/K\) of degree \(m\), the kernel
\(H^1(K,A)\to H^1(L,A)\) is killed by \(m\). On the separable part this is ordinary Galois restriction/corestriction. On a purely inseparable part \(L/K_0\) of exponent \(e\), an \(L\)-point of a torsor yields a \(K_0\)-point on its \(p^e\)-Frobenius twist. Thus pushforward by \(F^e\) kills its class; composing with \(V^e\), using \(V^eF^e=[p^e]\), kills it by \(p^e\). This power divides \([L:K_0]\), and the separable degree completes the degree-\(m\) bound.

If a class in \(D\) dies on \(X\), it dies on \(Z\), hence over \(k(Z)\). Apply the preceding field argument and (18):
\[
 m\ker(h^*:D\to H^1(X,A))=0. \tag{19}
\]
No unproved étale transfer across an inseparable morphism is needed.

### 3.3. Exactly countably infinite divisible \(p\)-rank

The image \(I=h^*D\) is divisible and \(p\)-primary. For \(a=v_p(m)\), its kernel lies in \(D[p^a]\). The image of \(D[p^{a+1}]\) in \(I[p^{a+1}]\) has a quotient
\[
 D[p^{a+1}]/D[p^a]\simeq D[p],
\]
so it is infinite. A divisible \(p\)-group of finite corank has finite torsion of every bounded order. Therefore \(I\) has infinite corank.

Meanwhile \(H^1(X,A)\) is countable. A torsor has a finite affine étale trivializing cover by finite-presentation schemes; the cover, its transition maps, and its cocycle are finite-presentation data over the finite field. There are only countably many such presentations. This upper bound does not require full \(H^1(X,A)\) to be torsion.

The sum of all divisible \(p\)-primary subgroups is itself divisible and is the unique largest such subgroup. The classification of divisible torsion groups and the lower and upper bounds give
\[
 \operatorname{Div}\bigl(H^1(X,A)\{p\}\bigr)
 \simeq\bigoplus_{j\ge1}\mathbf Q_p/\mathbf Z_p. \tag{20}
\]
The subgroup is canonical, but its displayed abstract decomposition and a complement are not.

### 3.4. \(p\)-rank zero: the whole primary group

If \(A\) has \(p\)-rank zero, then \(A[p]\) and its Cartier dual \(A^\vee[p]\) are connected. Here the dual-isogeny theorem identifies the dual kernel, and a polarization makes \(A^\vee\) isogenous to \(A\), so their \(p\)-ranks agree. Thus \(A[p]\) is local-local and has no geometric \(\mu_p\) subgroup.

SGA 3, Exposé XVII, Proposition 4.2.1 gives an \(\alpha_p\) composition series over \(k\) for this radicial unipotent group. For every affine characteristic-\(p\) scheme, including a nonreduced one,
\[
 0\to\alpha_p\to\mathbf G_a\xrightarrow F\mathbf G_a\to0
\]
is fppf exact. Higher quasi-coherent cohomology vanishes, hence
\[
 H^i_{\mathrm{fppf}}(X,\alpha_p)=0\quad(i\ge2).
\]
Induction on the series gives \(H^2_{\mathrm{fppf}}(X,A[p])=0\). The fppf Kummer sequence then makes \([p]\) surjective on \(H^1(X,A)\).

If \(\xi\) is killed by \(p^r\) and \(p\eta=\xi\), then \(p^{r+1}\eta=0\). Thus the \(p\)-primary subgroup itself is \(p\)-divisible, and multiplication by all other primes is already invertible on it. It is divisible, and (20) identifies the entire subgroup. This uses fppf cohomology for the infinitesimal groups, never étale \(\alpha_p\)-cohomology, and uses affine quasi-coherent vanishing rather than regular-base Artin vanishing.

## 4. The product Brauer identification

For a smooth projective geometrically connected \(C/k\) with Jacobian \(J\), Lang's theorem gives \(H^1(k,J)=0\), so \(P^1(k)\ne\varnothing\). Since \(\operatorname{Br}(k)=H^2(k,\mathbf G_m)=0\), this relative class is represented by an actual degree-one line bundle on \(C\). It need not be effective, and no \(k\)-point of \(C\) is assumed.

For \(f:C\times X\to X\), the Picard period is \(1\) on each component, and (6), with \(d=1\), makes full \(H^2(X,\mathbf G_m)\to H^2(C\times X,\mathbf G_m)\) injective. The notation \(\operatorname{Br}(X)\) as a subgroup is therefore justified. Equations (10), (11), and (15) with \(n=1\) give the natural identification
\[
 \operatorname{Br}(C\times X)/\operatorname{Br}(X)
 \xrightarrow[\sim]{u^{-1}e}H^1(X,J)_{\mathrm{tors}}. \tag{21}
\]
It is independent of the chosen degree-one line bundle. Finite-type schemes have finitely many connected components, and these canonical constructions assemble across them.

In positive genus, \(J\) is positive dimensional, so (20) gives the asserted countably infinite divisible \(p\)-rank for (21). When \(J\) has \(p\)-rank zero, the entire \(p\)-primary subgroup has that form. Taking torsion in \(H^1(X,J)\) does not change its primary subgroups but does remove possible infinite-order classes.

## 5. Adversarial known cases and false variants

### 5.1. Conic: the actual-degree bound cannot use Picard period

Take \(k\) of odd characteristic and
\(S=\operatorname{Spec}k[u^{\pm1},v^{\pm1}]\). The quaternion symbol
\(\alpha=(u,v)_2\) is an Azumaya class of order \(2\). It is nonzero: its generic class has nonzero \(u\)-adic residue, the square class of \(v\). Let \(Y\to S\) be its Severi–Brauer conic.

Here \(J=0\) and \(P\simeq\underline{\mathbf Z}\), so the target's Picard period is \(n=1\). Nevertheless \(\alpha\ne0\) pulls back to zero on \(Y\). The actual line bundle \(\omega_{Y/S}^{-1}\) has degree \(2\), exactly consistent with (6). The relative quotient \(B\) is zero, as the conic comparison predicts.

This refutes the false variant “the base-pullback kernel is killed by \(n\).” Picard period and the degree of an actual line bundle are different invariants. The residue and splitting facts are the standard cyclic-algebra/Severi–Brauer computations and are only a test, not a premise of the reconstruction.

### 5.2. Nodal base: \(H^1(S,\mathbf Z)\) can be nonzero

Let \(S\) be a split rational nodal curve, obtained by identifying two rational points of a smooth rational curve. For normalization \(\nu:\widetilde S\to S\) and node \(i\), the branch-difference sequence
\[
 0\to\underline{\mathbf Z}_S\to\nu_*\underline{\mathbf Z}_{\widetilde S}
 \to i_*\underline{\mathbf Z}\to0
\]
is exact. Its map on global sections to the last group is zero, so
\(\mathbf Z\) injects into \(H^1(S,\mathbf Z)\).

For \(Y=\mathbf P^1_S\), the torsion relative Brauer group is zero, since \(J=0\) and \(H^1(S,\mathbf Z)\) is torsion-free. In contrast, the normalized full Leray lift puts that infinite-order class into full \(H^2(\mathbf P^1_S,\mathbf G_m)\). This checks both why (9) is only torsion-freeness and why full multiplicative \(H^2\) must not be identified with the Brauer group.

### 5.3. An explicit singular affine counterexample to dropping “torsion”

Over \(k=\mathbf F_5\), let \(E:y^2=x^3+1\) be the smooth projective elliptic curve with origin \(O\). Put \(F=y^2-x^3-1\), \(R=k[x,y]\), \(B_0=R/(F)\), and
\[
 X=\operatorname{Spec}(R\times_{B_0}R)
 \simeq\operatorname{Spec}k[x,y,z]/(z(z-F)).
\]
It is a reduced affine surface consisting of two affine planes glued along
\(Z=E-\{O\}\). For the finite branch map
\(\nu:X_1\amalg X_2\to X\) and the closed immersion \(i:Z\to X\), smoothness of \(E\) gives the exact étale-sheaf sequence
\[
 0\to E_X\to\nu_*E_{X_1\amalg X_2}
 \xrightarrow{\mathrm{difference}}i_*E_Z\to0. \tag{22}
\]
The kernel is the closed-pushout gluing property. Surjectivity is étale local: choose étale coordinates on the smooth target, lift their functions from the closed subscheme, and pull back the target chart near the chosen geometric point. This does not claim global extension of arbitrary maps from \(Z\).

The long exact sequence injects
\[
 E(Z)/(E(X_1)+E(X_2))\lhook\joinrel\longrightarrow H^1(X,E).
\]
Every map \(\mathbf A^2\to E\) is constant because \(E\) has no rational curves. Every map \(E-\{O\}\to E\) extends to \(E\) by properness over the regular source curve; it is a translation followed by an endomorphism. The quotient is therefore \(\operatorname{End}_k(E)\), which contains the infinite-order identity endomorphism. Full \(H^1(X,E)\) is not torsion.

Taking \(C=E\), the false variant
\(\operatorname{Br}(C\times X)/\operatorname{Br}(X)\simeq H^1(X,J)\)
cannot hold: the left group is torsion, while the right contains \(\mathbf Z\). The statement's torsion restriction is essential even for an affine finite-type finite-field base.

### 5.4. Wild positive check

For \(X=\mathbf A^1_k\) and any positive-genus \(C/k\), (21) and the permitted input give the relative group
\(\bigoplus_{j\ge1}\mathbf Q_p/\mathbf Z_p\).
Thus the reconstruction retains the characteristic-prime contribution; an unqualified use of a prime-to-\(p\) comparison would fail this check.

## 6. Source ledger and approach origins

The cited inputs were read or checked at these precise locators. All source use was before proof comparison.

1. **Grothendieck, A. (1962).** Technique de descente et théorèmes d'existence en géométrie algébrique. V. Les schémas de Picard: Théorèmes d'existence. *Séminaire Bourbaki*, Exposé 232, 143–161. [Primary scan](https://www.numdam.org/article/SB_1961-1962__7__143_0.pdf). §§1–2, Proposition 2.1, Corollaries 2.3–2.4, and Remark 2.5 give the relative Picard/rigidification framework. Theorem 3.1 is explicitly projective and flat with geometrically integral fibers; it is only invoked after étale-local projectivity. The erratum was located, but its PDF failed to open; no unexamined corrected clause is used. Arbitrary-base gerbe properties were separately checked in Stacks §108.9.

2. **Grothendieck, A., & Dieudonné, J. (1961).** Éléments de géométrie algébrique III, première partie. *Publications Mathématiques de l'IHÉS, 11*. Théorème 4.7.1 gives fiberwise ampleness for proper morphisms over a locally noetherian prescheme. Read from the supplied source:
   /workspace/scratch/26bba572f9b0/AUDIT_WAITING_PAPERS_20261206/latex_sources/EGA_EN/tex/ega3/ega3-4.tex.

3. **Grothendieck, A., Artin, M., & Verdier, J.-L. (1972–1973).** *Théorie des topos et cohomologie étale des schémas (SGA 4)*. Lecture Notes in Mathematics 269, 270, 305. Springer. Exposé V, Propositions 5.1 and 5.3: higher direct images and Leray. Exposé XVI, Theorem 5.2: smooth geometric finiteness for finite locally constant coefficients prime to the characteristic. The characteristic-zero restriction of XVI 5.1 was inspected and is not suppressed. The normalization reduction in §2.6 is supplied by this reconstruction. Read from:
   /workspace/scratch/26bba572f9b0/AUDIT_WAITING_PAPERS_20261206/latex_sources/SGA4_EN/04_SGA4_EN_COMPLETE_READER.tex.

4. **de Jong, A. J. (n.d.).** *A result of Gabber*. Theorem 1.1, p. 1. [Author's primary proof](https://www.math.columbia.edu/~dejong/papers/2-gabber.pdf). This is an author-hosted preprint proof, not a claimed journal publication. Exact scope: an ample invertible sheaf implies Azumaya Brauer equals torsion in étale \(H^2\). It does not identify Azumaya classes with full \(H^2\).

5. **Colliot-Thélène, J.-L., Ojanguren, M., & Parimala, R. (2002).** Quadratic forms over fraction fields of two-dimensional Henselian rings and Brauer groups of related schemes. In *Algebra, arithmetic and geometry, Parts I and II* (Tata Institute of Fundamental Research Studies in Mathematics, Vol. 16, pp. 185–217). Tata Institute of Fundamental Research. [Author preprint](https://www.math.uni-bielefeld.de/lag/man/044.pdf). **Theorem 1.8(a), printed preprint pp. 6–7:** proper scheme over a henselization of a finite-type algebra over a field or excellent DVR, special fiber dimension at most one; Azumaya specialization is an isomorphism, without regularity. Corollary 1.9 and its proof cite Grothendieck Brauer III, Corollary 5.8, for the separably closed curve fiber. The published bibliographic data were independently checked; the theorem's text and proof were checked in this author preprint. No stronger unpublished scope is claimed.

6. **Knudsen, F. F., & Mumford, D. (1976).** The projectivity of the moduli space of stable curves, I: Preliminaries on “det” and “Div”. *Mathematica Scandinavica, 39*, 19–55. https://doi.org/10.7146/math.scand.a-11642. §1, Theorem 1, printed p. 25. [Author-hosted scan](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1976b--DetDiv%2BKnudsenSequel-GT.pdf). The scalar-weight and difference-of-Euler-characteristics arguments are written out in §1.3 here.

7. **Krashen, D., & Lieblich, M. (2008), with Appendix A by B. Bhatt.** Index reduction for Brauer classes via stable sheaves. *International Mathematics Research Notices, 2008*, rnn010. https://doi.org/10.1093/imrn/rnn010. [Preprint](https://arxiv.org/pdf/0706.1072). Appendix A.1, pp. 15–16, records the normalized \(F^1H^2\) splitting for abelian schemes. No field-only result from Appendix A.2 is used over the arbitrary base.

8. **Milne, J. S. (1986).** Jacobian varieties. In G. Cornell & J. H. Silverman (Eds.), *Arithmetic geometry* (pp. 167–212). Springer. §6, Theorem 6.6 and Lemma 6.9. [Author's corrected version, 2021](https://jmilne.org/math/xnotes/JVs.pdf), pp. 21–24, preserving original numbering. Used for Abel autoduality on geometric fibers; inverse Abel pullback fixes the relative sign.

9. **Milne, J. S. (1986).** Abelian varieties. In G. Cornell & J. H. Silverman (Eds.), *Arithmetic geometry* (pp. 103–150). Springer. [Author's corrected version, 2022](https://jmilne.org/math/xnotes/AVs.pdf). Theorem 11.1: dual isogenies and Cartier dual kernels. Proposition 20.7: multiplication on abelian schemes is finite flat, and finite étale for integers invertible on the base. Corollary 2.2: translation-plus-homomorphism description used in the pinching test.

10. **Demazure, M., & Grothendieck, A. (1970).** *Schémas en groupes II (SGA 3)*. Lecture Notes in Mathematics 152. Springer. Exposé XVII, Proposition 4.2.1 supplies the radicial unipotent \(\alpha_p\) composition series and the criterion excluding geometric \(\mu_p\). Read from:
    /workspace/scratch/26bba572f9b0/AUDIT_WAITING_PAPERS_20261206/latex_sources/SGA3_EN/03_SGA3_EN_COMPLETE_READER.tex.

11. **Lang, S. (1956).** Algebraic groups over finite fields. *American Journal of Mathematics, 78*(3), 555–563. [Primary scan](https://wstein.org/papers/bib/Lang-Algebraic_Groups_Over_Finite_Fields.pdf). The homogeneous-space rational-point theorem gives \(H^1(k,J)=0\).

12. **The Stacks Project Authors. (2026).** *The Stacks Project*. [§36.30, Lemma 36.30.4](https://stacks.math.columbia.edu/tag/0A1G): proper-flat perfection and arbitrary base change. [§59.101](https://stacks.math.columbia.edu/tag/0DEV): fppf/étale quasi-coherent cohomology comparison and the affine vanishing used for \(\mathbf G_a\). [§108.9, Lemmas 108.9.1–108.9.5](https://stacks.math.columbia.edu/tag/0DMD): Picard gerbe and relative-curve properties. These were read as mathematical reference documentation.

Approach origins:

| Component | Independent approach | Scope check |
|---|---|---|
| \(u\) and its torsion lifts | Degree sequence and torsion-freeness of \(H^1(\mathbf Z)\) | No false claim \(H^1(\mathbf Z)=0\) |
| Full base-kernel and Brauer saturation | Determinant weight; subtract Euler characteristics | Full \(H^2\), all integer degrees |
| Local Brauer edge | Local section, ample line, Gabber, Azumaya specialization | Ordinary finite-type henselization, then finite-presentation descent |
| \(\Phi\) | Target's Abel-map hint plus normalized Leray splitting | Inverse Abel pullback fixes sign; torsion preserved by homomorphisms |
| Finite prime-to-\(p\) errors | Kummer, normalization, precise smooth finiteness, finite subgroup counting | All primes dividing \(n\) treated together |
| Arbitrary affine wild rank | Noether normalization and generic period-index bound | Inseparable degree explicitly included |
| \(p\)-rank-zero divisibility | Local-local filtration and fppf \(\alpha_p\) sequence | Affine quasi-coherent vanishing, not regular Artin vanishing |
| False variants | Conic and independently constructed affine pinching examples | Actual degree versus Picard period; full \(H^1\) versus torsion |

## 7. Final limitations and reproducibility

No mathematical gate remains beyond the standard results explicitly listed and the permitted affine-line input. The proof does not claim that \(n^2\) is an optimal kernel bound. It does not claim that the full \(p\)-primary group is divisible for positive \(p\)-rank, nor that full cohomology is torsion.

The maximal divisible subgroup is unique, but its direct-sum presentation and a splitting are abstract, not canonical. The maps \(u,e,\Phi\) and the product identification have the canonicity proved above.

No executable code is delivered with this mathematical record. The clean-folder rerun requirement for delivered code therefore has no executable artifact to which it applies. No numerical experiment is offered as proof. When filesystem access returns, this exact retained text is to be written to the requested path and accompanied by its actual SHA256 receipt. Subsequent comparison or correction belongs in a separate record.
