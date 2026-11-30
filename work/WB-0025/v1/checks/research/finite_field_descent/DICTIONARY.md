# Dictionary for finite-field descent

## The geometric object and its arithmetic incarnations

The fixed object is a geometrically simple abelian variety over an algebraic closure of a finite field, taken up to isogeny. Its endomorphism division algebra D is a rational correspondence algebra. Its CM center K records the eventual Frobenius field after all endomorphisms are defined. An exponent n is admissible when the geometric class is represented over F_(p^n). The least central exponent n0 and the unrestricted minimum n_min measure two different descent problems; a noncentral Frobenius need not commute with every geometric correspondence before extending the ground field.

The connection with Grothendieck’s programme is precisely cote 15 scan 100 (manuscript footer 99), which lists arithmetic conditions on Frobenius eigenvalues and conjectures their geometric realization. The result here treats weight one with a fixed geometric isogeny class. It does not identify the whole motivic Galois group or prove the full realization assertion.

## FD1: compatible Frobenius and exponent divisibility

In arithmetic-geometric language, every model Frobenius beta becomes a power of the stable central Frobenius alpha after a common finite extension. In the category of abelian motives up to isogeny this says the two arithmetic descent data agree after restriction to one open subgroup of the procyclic finite-field Galois group. The common power is an equality inside D, stronger than equality of slopes alone.

Because alpha is central, Bezout’s identity combines beta and alpha to a Frobenius at gcd(n,n0). Its positive power is a positive power of alpha; therefore it is still integral and has weight one at the smaller field. Reduced norm converts beta into a central Frobenius at exponent dn. The central formula then gives n_min|n0 and n0/n_min|d. The geometric realization is carried by the compatible-element lemma and Honda–Tate’s dimension formula, not merely by the numerical weights.

## FD2: exact minimum as a finite radical and Brauer test

An exponent n0/t can occur only for t|gcd(n0,d). The equation beta^t/alpha being a root of unity converts descent into a finite family of radical extensions after a uniform cyclotomic power. A field L containing a candidate beta sits inside the rational correspondence algebra D exactly when [L:K] ind(D tensor_K L)=d. Local Brauer invariants make this equality computable place by place.

The equality is essential: it says the candidate has exactly the original motivic dimension. Dropping it can replace a simple geometric class by a geometric power or by a class with a different division algebra. This gives the exact finite maximum formula n_min=n0/max T, and explains the failure in Thakur’s prime-ideal argument.

## FD3: class numbers, unit norms and the degree gate

The central ideal I specifies the desired p-adic multiplicities of the Frobenius correspondence. Its class order is the obstruction to a generator. The positive-unit norm class is the obstruction to making that generator a Weil number with the prescribed complex absolute values. The latter has order at most two; it cannot itself give arbitrarily large descent minima.

Brauer denominators control slopes only after multiplication by local residue degrees. Consequently the proved uniform estimate retains lcm f_v. A bound on the degrees of CM fields at fixed class number removes that last dependence, and Stark’s conjecture provides such a bound conditionally. The conditional implication does not turn the general sharp bound into an established theorem, and no converse is asserted.

## FD4 and the inherited counterexample

The F_3 threefold with polynomial T^6−6T^3+27 demonstrates maximal noncentral lowering: local cubic ramification kills the two invariants 1/3 and 2/3, so a cubic radical embeds in D and n_min=n0/d=1. Its finite-field endomorphism algebra is a field, whereas its geometric correspondence algebra is noncommutative.

The inherited F_512 threefold with polynomial (T^2−24T+512)^3 shows the opposite possibility. The ideal-class obstruction and the local impossibility of a quadratic cyclotomic subfield force every model Frobenius to be central, so n_min=n0=9. The two examples explain why ideal classes alone do not determine the noncentral minimum.

No additional claim in lambda-rings or K-theory is made. Reduced norm here is the standard operation of a central simple algebra; identifying it with a separate integral lambda-ring construction would require hypotheses and a construction not supplied by these proofs.


## FD7: abelian CM geometric center

When the stable CM center K is abelian over Q, all decomposition groups above the characteristic coincide. Their action on the central Frobenius changes it by roots of unity, so stability forces these groups to be trivial. The characteristic therefore splits completely. The slope denominator is exactly the geometric division index, and the central ideal/unit formula gives n_min divides n0 divides 2h_Kd. In the correspondence-algebra formulation, abelian symmetry of the center removes the local residue-degree factor from the descent bound. This is a proved restricted bound, not a solution of the arbitrary-CM sharp-bound question. Its proof is Proposition prop:abelian-center; its separate statement-only check is the abelian-center subsection of FD1_FD4_BY_FUNDAMENTAL_GROUP.md.

## FD8: class one with a nonabelian CM center

The explicit sextic CM field in Proposition `prop:class-one-nonabelian` has class number one. Its three-dimensional finite-field isogeny class has commutative geometric endomorphism algebra, so its geometric Brauer index is also one, but every model exponent is divisible by three and the exact minimum is three. The field is not Galois over Q: a Galois sextic CM field would have central complex conjugation and hence cyclic group of order six, supplying an imaginary quadratic subfield, which the explicit field does not have.

The proof bridge is arithmetic rather than a numerical guess: the real cubic and quadratic CM extension identify the field, an order-discriminant Minkowski bound plus explicit norm generators prove class number one, and local residue degrees three cancel the slopes 1/3 and 2/3 in Honda–Tate's Brauer invariants. Stable Frobenius powers retain the whole field, while the valuation denominators force the exponent multiple of three. The exact integer certificate and a fresh statement-only reconstruction checked these steps by different arithmetic routes.

This example refutes the universal estimate `n_min <= 2 h_K d` beyond abelian CM centers. A single example with `(h_K,d)=(1,1)` does not exclude a larger bound depending only on those invariants, and is not an unbounded fixed-invariant family.

## FD9: prime half-degrees and the uniform-bound obstruction

For a CM field K of degree twice an odd prime ell, with no imaginary quadratic subfield, Proposition `prop:prime-half-degree` constructs infinitely many characteristic primes and geometric isogeny classes of dimension ell with endomorphism field K for which `ell | n_min | 2 ell h_K`. Its statement includes the full geometric dimension and commutative endomorphism algebra, so the Brauer index is one throughout.

The Galois-closure action on the embeddings has an element of order ell. Central complex conjugation pairs its two ell-cycles; Chebotarev supplies infinitely many primes with the two residue-degree-ell places required by the construction. Principalizing a prime ideal after its class order gives a norm-controlled Weil number; the chosen two slopes are 1/ell and (ell-1)/ell. Local degree ell makes the Brauer invariants vanish. The absence of an imaginary quadratic subfield forces every positive Frobenius power to generate K, and a compatible gcd Weil-number argument forces every model exponent to be divisible by ell.

Consequently, any bound depending only on `(h_K,d)` would bound these prime half-degrees within a fixed class number. This is a precise necessary condition, not a converse and not a proof of infinitely many such fields with bounded class number. It therefore sharpens the remaining arithmetic test while leaving the unrestricted uniform-bound question open.
