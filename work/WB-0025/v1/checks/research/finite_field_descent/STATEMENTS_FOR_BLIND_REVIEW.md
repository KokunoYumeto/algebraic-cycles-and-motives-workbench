# A15 statements for independent statement-only reconstruction

Let A be a geometrically simple abelian variety over an algebraic closure of F_p. Suppose D = End^0(A) is a division algebra of degree d over a CM field K. Let n0 be the least positive exponent for a model in the geometric isogeny class whose Frobenius is central in D, and fix one such Frobenius alpha in K at exponent n0. Every positive power of alpha generates K. Write g=dim(A) and M=[K:Q]d=2g.

## Candidate theorem FD1: divisor reduction

If the geometric isogeny class of A has a model over F_(p^n), it has a model over F_(p^gcd(n,n0)). Consequently its unrestricted minimum n_min divides n0, and n0/n_min divides d. In particular n0/d <= n_min <= n0. The statement concerns the minimum, and does not assert that all admissible exponents are multiples of n_min.

## Candidate theorem FD2: radical factor formula

Put B=lcm{m>=1: EulerPhi(m)<=M}. This is a finite, explicitly computable positive integer. For every t dividing gcd(n0,d), factor over K the polynomial X^(tB)-alpha^B. For any irreducible factor f let L_f=K[X]/(f) and r_f=deg(f), and let c_f be the index of the central simple algebra D tensor_K L_f. Define
T={t | gcd(n0,d): at least one such factor satisfies r_f*c_f=d}.
Then T contains 1 and
n_min = n0 / max(T).
The index c_f equals the least common multiple of the reduced denominators of [L_(f,w):K_v] inv_v(D), over finite v|p and all w|v (K and L_f have no real places).

The result is a finite divisor and radical-factor formula. It is stronger than unrestricted Weil-polynomial enumeration. It is NOT claimed to evaluate the maximum by class numbers and d alone.

## Candidate corollary FD3: dependence on Stark's conjecture

Assume that for each positive integer H, the degrees of CM fields of class number H are bounded by C(H). Then every such geometric class with h_K=H and Brauer index d has n_min <= 2 H d lcm(1,2,...,C(H)). Therefore Stark's conjecture that there are only finitely many CM fields of each fixed class number implies the existence of an upper bound depending only on h_K and d. Any sequence with fixed h_K,d and unbounded minimum would contradict Stark's conjecture. Neither implication asserts the converse or sharpness.


## Candidate example FD4: maximal lowering factor

The polynomial P(T)=T^6-6T^3+27 is the Frobenius polynomial of a geometrically simple abelian threefold B/F_3. Its geometric rational endomorphism algebra has degree d=3 over K=Q(sqrt(-2)), with invariants 1/3 and 2/3 at the two primes above 3. Its least exponent for a central-Frobenius model is n0=3, whereas its unrestricted minimum exponent is 1. Thus n0/d <= n_min can be an equality with noncommutative geometric endomorphisms and CM center.


## FD7: abelian CM center (additional statement already reviewed)

In the setup above, suppose K/Q is abelian. Then p splits completely in K and n_min divides n0 divides 2h_Kd. This statement was sent without a proof to the separate reviewer and independently reconstructed in the final mathematical subsection of research/independent_reviews/FD1_FD4_BY_FUNDAMENTAL_GROUP.md. It does not assert sharpness or a bound for arbitrary CM centers.
