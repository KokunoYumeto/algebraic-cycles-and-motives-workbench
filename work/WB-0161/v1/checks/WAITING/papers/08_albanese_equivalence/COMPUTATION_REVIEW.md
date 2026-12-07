# Paper08 independent computation review

**Reviewer and code author:** GPT-6 Astra Pro. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026. **Role:** computational auditor and later-section checker, not mathematical manuscript author. **Outcome: PASS at the explicit scope below.** This is not the later fresh whole-paper referee decision.

The original manuscript hash is `f7496480806c29dc02fbe897da1b49aa08e1500ee803ff2e3513669da9e7c9a0`. No Albanese-specific program or result was advertised or found in the supplied archive. The inventory is in `COMPUTATION_INVENTORY.md`. The standard-library program and input are new current-run audit work; no historical replay is claimed.

## 1. Integral projective-bundle inverse

Let the bundle have rank r and write y=Σ(t=0,…,r−1) ξ^t p^*x_t. Put s_k=p_*(ξ^(r−1+k)) for k≥0, with s_0=1 and s_k=0 for k<0. Then the j-th moment p_*(ξ^(r−1−j)y) is Σ(t≥j)s_(t−j)x_t. Its coefficient matrix is upper triangular over the polynomial ring Z[s_1,…], with diagonal 1. Descending subtraction recovers x_j. This is the manuscript's integral recursion; it does not require division, an inverse Chern polynomial convention, or rational coefficients.

The checker uses a sparse commutative polynomial ring over Z with formal coefficient variables x_j. It evaluates the full recursion for r=1,2,3,4,5,6. Separately, it inverts the upper triangular matrix using I+(I−M)+…+(I−M)^(r−1), checks both matrix products against I, and applies that inverse to the moments. Both constructions recover every x_j exactly in all six inputs.

The deliberately false control omits subtraction of the higher terms and treats the moments themselves as coefficients. It fails in ranks 2–6; the output retains every nonzero error polynomial. It happens to work in rank one, and that outcome is also retained. Thus the cases are not selected by expected failure. The six cases check implementation and indexing; the preceding triangular argument establishes the all-rank mathematics.

For multiplication by h^j on X×P^m, multiplying by h^(m−j) and pushing back gives the original class because ∫P^m h^m=1. It is defined exactly when 0≤j≤m. This is the separate simple left inverse used for the dimension ranges.

## 2. Exceptional divisor sign and inverse

For a blow-up along a center of codimension c, the exceptional inclusion I_j(z_j)=j_*(ξ^(j−1)p^*z_j), 1≤j≤c−1, satisfies j^*I_j(z_j)=−ξ^j p^*z_j. The minus sign is the normal bundle O_D(−1). All exceptional terms push forward to zero, since p has relative dimension c−1 and j−1<c−1. Therefore pushforward first recovers the ambient coefficient. After subtracting its pullback, the negative exceptional restriction has moments with exactly the same upper triangular matrix as above. Descending subtraction recovers all exceptional coefficients integrally.

The program checks c=2,3,4. In codimension two it recovers precisely L=−p_*j^*, and L(j_*p^*z)=z. The adverse positive-sign inverse gives −z rather than z in all three inputs. These are computations over Z, so characteristic-two reduction cannot hide the error. The output retains the returned negative coefficients. No new computation of the Chow blow-up theorem is claimed; its self-intersection and pushforward inputs were independently checked mathematically against the usual correspondence construction.

## 3. Dimension ranges and stable endpoints

For the first complex example, the starting dimension is six and codimension four. With m=d−6 and j=i−4, the requirement m≥0 and 0≤j≤m is equivalent to i≥4 and d≥i+2. The seven input pairs include both boundary points and invalid pairs. Four are valid, three invalid, and all are retained. For the rational starting example, the dimension is eight and codimension five. The same calculation gives i≥5 and d−i≥3; three of the six selected pairs are valid and three invalid. The program also records dim(Y×E)=5+1=6, dim(Q^6×P²)=6+2=8, center codimension two, and exceptional divisor dimension seven. It does not replace the required quadric embedding by a dimension count.

For a blow-up of an n-fold along a codimension-c center T, the exceptional D² indices are 2−j≤1. The exceptional one-cycle indices are n−1−j≥n−c=dim T. These are exactly the Picard, Albanese or outside-range endpoints used in the proof. For X×P^a, the degree-two indices are 2−j, so only j=0 can survive; the one-cycle indices are n+a−1−j, so only j=a can survive. Six blow-up and four stabilization inputs verify the literal indices, including point centers and zero-dimensional projective fibers. The general inequalities, together with the proved endpoint vanishing, are the universal argument.

The degree-four cohomology terms of a blow-up have degrees 4−2j on the center. Only H²(−1) and H⁰(−2) can occur. The integer calculation is included; the algebraicity of their Hodge classes follows from integral Lefschetz (1,1) and component classes, as checked in `record/EVEN_DEGREE_EXTENSION_TARGETED_CHECK.md`.

## 4. The elliptic example over F5

The discriminant of y²=x³−x is −16(4(−1)³)=64, equal to 4 modulo 5, so the displayed model is nonsingular. Direct enumeration gives the eight points O, (0,0), (1,0), (2,1), (2,4), (3,2), (3,3), (4,0). The four points killed by two are O, (0,0), (1,0), (4,0). The output contains every point and its double. The group-law calculation is exact modular arithmetic.

The manuscript's adverse implication is mathematical: over the algebraic closure of F5 each point is defined over some finite field and hence torsion, so the normalized diagonal family becomes zero after tensoring its point group with Q. Its transpose acts as the identity on H¹, because the diagonal does, while the constant correspondence has zero H¹ action. Thus replacing the integral vanishing premise by rational vanishing destroys the stated forward implication. The count of eight points is a check of the displayed example, not a proof of these cohomological or algebraic-closure statements.

## 5. The nonuniversal-isogeny control

Take a complex elliptic curve A and replace its universal Albanese map by [2]:A→A. Its pullback along [2] is

{(x,y):2x=2y}=the disjoint union of graphs y=x+τ, τ∈A[2].

There are four graphs, each isomorphic to the connected curve A, because A[2] is an étale group of four points. They do not meet. Hence the pullback is disconnected. Moreover, the induced [2] map on A[2] is identically zero, not surjective. Universality cannot be omitted from an argument deriving connected pullbacks and torsion lifting from an Albanese morphism.

The finite calculation uses A[4] abstractly represented by (Z/4)². It enumerates all pairs with 2x=2y and partitions them by x−y. There are 64 pairs and four difference labels, each with sixteen pairs. Multiplication by two on those four kernel labels has one-point image. This checks the exact finite group pattern. The preceding geometric graph decomposition, rather than finite enumeration, proves the disconnectedness assertion.

## 6. Divisibility alone does not control a kernel

The surjection Q→Q/Z has divisible domain and codomain but kernel Z, which is not divisible. For every integer n>1, Q[n]=0 while (Q/Z)[n] contains the nonzero class of 1/n. Thus neither divisibility of the kernel nor surjectivity on n-torsion follows merely from divisibility of the source. In the program, the rational representatives 1/2 and 1/3 have the stated exact orders modulo Z and multiply to 1 in Q, which has no corresponding n-th root in Z. These witnesses are retained for both orders. The universal statement follows from the displayed exact groups, not finite sampling.

This control is relevant to the main parameter proof: its torsion-surjectivity step needs its geometric universality argument, after which kernel divisibility follows by a separate lifting calculation. The checker does not certify that geometric step by analogy.

## 7. Enriques-family multidegrees

Each section of O(1,2,0) on P¹×P²×P² has (1+1)·binomial(2+2,2)·1=12 coefficients. The same holds for O(1,0,2). There are three entries in each of two rows, hence 72 coefficients. The ambient dimension is five; a 2×3 matrix of rank at most one has expected codimension (2−1)(3−1)=2, giving expected dimension three.

The first row's common zero locus is computed on P¹×P². In its Chow ring Z[a,b]/(a²,b³), (a+2b)³=12ab². The program obtains the coefficient by repeated exact polynomial multiplication with the projective truncations. This verifies the number twelve used in the family. Smoothness of the degeneracy locus and distinctness of the twelve zeros require genericity/Bertini; they are not numerical conclusions of this program. Ottem–Suzuki's direct proof and its applicability were read independently.

## 8. Nonprimitive-lattice tensor control

Let H=Z and B=2Z. The element γ=2 is nonzero in B/2B, but its image in H/2H is zero. Equivalently, γ⊗(1/2) is a nonzero order-two element of B⊗Q/Z that becomes zero in H⊗Q/Z. The program performs the integral-coordinate calculation modulo two. It retains the false control that a sublattice inclusion must preserve a nonzero tensor class.

In the paper the actual algebraic lattice B is not computed. Its necessary property is proved: for an integral parity-obstructed β in torsion-free H⁴(W,Z), let m be the least positive multiple with mβ∈B. Then m is even and mβ∉2B. This makes its tensor class nonzero in B⊗Q/Z while its image in Hdg⁴⊗E_tors is zero. Schoen's theorem and Deligne compatibility supply the cycle-theoretic conclusion. The rank-one calculation isolates the tensor issue without claiming to replace those inputs.

## Reproducibility and adverse outcomes

Both delivered executables were actually run from fresh input-only directories. The first generation used a `TemporaryDirectory(prefix='albanese-initial-')` containing exactly `audit_albanese.py`, `cases.json`, `requirements.txt`. It ran `[sys.executable,'-I','-B','audit_albanese.py']`, captured stdout/stderr, and copied stdout into the delivered result only after success. No failure occurred on this first run. `INITIAL_RUN.json` records its actual path and complete input hashes.

The driver gate used `TemporaryDirectory(prefix='albanese-driver-gate-')` containing exactly those three files and `replay.py`. It ran:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python -I -B replay.py --expected-output-sha256 19d8ccf01679b7810adb19952a2f7418d93746366d4cff122a0e4f8b0b325dce
```

The driver then created `/tmp/albanese-checker-replay-soygt9s5`, copied only the three checker inputs, and ran:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python -I -B audit_albanese.py
```

The outer directory was `/tmp/albanese-driver-gate-tjm1zzfp`. Both actual paths are retained in `REPLAY.json` and were deleted by `TemporaryDirectory` after completion. No original archive, manuscript, generated expected-result file or undeclared input was copied. The expected hash was supplied as the explicit command-line argument from the independently generated output. The driver recorded and checked zero stderr, exit zero, exact stdout hash and unchanged directory inventories. Python was 3.12.16; no third-party package was used. The recorded completion time is 2026-12-07 01:09:51 UTC.

Every selected case is emitted. Five naive projective inverses fail and the rank-one exception passes; all three positive-sign exceptional inverses fail; six invalid dimension pairs are retained; the nonuniversal-isogeny, two divisibility witnesses and nonprimitive-lattice false implications fail as expected. There were no execution failures or discarded inputs. This is finite and symbolic evidence for the stated calculations, not a machine proof of the paper's geometric theorems.

## Artifact identities

All package files are under `deliverables/code/albanese_equivalence`.

| File | Bytes | SHA-256 |
|---|---:|---|
| audit_albanese.py | 13905 | 938e00936804b8a2b05fe411219ede1bf7f0e18d503b907dcc5306bf27867d32 |
| cases.json | 712 | 7f2f9f7b7b40bd767e92bd70be7deb19974b5e18e1a05f7df641b8115003ca53 |
| requirements.txt | 71 | ad269660cca994b2dc0dbf6f94a8ebf4277ea1c6d1cb06ae1f3033ea54b3184e |
| replay.py | 2620 | 434fe0480bca0d8b2a5cff887191d835579786cc4d44d8b0bd2959bd2e58c5d9 |
| audit_results.json | 24794 | 19d8ccf01679b7810adb19952a2f7418d93746366d4cff122a0e4f8b0b325dce |
| INITIAL_RUN.json | 1105 | ef2fdf99fdda7d9afcde6af38de6fc4d53468ed664c78f720ff8180f3676e1e0 |
| REPLAY.json | 2984 | 4eafcf6b9a9b0129a8fca8e3ab548dad532e962953f7c21c6b29d6df84433723 |

The corresponding checking events are in the separate `CHECK_EVENTS_computation.tsv`, for merger by the coordinator. No manuscript edit was made by this worker.

## Stronger-construction computations — coordinating addendum

The v2 checker has been read in full by the coordinating worker and was run and independently replayed at01:59:42UTC on7December2026. Its deterministic output SHA256 is `69a2370962a47c0987d5ab914c2acbf60aeed6d207ebba0415e5251b8067e1e6`. Both the checker and replay driver exited0 from separately fresh input-only directories with empty stderr. The replay driver itself is unchanged, and was nevertheless rerun with the new expected output hash. The current program, input and outputs are in the delivered code folder; V1_ generated files preserve the former run's exact scope.

There are30 range inputs:13 original and17 stronger. The stronger nine smooth-target cases start with (i,d)=(3,4), and the eight rational cases start with(4,6); each retains invalid cases immediately beyond the construction range. Six direct-system group models compute images from finite cyclic quotient definitions, giving the kernel generated by primary torsion. Pure torsion yields nonzero G/ellG with zero limiting tensor, so the control would reject a missing finite-torsion/infinite-quotient argument. Free summands survive. The proof for arbitrary groups remains Lemma9.2, not an extrapolation from these finite cases.

Six exact-fraction cases test multiplication by degrees2,4,6 for ell2 and3,9,2 for ell3. Passing to the higher primary exponent is surjective in every case; the fixed-exponent assertion fails exactly when ell divides the degree. A torsion point under the identity homomorphism has a nonzero value and a zero multiple, which refutes deleting the generic-point premise from Lemma9.1. Five seed dimensions test all21 codimension transfers of the rationalization correspondence. A divisor blow-up has no exceptional summand, the retained boundary control for the codimension-two requirement. No projection, resolution, Chow-group nonvanishing or integral cycle-class computation is claimed from those integer tests.
