# Independent reconstruction of the PLACES statement sheet

3 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, separate review-surfaces instance. Input read: only `../E_IIIA_05_PLACES/STATEMENT_ONLY.md`. No PLACES source or proof was opened before this record. This is a partial independent derivation, followed later by a targeted reading; it does not certify a complete independent proof of Theorems A and B.

## Kernel calculation reconstructed

Let T be an automorphism of the integral Betti diagram whose action on all Artin algebras is the identity. Fix a geometric abelian variety A and put Lambda=H_1(A(C),Z). Every finite-index superlattice Lambda' of Lambda in Lambda tensor Q determines a finite subgroup Lambda'/Lambda of A(C), hence an algebraic isogeny quotient A -> A/(Lambda'/Lambda). These quotients and their maps occur among the specified labelled objects. The rational automorphism T_A therefore preserves every Lambda'.

For a prime l and a nonzero x in Lambda/lLambda, apply this to Lambda+(1/l)Zx. It follows that the reduction of T_A modulo l preserves every line. A linear automorphism of a vector space of dimension at least two preserving every line is scalar: apply it to basis vectors e_i, then to e_i+e_j. Therefore every off-diagonal entry of T_A and every difference of diagonal entries is divisible by every prime, and so is zero. Thus T_A=m_A id, with m_A an integer; invertibility gives m_A=+1 or -1. Applying the same argument to A x B and using the labelled projections shows m_A=m_B. This applies within both universal diagrams because their generators are closed under products and isogeny quotients. The cohomology algebra of an abelian variety is the exterior algebra on H^1, so the common sign acts by its i-th power on H^i. The specified tensor, dual and projector operations propagate exactly this weight sign to every object. Both signs preserve the labelled maps. This reconstructs the kernel {1,w}. Consequently each nonempty fiber of Artin restriction has two elements, by the elementary coset formula for a group homomorphism.

The argument uses actual quotient morphisms and their homology lattices. It does not replace lattice equality by equality of ranks or by an abstract rational isomorphism.

## Integral constraint in an arbitrary Artin fiber

Write T_A for an integral comparison inducing sigma on geometric labels and rho_A(sigma) for the stated torsion comparison. The quotient maps with every finite subgroup impose that rho_A(sigma)^{-1} composed with the completed T_A preserves every sublattice of the completed homology. At each prime the same line argument, now modulo l^r for every r, forces a scalar unit u_l. Products make these scalars independent of A. Thus the remaining ambiguity is a common u in Zhat^*. This reconstructs the local scalar constraint; it does not alone identify which sigma occur, or replace u by an ordinary integer.

For sigma fixing F_cm, the asserted canonical CM comparison would turn this scalar constraint into u=+1 or -1 by evaluating on one nonzero CM object and comparing two rational linear maps: a rational scalar that is a unit at every prime and maps an integral lattice bijectively to itself is +/-1. With that input the lattice condition defining Sigma_F is exactly the required condition on every abelian generator. Tensor and labelled-map equations then descend from completed equations by injectivity of the integral groups into their completions. This paragraph identifies the missing CM input; it is not recorded as an independent proof of that input.

## Field-intersection step reconstructed

For the proposed CM image, the group-to-place calculation is exact. Let F=F_cm and k_0=k intersect F. Compatible embeddings of k and the Galois extension F extend to their compositum: k and F are linearly disjoint over k_0. Therefore a pair of embeddings of k differing by an automorphism fixing F exists exactly when the restrictions to k_0 coincide; composing by complex conjugation gives the equality of archimedean places in the statement.

There is also a direct check of the last assertion of Theorem A once the finite-detection equivalence is available. If k is contained in F, equality of places on k intersect F is equality on k, and there are only finitely many pairs of places; combine one finite obstruction diagram per distinct pair. Conversely suppose k/k_0 is proper but restriction on archimedean places were injective. A complex place of k_0 would have [k:k_0]>1 extensions, so k_0 must be totally real. Above a real place, injectivity forces one complex place and degree two. Thus k is a totally imaginary quadratic extension of the totally real k_0, hence is CM and lies in F, a contradiction. This proves that a proper k/k_0 leaves a pair of places inseparable by the asserted comparison criterion.

## Obligations not independently reconstructed

I have not reconstructed from statements alone (i) that the universal integral CM Artin image is exactly Gamma_Fcm union c Gamma_Fcm, including the reverse inclusion using all finite CM fields; (ii) that every sigma fixing F_cm has an algebraic canonical comparison with exactly its torsion action; or (iii) finite satisfiability implies a whole comparison. Ordinary compactness of GL_n(Z) cannot establish (iii), since GL_n(Z) is not compact. A proof must supply finite normalized fibers or another justified compactness mechanism. These are the focused checks for the subsequent full referee reading.

Seal: this file was written before opening either the posted or revised PLACES proof. Its SHA-256 is recorded in the accompanying communication.
