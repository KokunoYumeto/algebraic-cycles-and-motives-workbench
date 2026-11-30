# Independent statement-only review of FD1–FD4

Reviewer: GPT-6 Astra (ChatGPT Pro mode), agent `/root/fundamental_group`.
Date: 2026-11-27. No elapsed review duration is claimed.

## Independence and input

The only current-worker document read for this review was `research/finite_field_descent/STATEMENTS_FOR_BLIND_REVIEW.md`. Neither the finite-field author's paper nor the coordinator's earlier FD1–FD4 review was opened. This is therefore a statement-only reconstruction, using the standard Honda–Tate classification and local Brauer invariant formula as external inputs.

The setting is a geometrically simple isogeny class in characteristic p, with geometric rational endomorphism division algebra D of degree d over its CM center K. A model with central Frobenius alpha is given over F_(p^n0), where n0 is the least possible central exponent. Every positive power of alpha generates K. Put M=[K:Q]d=2g. The four supplied candidates are associated with the tags `fd-divisor`, `fd-radical-minimum`, `fd-stark-bound`, and `fd-maximal-lowering`.

The existing ledger was searched for Honda–Tate, Waterhouse, local Brauer invariants, and the previous central-CM minimum. The old central-CM entry was found, but its proof was not read in this review. No claim is made here that the new candidates have been compared for novelty against all prior work; this note is a correctness reconstruction.

## 1. Two preliminaries

### 1.1 Matching Frobenius powers

Let beta be the Frobenius of any model of the geometric class over F_(p^n). Choose a geometric isogeny to the central model and use it to view beta in D. After extending to one finite field on which this isogeny is defined, the Frobenius endomorphisms agree. Thus there is an integer R divisible by n and n0 such that

\[
\beta^{R/n}=\alpha^{R/n_0}.
\]

In particular K is contained in Q(beta), since the right side generates K. The field L=K(beta)=Q(beta) embeds in D. The ratio beta^(n0)/alpha^n is a root of unity in L. For every finite valuation w of L,

\[
w(\beta)=\frac{n}{n_0}w(\alpha).
\]

This exact matching of powers is stronger than merely matching Newton slopes and avoids a possible ambiguity from permuting the primes of K.

### 1.2 Field embeddings and the dimension test

For a finite extension L/K of degree r, set c=ind(D tensor_K L). Then

\[
L\hookrightarrow D\quad\Longleftrightarrow\quad rc=d.
\]

Here is a module proof of the criterion. Write D tensor_K L=M_s(C), where C is a division algebra of degree c over L and sc=d. A simple module has L-dimension s c^2=dc and K-dimension rdc. Restricted to the division ring D it is therefore a free module of rank rc/d. A rank-one D-module carrying a commuting L-action exists precisely when this integer is one. Such an action is equivalent to an embedding into End_D(D)=D^op, hence into D because L is commutative. Conversely, any embedding gives that rank-one module. This proves the equivalence, including the equality rather than a one-sided divisibility condition.

If gamma is a Weil p^m-integer such that Q(gamma)=L contains K and a positive power of gamma is a positive power of alpha, its slopes equal those of alpha. The Honda–Tate endomorphism division algebra D_gamma has the same Brauer class as D tensor_K L: at a finite place w above v|p the invariant is

\[
\frac{w(\gamma)}{w(p^m)}[L_w:\mathbf Q_p]
=[L_w:K_v]\operatorname{inv}_v(D).
\]

At other finite places it is zero, and there are no real places. Consequently

\[
2\dim B_\gamma=[L:\mathbf Q]\operatorname{ind}(D\otimes_K L)
=[K:\mathbf Q]rc.
\]

If rc=d, the simple Honda–Tate variety B_gamma has dimension g. After a suitable finite extension its Frobenius is a power of alpha, so its geometric isogeny class is the prescribed one, with no extra multiplicity. The equality of dimensions is essential here.

## 2. FD1: divisor reduction

Let e=gcd(n,n0), and choose integers a,b with an+bn0=e. Define

\[
\gamma=\beta^a\alpha^b\in L\subset D.
\]

Negative exponents cause no integrality problem. At every finite valuation,

\[
w(\gamma)=\frac{e}{n_0}w(\alpha)\ge0.
\]

At every complex embedding its absolute value is p^(e/2). Thus gamma is an algebraic integer and a Weil p^e-number. A suitable positive power of gamma equals a positive power of alpha. Hence Q(gamma) contains K and embeds in D. The preceding dimension test constructs a model of the given geometric class at exponent e. This proves the first assertion of FD1.

Apply this assertion to a model at the unrestricted minimum n_min. Its gcd with n0 cannot be a smaller positive admissible exponent, so n_min divides n0.

To prove the Brauer-index restriction, take beta at exponent n_min. Its reduced norm eta=Nrd_(D/K)(beta) is integral and is a Weil p^(d n_min)-number in K. Matching powers gives

\[
\eta^{R/n_{\min}}=\alpha^{dR/n_0}.
\]

Thus every power of eta generates K, and its Honda–Tate division algebra has the same local invariants as D. It provides a central model of the same dimension g at exponent d n_min.

Central admissible exponents are closed under gcd: the Bezout construction above stays in K when both input Frobenii are central. Hence the least central exponent n0 divides every central admissible exponent, including d n_min. Since n_min divides n0, this gives

\[
n_0/n_{\min}\mid d,\qquad n_0/d\le n_{\min}\le n_0.
\]

The proof combines a general Frobenius only with the central Frobenius. It does not claim that two noncentral Frobenii commute, and does not conclude that all admissible exponents are multiples of n_min. The supplied caveat is correct.

## 3. FD2: finite radical-factor formula

For an admissible divisor exponent n=n0/t, choose beta as above and let L=Q(beta). Since L embeds in D, [L:Q] is at most M. The root of unity

\[
\zeta=\beta^t/\alpha
\]

belongs to L. If its order is m, then phi(m) is at most [L:Q], hence at most M. The stated integer B is therefore divisible by m and

\[
\beta^{tB}=\alpha^B.
\]

The minimal polynomial of beta over K is one of the irreducible factors in FD2. Because L embeds in D it satisfies r_f c_f=d.

Conversely take any factor f with r_f c_f=d and denote its root by beta. The equality beta^(tB)=alpha^B proves that beta is integral: it is integral over the ring of integers of K, which is integral over Z. Every complex embedding gives |beta|=p^(n0/(2t)), so it is a Weil p^(n0/t)-integer. Moreover K=Q(alpha^B) is contained in Q(beta), so the quotient field K[X]/(f) is exactly Q(beta), not a larger auxiliary field. The module criterion embeds it in D, and the Honda–Tate dimension calculation gives a model of the intended geometric class. Therefore T is exactly the set of lowering divisors t with a model at n0/t.

For t=1 the factor X-alpha has degree one and c_f=d; hence T is nonempty. FD1 reduces the unrestricted minimum to these divisors, yielding n_min=n0/max(T).

The number B is finite and computable. For example phi(m)^2/m is at least 1/2 by multiplication of the prime-power factors p^(a-2)(p-1)^2. Thus phi(m) at most M implies m at most 2M^2; a finite totient search suffices.

Finally, local invariant extension multiplies inv_v(D) by [L_w:K_v]. The index of a central simple algebra over a number field is the least common multiple of the denominators of its invariants. All invariants of D outside p and the real places vanish, and K and L have no real places. This gives exactly the formula for c_f in the statement. No global local-to-global embedding shortcut beyond this Brauer classification is being assumed.

## 4. FD3: the conditional class-number bound

Write h=h_K and s=[K:Q]. For each prime v|p put lambda_v=v(alpha)/(n0 v(p)), and write v(p)=e_v and [K_v:Q_p]=e_v f_v. Since the denominator of

\[
\operatorname{inv}_v(D)=\lambda_v e_v f_v\pmod{\mathbf Z}
\]

divides d, the number d e_v f_v lambda_v is an integer. Put N=d lcm(1,2,...,s). Then N e_v lambda_v is an integer for every v, and the integral ideal

\[
\mathfrak a=\prod_{v\mid p}\mathfrak p_v^{N e_v\lambda_v}
\]

satisfies a times its complex conjugate=(p^N). Here lambda_v+lambda_(bar v)=1, including the primes fixed by conjugation.

Since the ideal class group has order h, write a^h=(b). The element b is integral. There is a conjugation-fixed unit u with

\[
b\bar b=u p^{Nh}.
\]

Set gamma=b^2/u. It is integral, has ideal a^(2h), and satisfies gamma times its conjugate=p^(2Nh). Thus gamma is a Weil p^(2Nh)-integer with the same slopes as alpha. The ratio gamma^(n0)/alpha^(2Nh) is a unit with absolute value one under every embedding, so it is a root of unity. Consequently every positive power of gamma generates K: a further power equals a positive power of alpha. Honda–Tate gives a central model of the prescribed geometric class and dimension g. Therefore

\[
n_{\min}\le n_0\le 2h d\operatorname{lcm}(1,\ldots,s).
\]

If s is bounded by C(H) whenever h=H, this yields the supplied bound. In particular, finiteness of the collection of CM fields with a fixed class number gives such a degree bound and hence gives a bound on the minimum depending only on H and d. A family with those two invariants fixed and unbounded minimum would contradict that finiteness assertion.

The implication is correct and conditional. This independent review does not establish the conjectural finiteness of CM fields, nor a converse, nor sharpness. The attribution of the finiteness conjecture specifically to Stark should be checked against the author's chosen primary citation; it is not needed for the logical proof above.

## 5. FD4: the degree-three example

Let K=Q(sqrt(-2)), put pi=1+sqrt(-2), and set

\[
\alpha=3\pi=3(1+\sqrt{-2}).
\]

The conjugates of alpha are the roots of T^2-6T+27, and alpha is a Weil 27-number. The prime 3 splits as (pi)(bar pi). Its two valuations on alpha are 2 and 1, so the slopes are 2/3 and 1/3. The local degrees K_v/Q_3 are one. The Honda–Tate division algebra for alpha therefore has invariants 2/3 and 1/3, index 3, and gives a simple threefold over F_27.

No power of alpha is rational because the two valuations of alpha/bar alpha are nonzero. Since K is quadratic, every positive power of alpha generates K, so these endomorphisms remain the geometric endomorphisms after finite extension.

Choose beta with beta^3=alpha. The polynomial X^3-alpha is irreducible over K: alpha is not a cube because its prime valuations are 2 and 1. Since beta^3 generates K, its rational minimal polynomial is

\[
(T^3-\alpha)(T^3-\bar\alpha)=T^6-6T^3+27.
\]

All six roots have absolute value sqrt(3), so beta is a Weil 3-integer. At each of the two primes above 3, the valuations of a root are respectively 2/3 and 1/3. Each local extension has degree three and is totally ramified. Base extension therefore kills both local invariants. The Honda–Tate division algebra of beta is its degree-six field L, and its simple variety B over F_3 has dimension [L:Q]/2=3. Its Frobenius polynomial is the displayed polynomial, with multiplicity one.

Over F_27 its Frobenius is alpha and its polynomial is (T^2-6T+27)^3. The associated simple Honda–Tate variety has dimension three, so B over F_27 is simple. The same applies over every extension F_(27^r), because alpha^r generates K and leaves the slopes unchanged. If B split over any finite extension, it would split over a further extension of degree divisible by three; this is impossible. Hence it is geometrically simple. Its geometric endomorphism algebra is the index-three algebra over K already present over F_27.

For a central Frobenius at exponent n, the valuations at the two split primes of K must be 2n/3 and n/3, integers. Thus 3 divides n. The known model at exponent 3 proves n0=3. The model B/F_3 gives n_min=1, proving equality in the lower bound n0/d.

## Finding and external-input boundary

### Additional statement-only check: abelian CM center

The coordinator subsequently supplied the statement that if K/Q is abelian Galois, then p splits completely in K and n_min divides n0 divides 2h_K d. No proof was supplied or consulted. It has the following direct reconstruction.

Since K/Q is abelian, the decomposition groups at all primes above p are identical. Every element sigma of that group fixes every such prime, hence fixes the ideal of alpha. The quotient sigma(alpha)/alpha is consequently an algebraic unit. Every complex conjugate has absolute value one, so the quotient is a root of unity. A positive power alpha^N is fixed by sigma. The assumption that every positive power generates K forces sigma to be the identity. The entire decomposition group is trivial, so p splits completely, with ramification and residue degrees both one.

Now the denominator of each slope lambda_v is a divisor of d. The ideal construction in Section 4 can therefore take N=d, giving a central model at exponent 2h_K d. The central gcd argument in Section 2 yields the stronger divisibility n0 | 2h_K d, and FD1 gives n_min | n0. No defect was found in this additional statement under the supplied hypotheses.

FD1, FD2, and FD4 were reconstructed without a gap under the supplied hypotheses. FD3 was reconstructed as the exact conditional implication stated. The essential external inputs are Honda–Tate existence and uniqueness up to isogeny, its dimension and local-invariant formulas, the local/global Brauer classification, and the standard root-of-unity criterion for algebraic units with all conjugates of modulus one. These inputs were not proved from scratch in this note.

Primary literature was searched on 2026-11-27. Waterhouse's *Abelian varieties over finite fields* (1969), Annales scientifiques de l'École Normale Supérieure 4(2), 521–560, DOI 10.24033/asens.1183, was retrieved from https://www.numdam.org/item/ASENS_1969_4_2_4_521_0.pdf. Its SHA256 is `7be2bf9dde45454afa3dd9a0ea1ba05acbe952b6b573a0c37c2b1b8f0cccbb47` (4,549,114 bytes). Chapter 2, printed pp. 526–527, was read in extracted text and the crucial printed p. 527 was visually inspected at enlarged resolution because OCR damaged the formula. It explicitly gives the dimension identity ef=2g, the invariant f_v ord_v(pi)/a, vanishing away from p and real places, the denominator formula for e, and Honda's existence theorem. These agree with the inputs used above. The classification theorems themselves were cited, not re-proved in this review.

The author-hosted Waterhouse–Milne survey PDF at https://www.jmilne.org/math/articles/1971a.pdf was also opened but exposed no readable text in the web tool, and direct download returned HTTP 406. That failed access is not recorded as a source-proof check. The author's main paper must cite the exact verified Honda–Tate and Brauer statements; the logical reconstruction above specifies which formulas are required.
