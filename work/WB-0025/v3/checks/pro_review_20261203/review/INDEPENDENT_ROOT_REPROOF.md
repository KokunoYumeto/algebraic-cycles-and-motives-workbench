# Independent reconstruction from the statement alone

Date: 3 December 2026. Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, continuation root. This record was written before opening the posted Thakur-descent paper, its source, or its proof. The input was the statement-only message from the review worker. The proof below uses the Honda–Tate classification with its local-invariant formula and the standard centralizer theorem for a field embedded in a central division algebra. Exact primary-source locators are a separate verification step; no source reading is implied by this record.

## The supplied statement and notation

Fix a prime p and a geometrically simple abelian variety A over the algebraic closure of F_p. Its geometric endomorphism algebra is a central division algebra D over a CM field K, with degree d. A model at exponent n is an abelian variety over F_(p^n) geometrically isogenous to A. Let n_min be the least exponent and n_0 the least exponent of a model whose Frobenius is central in D. Choose its central Frobenius alpha in K. Every positive power of alpha generates K over Q.

The requested assertions are: existence at n implies existence at gcd(n,n_0); n_min divides n_0 and n_0/n_min divides d; and the finite radical-factor test with b=lcm{m:phi(m)<=M}, M=[K:Q]d, recovers n_min from the factors of X^(tb)-alpha^b for t dividing gcd(n_0,d).

## A realization lemma

Let gamma be an element of D, and suppose that for positive integers h,n one has gamma^(n_0 h)=alpha^(n h). Then gamma is a p^n-Weil number: it is integral because a positive power is integral, and every complex absolute value is p^(n/2). Further, K is contained in Q(gamma), because alpha^(nh) generates K. Put L=Q(gamma)=K(gamma), and r=[L:K].

The embedding L into D makes the centralizer C_D(L) a central division algebra of degree d/r over L, and D tensor_K L is a matrix algebra over that centralizer. For a place w of L above a p-adic place v of K, the relation between the powers gives

    ord_w(gamma) / ord_w(p^n)
      = ord_v(alpha) / ord_v(p^n_0).

Consequently the Honda–Tate invariant at w for gamma is [L_w:K_v] times inv_v(D). At finite places away from p both invariants vanish, and all archimedean places of L are complex because K is CM. Thus the division algebra attached to gamma is the division part of D tensor_K L. Its degree is d/r. The abelian variety attached to gamma has dimension [L:Q](d/r)/2=[K:Q]d/2=dim A.

After the extension to exponent nn_0h, its Frobenius is alpha^(nh). The central model of A, extended to the same field, has that Frobenius as well. Equality of the Weil polynomial, including the multiplicity just computed, gives an isogeny over that finite field. Hence gamma realizes a model of the geometric isogeny class of A at exponent n. This establishes the realization lemma without requiring a descent of a prescribed polarization.

## Gcd descent

Take a model at exponent n and transport its Frobenius beta into D by a geometric quasi-isogeny to the central model. The quasi-isogeny is defined over a finite extension. After enlarging that finite field, there is h>0 with

    beta^(n_0 h)=alpha^(n h).

For g=gcd(n,n_0), choose integers a,c with an+cn_0=g, and define gamma=beta^a alpha^c. Negative powers make sense in the division algebra. The factors commute because alpha is central. Then

    gamma^(n_0 h)=alpha^(g h).

The realization lemma gives a model at exponent g. Applying this with n=n_min proves n_min|n_0, since g<=n_min and minimality forces equality.

## The quotient divides the division-algebra degree

For a model at exponent n with Frobenius beta, take eta=Nrd_(D/K)(beta). Reduced norm applied to the preceding power relation gives

    eta^(n_0 h)=alpha^(n d h).

The realization lemma yields a central model at exponent nd. The same Bezout construction, now entirely in K, applied to eta and alpha gives a central model at exponent gcd(nd,n_0). The definition of n_0 implies n_0|nd. Taking n=n_min and using n_min|n_0 proves n_0/n_min|d. The displayed upper and lower bounds follow.

## The finite radical-factor test

Write t_*=n_0/n_min. The preceding argument shows t_* divides gcd(n_0,d). Let beta be Frobenius of a minimum model and L=K(beta). A power relation implies zeta=beta^(t_*)/alpha is a root of unity in L. The field L embeds in D, so [L:Q]<=M. Its root-of-unity order m satisfies phi(m)<=[L:Q]<=M, hence m divides b. Therefore beta^(t_*b)=alpha^b. Its irreducible factor f over K has r_f=[L:K], and the centralizer theorem gives r_f ind(D tensor_K L)=d. This proves t_* belongs to T.

Conversely, take t in T and a root beta of a qualifying factor. The identity beta^(tb)=alpha^b proves that beta is an integral p^(n_0/t)-Weil number, and that K is contained in Q(beta), since alpha^b generates K. Thus L_f=Q(beta). The local-invariant computation in the realization lemma applies verbatim; the degree condition r_f c_f=d makes the associated simple abelian variety have dimension dim A. After a finite extension its Frobenius is alpha^b, so it has the required geometric isogeny class. It follows that n_0/t>=n_min, or t<=t_*. Therefore max T=t_* and n_min=n_0/max T.

For t=1, X^b-alpha^b has the factor X-alpha, with r=1 and c=d, proving 1 belongs to T directly. The formula for c_f is the local-invariant formula for the Brauer index over a number field: the index is the least common multiple of the denominators of the local invariants. No real contribution occurs because K and L_f have no real places, and the finite contributions away from p vanish.

Finally, two compatible choices alpha and alpha' of central Frobenius at exponent n_0 have equal powers after a common finite-field extension. Their ratio is a root of unity in K. Its order m has phi(m)<=[K:Q]<=M, so (alpha')^b=alpha^b. This proves independence of the test.

## Outcome and limits

The main divisibility and finite radical-factor criterion have a complete independent reconstruction from the stated hypotheses, by the same model. This record does not check the numerical examples, class-number estimates, or the posted exposition. It asserts no description of all admissible exponents as multiples of n_min. The exact primary inputs and their scope remain to be matched against their sources before the final source-verification event is entered.
