# Paper 09: closing source locators and literal corrections

Checker: `/root/cyclotomic_citations`, GPT-6 Astra Pro; inherited effort setting, exact value not exposed. Recorded 7 December 2026 UTC, after the clock reading 03:51:20. This record supplements, and does not replace, the earlier frozen source-repair notes. It contains own analysis, not source copies. No manuscript has been edited by this checker.

## 1. SGA 6: original scan acquired; the exact rational statement is verified

The original French volume was downloaded from
https://library.slmath.org/books/sga/sga/pdf/sga6.pdf .
Local source: `/tmp/audit_geometry_inputs/sources/SGA6_MSRI_scan.pdf`,
54,325,694 bytes, SHA-256 `5194436e290b8fca54bacd5ff672588335408f1aad3ae07d62bba68df35e3d76`, 702 physical PDF pages.

I personally viewed physical pages 583–587, comprising printed pages 576–579 and 581 of Exposé X, Appendix, §7.13. **The archive scan skips printed page 580.** Therefore I do not claim to have seen the original image of (7.13.12), which lies on the missing page. An online working translation reproduces it, but that is not substituted for original-image verification.

The actual inspected statements (7.13.5) and (7.13.10) fully support the rational-coefficient use in paper09. Over a henselian trait, for a smooth proper morphism and a prime ℓ invertible on the base, (7.13.4) gives compatibility of specialization and integral Chern classes on geometric fibers. Section 7.13.5 interprets these classes as the values of a section of the higher direct-image sheaf. Passing to the associated graded and dividing the i-th Chern class by `(-1)^(i-1)(i-1)!`, equations (7.13.7)–(7.13.10) give the rational cycle-class square and the smooth-proper cohomological specialization isomorphism. The proof uses naturality of Chern classes, proper base change, finite extensions of the henselian trait, and then inverse limits in the prime-to-residue-characteristic coefficients. These hypotheses match the smooth abelian families and rational classes used in the paper. Spreading a finite list of cycles and restricting to traits gives the asserted constancy after shrinking the base.

Recommended exact locator: **SGA 6, Exposé X, Appendix, (7.13.5) and (7.13.10), printed pp.578–579**, with §7.13.0–10 for the proof. The broader original reference to (7.13.10)–(7.13.12) is not mathematically contradicted; the narrowed locator avoids claiming access to a missing scan page.

## 2. Milne, Abelian Varieties v2.00, Remark 12.3, printed p.56 / physical PDF p.62

Source URL: https://www.jmilne.org/math/CourseNotes/AV.pdf . SHA-256 `f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef`. I personally viewed the exact page image. The three following issues are additional to the previously recorded target `H^1` in the proof of Theorem12.1, which must be `H^r`.

### 2.1 The index condition is self-referential

The inverse limit is printed as being over positive integers n prime to n. That condition allows only n=1 and cannot define the asserted Tate module. For the **full** étale fundamental group, the correct index is **all positive integers n**, with the usual transition map from A[mn](k) to A[n](k) given by multiplication by m. For the **prime-to-p** quotient in characteristic p, use the integers prime to p. This is a literal index error, independently visible in the image.

### 2.2 Full versus prime-to-p fundamental group

Over an algebraically closed field of characteristic p>0, the corrected identity is

`π₁^ét(A,0) ≅ lim_n A[n](k) ≅ (∏_{ℓ≠p} T_ℓ A) × T_p^ét A`,

where `T_p^ét A ≅ Z_p^f` and f is the p-rank. In characteristic zero the product runs over all primes and each factor has rank 2dim(A). A prime-to-p definition of TA gives only the prime-to-p quotient of π₁, not the full group. An ordinary elliptic curve in characteristic p is an adverse control: it has a nonzero étale p-divisible factor, hence a `Z_p` quotient of π₁, which is absent from the prime-to-p Tate module.

Proof of the corrected identification: a pointed connected finite étale cover of an abelian variety is an abelian isogeny, by the covering theorem in the next paragraph with its direction corrected. Every such isogeny is dominated by multiplication by a suitable positive integer, after replacing that multiplication map by its maximal finite étale quotient. The geometric kernel of that quotient is A[n](k); connected infinitesimal factors have one geometric point. These étale quotients are therefore cofinal among pointed finite étale covers. Taking their automorphism groups gives the displayed inverse limit. Decomposing finite torsion into prime-power parts gives the product formula and the p-rank factor.

### 2.3 The finite étale covering arrow is reversed

The displayed theorem currently starts with an abelian variety A and a finite étale map `f:A→B`, then claims B is abelian. The correct covering theorem is:

> Let A be an abelian variety over an algebraically closed field. Let `f:B→A` be a connected finite étale cover and choose a point b over 0. Then B has an abelian-variety structure with origin b for which f is an isogeny.

The source itself invokes this theorem to classify covers **of A**, so this direction is necessary for the preceding proof. The original forward direction is false. In characteristic different from 2 take elliptic curves E,F and a nonzero two-torsion point a∈E. The involution `(x,y)↦(x+a,-y)` on E×F is fixed-point-free because x+a=x has no solution. Its quotient B is smooth projective and E×F→B is finite étale of degree two. For a coefficient prime different from the characteristic and from 2, its H¹ is the invariant subspace of `H¹(E)⊕H¹(F)`: translation acts trivially on the first summand and inversion as −1 on the second. Hence b₁(B)=2. An abelian surface has b₁=4, so B is not an abelian surface. This verifies the counterexample without relying on terminology for the quotient surface.

These are source-local corrections. Paper09 uses the valid exterior-algebra theorem for ℓ≠p and does not use this erroneous form of Remark12.3.

## 3. Rössler–Schröer: published version and two additional literal slips

The publisher's version is *Moret-Bailly families and non-liftable schemes*, **Algebraic Geometry 9(1) (2022),93–121**, DOI `10.14231/AG-2022-004`.
URL: https://content.algebraicgeometry.nl/2022-1/2022-1-004.pdf .
Local source: `/tmp/audit_geometry_inputs/sources/Roessler_Schroeer_MoretBailly_published_2022.pdf`, 521,824 bytes, SHA-256 `be7bf462bd2721895b2f15ed48e9751346ef2316cbb4b3853394e26ddc5548b7`, 29 pages. Theorem A is printed p.94; Theorem5.1 and its nearest proof occupy pp.104–106. I read these passages and personally viewed pp.105–106. The previously recorded two proof slips persist in this version: the false equality `n=d(p−1)` in Proposition5.2 on p.105, and `ω_V is nef` instead of `ω_V^{-1} is nef` in the proof of Theorem5.1 on p.106. Their full repairs are already in the earlier notes. The theorem remains the assertion of **no projective lift**; the stronger unqualified proper/formal assertion is not imported.

Two adjacent, literally visible display errors on printed p.106 can be corrected without any new theorem:

1. The Euler sequence ends in `1`. It must end in the **zero sheaf**:
   `0 → O_{P^n}(-1) → O_{P^n}^{n+1} → E_1 → 0`.
   The map to E₁ is by definition the quotient by the tautological line, so it is surjective and its cokernel is zero. Tensoring by O(1) then gives the usual Euler sequence and `E₁=T_{P^n}(-1)`. The visible character really is 1, not OCR for 0.
2. The binomial-coefficient definition ends its product at `x−r+1` although the lower index and factorial are n. The correct definition is
   `binom(x,n)=x(x−1)⋯(x−n+1)/n!` (empty product 1 for n=0).
   For n=2,x=3, the correct value is 3; setting the unrelated r=1 in the printed expression gives 3/2. This is an index error in an elementary definition, not an alteration to the theorem's proof.

## 4. Achinger–Zdanowicz v1, Proposition4.2: product deformation needs the H⁰ hypotheses

While finishing the actual nearest deformation-theory argument of Theorems2.1 and3.1, I read all of §§4.1–4.5, physical pp.6–9, in arXiv:1606.04027v1. Proposition4.2 as printed assumes only `H¹(X,O_X)=H¹(Y,O_Y)=0` for arbitrary k-schemes. This is insufficient because it does not ensure `H⁰(X,O_X)=H⁰(Y,O_Y)=k`.

Counterexample: let `X=Spec(k[t]/(t²))` and `Y=Spec(k×k)` over the source's perfect field. Both are affine, so both H¹ groups vanish. The product X×Y is the disjoint union of two copies of X. Over `A=k[ε]/(ε²)`, deform the first component trivially and the second by the flat rank-two A-algebra `A[t]/(t²−ε)`. These two deformations are not isomorphic: an element reducing to a nonzero multiple of t has square with a nonzero ε coefficient in the second algebra and cannot correspond to the square-zero generator in the first. A deformation of Y is still two disjoint copies of Spec(A), because finite étale schemes lift uniquely over nilpotent thickenings. Thus a deformation produced from DefX×DefY deforms both components identically; it cannot produce this pair. The product map is not surjective even on first-order deformations.

A precise sufficient corrected statement, adequate for every use in that source and in the current comparison, is:

> If X and Y are smooth proper geometrically connected k-schemes with H¹(O_X)=H¹(O_Y)=0, then `Def_X×Def_Y→Def_{X×Y}` is smooth.

Proof: H⁰(O)=k and H¹(O)=0. The cotangent complex of the product is the direct sum of the two pulled-back cotangent complexes. In the source's displayed triangles `O_X→Rp_{X*}O_{X×Y}→C_X` and its counterpart, C_X and C_Y have no cohomology in degrees below 2. Consequently `Ext¹(L_X,C_X)=Ext¹(L_Y,C_Y)=0`. The induced map on tangent spaces is surjective and that on the stated obstruction spaces is injective. Additivity of the Kodaira–Spencer classes identifies these maps with the deformation-obstruction maps, so the usual small-extension lifting criterion proves smoothness. Equivalently, for smooth proper schemes one may see this directly from Künneth for the tangent sheaf. The actual homogeneous spaces have H⁰(O)=k and H¹(O)=0, so this correction leaves the cited construction intact. This is explicitly a finding in the **inspected v1**, not an assertion about uninspected journal bytes.

## 5. Final bibliography decisions and verification boundaries

* AV: replace Chapter I, Theorem3.1 with **Theorem3.2**, the Weil extension theorem; keep the valid §§10–12 locators.
* SGA6: use **(7.13.5),(7.13.10)** as above; no claim to original-image inspection of missing page580.
* RS: use the exact 2022 journal metadata above, while retaining the distinction between projective lifting and unrestricted proper lifting.
* ABETZ: Marco Antei, Indranil Biswas, Michel Emsalem, Fabio Tonini and Lei Zhang, *Nori fundamental gerbe of essentially finite covers and Galois closure of towers of torsors*, **Selecta Mathematica (N.S.)25 (2019), Article18**, DOI `10.1007/s00029-019-0449-z`. The publisher page confirms 23 February2019. Inspected proof bytes are arXiv:1706.00739v2 (19 November2018 banner; 20 November title-page date). The replaced three-author arXiv:1606.08671 is withdrawn and is not accepted as a theorem input.
* AZ and VDB: bibliographic journal metadata may be supplied, but all source-local defect claims remain explicitly scoped to the inspected arXiv versions unless separately matched to journal bytes.
* FIL: the outer-automorphism repair in the preceding record is confined to the **connected reductive** sentence and the connected Chevalley cases actually analyzed. No general repair for disconnected smooth H is claimed.

All statements here concern already invoked sources and their nearest arguments. No further optional source expansion was performed.
