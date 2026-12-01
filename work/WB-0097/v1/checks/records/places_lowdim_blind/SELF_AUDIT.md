# Independent adversarial audit before freeze

## Verdict

The statement-only reconstruction produced a candidate complete proof of E.2.26. No counterexample to the theorem was found. The proof is contingent only on the named standard external inputs, not on an unproved Mumford–Tate or Hodge conjecture. A precise finite classical-group theorem locator should be added for publication, as recorded in L7.

The following are actual tests of possible failure, not claims about any unseen supplied proof.

## 1. Quartic action versus the CM field

Potential obstruction: perhaps `F_cm` already contains the quartic splitting field and excludes the requested permutation.

Resolution: `F_cm=C_0^ab` with `C_0=Q^tr(i)`. The image of `Gamma_{C_0}` in the specified `S_4` extension is `A_4`, and its commutator image is `V_4`. The target double transposition survives. The statement-file hash was checked, and independent symbolic calculations gave discriminant `-283`, irreducibility modulo 2, and a linear-times-irreducible-cubic factorization modulo 7.

## 2. Density is not enough

Potential obstruction: use finite-stage density and assert that a countable intersection of dense sets remains nonempty.

Counterexample to that inference: in `Zhat`, let `a` have component `-1` at 3 and `1` at every other prime. Both `Z` and `a Z` are dense subgroups. Their intersection is `{0}`: an equality `m=a n` forces `m=n` in `Q_2` and `m=-n` in `Q_3`, hence `m=n=0`. In particular their intersection misses every open coset not containing 0. Translates can even give two disjoint dense sets.

Resolution in the proof: each entire adelic matrix is frozen, giving nested compact nonempty fibers. The relative kernel is handled before the next choice, so no Baire-category argument is used.

## 3. Finite local points do not settle the real torsor

Potential obstruction: simply connectedness plus finite local points might be used to assert rational triviality without a real check.

Concrete model of the issue: over `Q(i)`, the Hermitian forms `diag(1,1,-1)` and `diag(-1,-1,-1)` have the same dimension and determinant and are locally isometric at finite places, but have different real signatures. Their determinant-preserving isometry torsor illustrates the possible real obstruction for `SU(2,1)`.

Resolution in the proof: in the only relevant unitary case, the tangent multiplicities are fixed because `sigma` fixes the imaginary-quadratic field and its embeddings. Ample conjugate polarizations then have the same signature. The fixed determinant CM motive can be matched because `U(2,1)(R) -> U(1)(R)` is surjective. The Hasse principle is applied only afterwards.

## 4. Hodge-maximality is not automatic in the stated class

Potential obstruction: quote Cadoret–Moonen's full adelic open-image theorem for arbitrary CM factors.

Resolution: no Hodge-maximality assumption is made. The verified input is openness in the Shimura-tower image. Its intersection with the derived group is open by simple connectedness and strong approximation. The proof explicitly separates these claims.

## 5. An infinite base extension can destroy openness

Potential obstruction: a finite-base adelic open image is assumed to stay open over `F_cm`, or after fixing an earlier complete torsion field.

Resolution: the old Tate kernel is intersected at the finite-base stage, where the kernel of derived groups is a product of simply connected factors. Complex conjugation normalizes this kernel. Commutators with it land in `Gamma_{C_0}`; commutators among those land in `Gamma_{F_cm}`. The cofinite-prime part of Lemma 6.1 proves actual adelic openness, not merely openness in each prime separately.

## 6. Bad primes and uniformity

Potential obstruction: the local images could have nontrivial index at infinitely many primes, leaving a subgroup of empty adelic interior.

Resolution: finite normal generation gives the full finite group outside a finite exceptional set, and the explicit congruence-layer argument gives the full integral group there. Only finitely many local images are shrunk. This is why the simply connected integral models matter.

## 7. Diagonal relations between geometric factors

Potential obstruction: falsely assume that all nonisogenous low-dimensional factors have independent Hodge or Galois groups.

Resolution: no such independence is asserted. A connected subdirect subgroup of products of simply connected derived groups is still simply connected; possible diagonal factors are retained. The same decomposition makes the old derived-group projection split on rational points and makes real `H^1` detectable on the simple-factor targets.

## 8. Tensor subquotients can have non-simply-connected groups

Potential obstruction: a tensor construction such as a symmetric square can have an adjoint group, even when the original `H_1` group is simply connected.

Resolution: the finite exhaustion always retains the original `H_1` generators. The group to which strong approximation is applied is the group of the full generated category with those faithful generators, not the possibly non-simply-connected group of an isolated quotient representation.

## 9. Integral lattices and projector conventions

Potential obstruction: a rational isomorphism of motives might only identify some abstract integral form, or assume a rational projector splits integrally.

Resolution: the chosen matrix is simultaneously rational and an actual adelic lattice automorphism. Applying `Q intersect Zhat=Z` to it and its inverse identifies the embedded actual lattices. Projector image and intersection lattices are then carried to their correspondingly labelled lattices by the exact formulas in Section 9.

## 10. Arbitrary models and Artin labels

Potential obstruction: a proof for abelian varieties over `Q` might overlook arbitrary geometric varieties or the finite-field-labelled maps.

Resolution: every finite model is included by Weil restriction. Its complex homology is the direct sum of the actual lattices over embeddings of the field of definition. Actual Galois transport permutes these summands with exactly the required Artin action, so preservation of the whole lattice gives preservation of every summand lattice. All additional labelled maps commute after completion and hence integrally.

## 11. “Specified” versus merely existential

Potential obstruction: the proof could supply an unspecified nonempty intersection.

Resolution: fix enumerations and choose the first eligible rational matrix in each exact fiber. Include the Weil restrictions of a fixed elliptic curve over every finite field. The total Tate representation is then faithful, so the nested intersection is a singleton. This is a specified mathematical selection; no effective algorithm is claimed.

## Remaining comparison priorities

1. Confirm that the supplied proof, if any, fixes the full CM quotient before using a simply connected torsor.
2. Compare its treatment of the unitary threefold real place with the determinant-and-signature argument above.
3. Compare its infinite-base relative-image lemma with Proposition 7.1, including supported single-prime lifts and the cofinite-prime normal-generation step.
4. Check that its compactness construction freezes whole matrices rather than congruences.
5. Add precise theorem locators for finite classical-group perfection and simplicity; the current reconstruction states and uses the exact facts but does not pretend that an unopened book was checked line by line.
