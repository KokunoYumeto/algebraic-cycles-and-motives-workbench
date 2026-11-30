# Proof reconstruction and targeted check of FD1--FD4

Date: 2026-11-27. Checker: GPT-6 Astra Pro, root worker, inherited effort not separately exposed. The checker read STATEMENTS_FOR_BLIND_REVIEW.md and the author's short messages, including an earlier Bezout/norm/radical proof sketch, but not the author's written proof. This is a same-model full reconstruction and targeted proof check; it is not a strictly statement-only re-proof, a human check, or formal verification.

## Common-power input and realization lemma

Let D be the geometric division algebra of the simple geometric class, with CM center K and degree d. Let alpha in K be a central Frobenius at exponent n0. For any Frobenius beta of another model, geometrical isogeny and finite descent of an isogeny give a common exponent N such that beta^(N/n)=alpha^(N/n0). An arbitrary identification of geometric endomorphism algebras does not alter the latter central element. Thus K is contained in Q(beta), because every power of alpha generates K. At every finite valuation of Q(beta), the valuation of beta is n/n0 times that of alpha.

Conversely, suppose beta is a p^n-Weil integer lying in a field L embedded in D and a positive power of beta equals a positive power of alpha with the same exponent ratio. Honda--Tate attaches a simple abelian variety B to beta. Its local division-algebra invariant at a place w over p is its slope times [L_w:Q_p], and hence equals [L_w:K_v] inv_v(D). There are no real places and all other invariants vanish. Therefore its division algebra has the Brauer class of D tensor_K L. Because L embeds in the degree-d division algebra D, r=[L:K] and c=ind(D tensor_K L) satisfy r c=d. Honda--Tate's dimension formula gives 2 dim B=[L:Q]c=[K:Q]d=2 dim A. A common Frobenius power places B geometrically in the isogeny class of a power of A; the dimension equality makes that power one. This establishes the realization lemma and excludes a hidden dimension error.

## FD1

Choose integers a,b with an+bn0=gcd(n,n0)=g. The elements beta and alpha commute, so gamma=beta^a alpha^b is a well-defined element of Q(beta) embedded in D. All complex absolute values of gamma are p^(g/2). Its finite valuations are (g/n0) times those of alpha, hence nonnegative; away from p they vanish. Thus gamma is integral even if a or b is negative. The common-power equality gives a power of gamma equal to a suitable power of alpha. The realization lemma gives a model at exponent g. Minimality now forces n_min to divide n0.

The reduced norm Nrd_D/K(beta) is a central p^(dn)-Weil integer: one can check this after splitting D over an algebraic closure, or use Nrd(beta)=Norm_L/K(beta)^(d/[L:K]). Its common powers are corresponding powers of alpha^d. It therefore realizes the central class at exponent dn. The same gcd argument applied to two central Frobenii proves that the minimum central exponent divides every central admissible exponent. Thus n0 divides d n_min. Together with n_min dividing n0 this says n0/n_min divides d.

## FD2

Let B0=lcm{m:phi(m)<=M}, M=[K:Q]d. If n=n0/t is admissible, the element zeta=beta^t/alpha has a power equal to one, by the common-power relation. It lies in Q(beta), which has degree at most M. Its order m has phi(m)<=M and divides B0. Hence beta is a root of X^(t B0)-alpha^B0. Its irreducible factor over K has root field embedded in D, so r ind(D tensor_K L)=d.

Conversely, take any irreducible factor with that equality. The equality is precisely the field-embedding criterion for a central division algebra (the usually stated divisibility criterion becomes equality by ind(D)<=r ind(D_L)). Choose an embedding L into D. Its distinguished root beta is integral over O_K, hence over Z. At every complex embedding it has absolute value p^(n0/(2t)), and beta^(t B0)=alpha^B0. As n0/t is integral, the realization lemma supplies the required model. Also alpha^B0 generates K, so Q(beta) contains K; no excess field center has been tacitly introduced. The set of divisors contains t=1 via the factor X-alpha. Maximizing t therefore gives the stated exact minimum. The local-index formula is the standard restriction formula for Brauer invariants, followed by the least common multiple of their denominators.

## FD3

Write s_v for the slopes of alpha. At every v|p, d e_v f_v s_v is integral. If F=lcm_v f_v, the integer n=dF makes every n e_v s_v integral. Form the integral ideal I with these exponents; complex-conjugate slopes sum to one, hence I conjugate(I)=(p)^n. The power I^h is principal, say (a), for h=h_K. Then a conjugate(a)=p^(nh) epsilon with epsilon a totally positive unit of K^+. The integer a^2/epsilon is a p^(2nh)-Weil number with the required slopes and geometric class. This proves n0<=2 h d F and hence the conditional bound using f_v<=C(h). A fixed-h,d unbounded-minimum family forces unbounded degree and contradicts the assumed CM degree bound. No converse or unconditional Stark theorem is asserted.

## FD4

Take K=Q(sqrt(-2)), p=3, alpha=3(1+sqrt(-2)). Its norm is 27 and trace 6, so it is a 27-Weil integer. The prime 3 splits in K; since 1+sqrt(-2) has norm 3, the valuations of alpha at its two primes are 2 and 1. The resulting slopes are 2/3 and 1/3, and the geometric division algebra has invariants 2/3,1/3, hence degree 3. No central model can have exponent below 3 because its valuations would be nonintegral; alpha realizes exponent 3. The class is geometrically simple because no ratio alpha/conjugate(alpha) can be a root of unity: their valuations differ.

The polynomial X^3-alpha is irreducible over K, by the valuation-one prime. At both primes above 3 its root has valuation with denominator three (1/3 or 2/3), so the local field degree is three. These degrees kill both Brauer invariants, and its root field embeds in D. Its root beta is a 3-Weil number and Q(beta) has degree six. Thus X^6-6X^3+27 is irreducible over Q and gives an abelian threefold over F_3 with the desired geometric class. Therefore n_min=1 and n0/d=1. For completeness h_K=1 follows from the imaginary-quadratic Minkowski bound (2/pi)sqrt(8)<2.

## Scope of this check

The deductions were independently reconstructed. Honda--Tate, the central simple algebra field-embedding criterion, the local invariant restriction formula, and the Minkowski bound were used as foundational inputs, not re-proved from their original publications in this check. The author's source audit must provide the exact primary locators. No proof of an unconditional class-number-only bound is contained here.
