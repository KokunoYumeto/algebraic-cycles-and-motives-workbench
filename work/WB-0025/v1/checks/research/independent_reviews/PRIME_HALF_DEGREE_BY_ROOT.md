# Independent statement-only reconstruction: prime half-degree test

Date: 2026-11-27, begun after checkpoint06. Checker: GPT-6 Astra (ChatGPT Pro mode), root; inherited effort not separately exposed. Before this outcome I opened only STATEMENT_PRIME_HALF_DEGREE.md, not PRIME_HALF_DEGREE_BOUND_TEST.md or a proof/certificate for this statement. I had previously checked the explicit class-one sextic example and the central-minimum theorem. The present argument reconstructs the proposed general prime-degree statement, including the divisibility on the right, without opening its author's proof.

**Outcome: the entire stated theorem passes under the expressly permitted classical inputs.** Chebotarev, ideal-class principalization, elementary CM/Galois theory, and Honda--Tate with its local invariant/dimension and finite-extension formulas are granted. The elementary root-of-unity fact used below is justified explicitly.

## 1. A splitting type available infinitely often

Let M be the normal closure of K over Q. It is a CM field; its complex conjugation c is central.

The action of G=Gal(M/Q) on the 2ell embeddings of K is faithful, because M is the normal closure. Its order is divisible by ell by transitivity. Choose g in G of order ell by Cauchy. Its permutation consists of ell-cycles and fixed points. If it fixed one embedding, centrality of c would force the conjugate embedding also to be fixed. Nontriviality in the faithful action implies an ell-cycle. The conjugate of that cycle is another ell-cycle or the same cycle. It cannot be the same: c is fixed-point-free on the embedding set, and an odd-cardinality g-orbit cannot admit a fixed-point-free involution. Thus the two cycles occupy all 2ell embeddings. They are exchanged by c. This is the needed splitting type; no unproved assertion about a real normal closure is used.

Chebotarev supplies infinitely many rational primes p, unramified in M, whose Frobenius conjugacy class is that of g. Such a prime has exactly two primes P and bar P in K, both unramified and of residue degree ell, with pO_K=P bar P. We use one such p from now on.

## 2. A Weil number with the required slopes

Put h=h_K. Principalization gives P^h=(a) for an algebraic integer a. Set

    beta = p^h a/bar a.

Its valuations at P and bar P are 2h and 0; every other finite valuation is zero. It is therefore an algebraic integer. Also beta bar beta=p^(2h). Thus beta is a p^(2h)-Weil number.

Define

    alpha = p^(2h) beta^(ell-2),       n0=2ell h.

Then alpha bar alpha=p^n0 and the two valuations of alpha are 2h(ell-1),2h. It is an integral p^n0-Weil number. Its normalized slopes are (ell-1)/ell and 1/ell.

For every positive m, the valuations of alpha^m at the conjugate primes differ, so alpha^m is nonreal. Its generated field is stable under conjugation, because bar(alpha^m)=p^(m n0)/alpha^m. A conjugation-stable nonreal subfield of a CM field is CM. Its degree divides 2ell and is even, hence is either 2 or 2ell. The former is excluded by hypothesis. Thus Q(alpha^m)=K for every m>0.

At the two p-adic places, Honda--Tate's local invariant is the slope times [K_P:Q_p]=ell, and is therefore an integer. The invariants at other finite places and at infinity vanish, because K is CM. The division algebra associated with alpha is consequently K itself, and the dimension formula gives ell. After every finite extension, the Frobenius field stays K and the same normalized slopes give the same zero invariants. Its irreducible Frobenius polynomial has degree 2ell throughout. The resulting abelian variety is geometrically simple, and the union of its finite-extension rational endomorphism algebras is K. Its geometric Brauer index is one.

## 3. Necessity of ell dividing every exponent

Transport the Frobenius of any model at exponent n through a geometric isogeny into End^0(A)=K. It is an algebraic integer of K and a p^n-Weil number. Its two Newton slopes are the slopes above, possibly interchanged. Since p is unramified, its valuations are integers, namely n/ell and n(ell-1)/ell. Hence ell divides n. In particular ell divides n_min.

## 4. Why the minimum divides the constructed exponent

This last assertion is stronger than n_min<=n0 and needs an argument. Let pi be the Frobenius of a model at exponent n. Replace it by bar pi if necessary so that its valuation at P is n(ell-1)/ell and the other is n/ell. The two conjugate Weil numbers define the same Honda--Tate isogeny class, so this choice does not change the assertion.

Let e=gcd(n,n0), and choose integers u,v with un+v n0=e. The element

    gamma=pi^u alpha^v

has valuations e(ell-1)/ell,e/ell, and no others. These are nonnegative integers since ell divides n and n0. Hence gamma is integral. Every complex absolute value is p^(e/2), even when u or v is negative, so gamma is a p^e-Weil number. Its powers generate K by the same unequal-valuation/CM-subfield argument, and its Honda--Tate algebra is K.

The element gamma^n0/alpha^e is a unit at every finite place and has absolute value one at every complex embedding. It is a root of unity: all powers are algebraic integers of bounded degree whose elementary-symmetric polynomial coefficients are bounded, so only finitely many minimal polynomials and finitely many roots can occur. Two powers coincide. Thus some power of gamma^n0 equals the corresponding power of alpha^e. The two abelian varieties become isogenous over a common finite extension. Therefore e is itself an admissible model exponent for the same geometric isogeny class.

Apply this with n=n_min. Minimality gives e=n_min, so n_min divides n0=2ell h_K. Combined with Section3 this proves

    ell | n_min | 2ell h_K.

## 5. Exact implication and limitation

If B(H,1) bounds every such minimum at class number H, then ell<=n_min<=B(H,1). It therefore bounds the prime half-degrees of fields in this subclass with class number H. No existence of a fixed-H unbounded-degree family is proved here, and no bound for all CM fields is deduced. This is a necessary-condition result, not resolution of the remaining h_K,d-only bound question.

## Review scope

The full argument is the direct two-cycle construction, explicit ideal/Weil calculation, Honda--Tate analysis, valuation obstruction, and gcd construction. No author proof was opened before this completed outcome.
