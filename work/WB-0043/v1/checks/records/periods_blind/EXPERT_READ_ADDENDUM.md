# Expert read of the standalone period-triangle paper

Date: 30 November 2026. Checker: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort setting not exposed. This is a targeted proof check by the same model family, following the completed statement-only re-proof. Unlike the earlier blind check, this review reads the assembled paper and must not be called blind.

## Scope and verdict

The complete assembled LaTeX text was read, including all statement environments, proofs, the matrix calculation, and the elliptic isogeny example. During the read the parent incorporated several edits. The revised disconnected-group proof, new original-motive-genericity corollary, replacement Mumford–Tate citation, and revised degree-two argument were subsequently opened and checked as well. The observed revised file had SHA-256 `78acc608a64855740642c309bdf22d55e9778cfdf6c692e1d71e40824e371bc6` and size 38,403 bytes. Later revisions may change that hash.

No counterexample to the stated mathematical conclusions was found. The special-fibre argument is valid. Two small proof-completeness gaps were identified and corrected during this read: the disconnected case of the section criterion, and the function-field degree of the explicit isogeny. One citation remains needed for the standard origin-preserving-morphism theorem, unless the parent has added it after the observed revision.

## 1. Constructible images and special fibres

The revised Lemma `lem-period-uniform-fibres` avoids the earlier potential error of inferring a bound for special fibres from the dimension of a generic fibre of an image closure.

The subgroup R = ker(J^0 -> G^0), inside the second G^0, is normal because the second projection of J^0 is surjective. Its identity component is N2^0. Fixing the first comparison leaves a coset of R. The second flags therefore range over a translate of an R-orbit. Every stabilizer has dimension dim(N2 intersect Bminus), by normality. Each nonempty orbit has pure dimension v; restricting to flags opposed to the first is a nonempty open restriction. Taking intersections converts those flags algebraically into normalized splittings. Hence the actual constructible-image fibre has pure dimension v.

The final passage to the scheme point with residue field Qbar(alpha) is valid: the fibre is a constructible subset defined over that field; its closure in that fibre has dimension v. The Zariski closure of the beta point is contained in it, so its residue field has relative transcendence degree at most v. This is a fibrewise argument, not a global closure argument. Algebraic extension from k to Qbar preserves the relative degree.

## 2. Orientation, cosets and product description

The choices of B and Bminus and the nonnegative-weight convention agree throughout. The joint cocharacter is (mu, w mu^(-1)). The formula for the second Betti flag uses the inverse rational Betti conjugation in the correct direction.

Under the de Rham action (a,d) -> (xa,yd) with x in U and y in Bminus, the two Betti flags are unchanged; the opposite de Rham flag is transported by x. Thus the splitter changes to s x^(-1), and the inverse composite is unchanged. Conversely, equality of the inverse composites gives x=s'^(-1)s in U. The shared inverse composite transports the fixed grading of H to the same Betti bigrading and hence the same second flag, forcing y in Bminus. This justifies the exact S_gamma-coset description.

The surjection B_J^0 -> B^0 gives surjectivity S_gamma -> U. Its kernel is S_K. All dimension subtractions in Proposition `prop-period-images` therefore have identified stabilizers. The same surjection makes every normalized splitter possible at a fixed inverse composite, giving the product Q times the inverse-composite image. Passing to its closure yields Q times Gamma. The two remaining relative degree bounds follow from this product; the field identities used afterward follow by matrix inversion.

## 3. Disconnected groups and forgetting a bigrading

The initial proof said only that the forgetful map was an isomorphism on the component when u=0. That wording did not by itself prove the global G-equivariant statement for disconnected G. The parent corrected this by using the cocharacter-limit retraction B -> L, with kernel U, valid also for disconnected G. Thus B=L semidirect U, and u=0 implies B=L globally. This supplies the exact converse. The obstruction for u>0, via the simply transitive U action on B/L, is correct.

For GL2 the identification with ordered distinct pairs of projective lines is correct. A regular section would give a fixed-point-free morphism of P1. The homogeneous fixed-point equation proves that none exists over an algebraic closure; therefore none exists over the original field either.

The central-torus normalization paragraph asserts an isomorphism of parameter varieties after a choice, not a canonical direct-product group structure. Read this way, its dimension statement is correct.

## 4. Original-motive genericity corollary

The subsequently added Corollary `cor-period-single-genericity` is correct. Genericity of alpha gives degree g, and the dominant filtration projection gives degree u for phi. The uniform upper bounds for K/k(beta) and K/k(gamma), combined with degree K at least g, give the asserted lower bounds u-v and b. When v=0, degree K is exactly g; these lower bounds meet the upper bounds for beta and gamma. The filtration is recovered by forgetting the bigrading, so the degree of psi is exactly u as well. All relative entries then follow by subtracting exact degrees.

## 5. Real-model consequence and non-CM example

The real-Frobenius formula alpha f_infinity alpha^(-1) F_D has the correct orientation. Intersections with F_D recover the splitter over k(alpha), while rational f_infinity recovers the bigrading over Q(phi). The geometric-isomorphism argument for v=0 requires a motivated isomorphism, as the text states.

A minor terminology suggestion was sent to the parent: in Theorem B, replace “choose the coefficient field to contain that model” by “enlarge the field of definition to contain the real field over which the model is defined.” The motives have rational coefficients, whereas this enlargement concerns the ground field k.

The rational curve E has discriminant -368 and j=-6912/23, independently recomputed. The non-CM Mumford–Tate classification can be cited, as in the parent's revision; motivated tensors being Hodge tensors gives the inclusion needed to deduce that the motivated group is GL2 without assuming a general equality between the two groups.

## 6. E7 and its degree-two map

The displayed rational map satisfies the target Weierstrass equation exactly. The initial degree argument stated the quadratic equation for x but omitted explicit recovery of y. The parent has added

 y = y'/(1-b/x^2),

which proves that the whole function field has degree at most two over the target function field. The parent also added that x' has a pole at (0,0), so that point and the original point at infinity both map to target infinity. A degree-one morphism between the smooth projective curves would be an isomorphism; this collision excludes it. Thus the degree is exactly two.

To conclude that it is an isogeny, the statement “a morphism of elliptic curves preserving the origin is a homomorphism” is correct and standard, but needs an exact verified citation under the task's citation rules. The Stacks 0BXZ citation addresses extension of the rational map, not this homomorphism theorem.

The scaling with u0^2=-2 correctly takes the conjugate curve to the target. The independently recomputed invariants are

 Delta(E7) = 40+80i,
 j(E7) = (-56512+38144i)/25,
 Norm(j(E7)) = 929714176/125.

The nonintegral norm excludes algebraic integrality and hence CM. The nonreal j-invariant excludes every real model under the given complex embedding. The isogeny gives the motivated isomorphism of rational h1 motives and therefore v=0. No literal equality of the ordinary and full comparison fields is asserted for this nonreal curve; only the degree-zero extension follows, correctly.

As an additional algebraic check, translation by the two-torsion point is (x,y) -> (b/x,-by/x^2), and both x' and y' are invariant under it. The exact residuals are zero.

## 7. Matrix illustration

The splitter matrix sends the opposite line to the second coordinate line. The computed composite is exactly

 [[Delta_A/(2d), -Delta_A/(2c)], [c,d]],

and its equation z11*z22+z12*z21=0 holds. On the stated open chart, c, d and Delta_A are independent coordinates, so the image dimension is three. This checks both the sign and the chart restriction.

## 8. Check records and computation

Suggested event identifiers:

* PERIOD-EXPERT-01: targeted complete expert proof read; PASS after the two local completeness repairs above.
* PERIOD-EXPERT-02: constructible special-fibre lemma; PASS.
* PERIOD-EXPERT-03: disconnected no-section criterion; initial wording incomplete, corrected proof PASS.
* PERIOD-EXPERT-04: explicit nonreal elliptic example; initial degree proof omitted a recovery step, corrected proof PASS; homomorphism citation pending parent source check.
* PERIOD-EXPERT-05: new original-motive genericity corollary; PASS.
* PERIOD-EXPERT-06: exact matrix, invariant and isogeny computations; PASS.

The reproducible program is `records/periods_blind/check_arithmetic.py`, with output in `check_arithmetic_output.txt`. It uses exact rational/symbolic arithmetic and ends with PASS. Its work is verification of printed identities, not an unprinted computational premise of a theorem.

This expert read does not certify bibliography locators not opened by this worker, priority claims, inventory coverage, or PDF layout. Those are separate tasks.

## Source-check completion

After the proof review, the missing homomorphism input was verified directly in the author's scanned publication: J. S. Milne, *Abelian Varieties*, in *Arithmetic Geometry* (1986), Corollary 2.2, printed p.105 = PDF page 3. The page was rendered locally and visually read, including the proof's zero-preserving case. This resolves the pending source gate identified above.

Source address: https://www.jmilne.org/math/articles/1986b.pdf

SHA-256: `86259344a576e4ef75a9d81e9bf43143f872a72b14cf8fcc2703f3aea6349136`; 3,833,583 bytes; 48 PDF pages. Download and page image are temporary source cache files under `/tmp/periods_blind_sources/` and are not included in deliverables. An initial request without browser-style Accept/User-Agent headers returned HTTP406; retry with those standard headers returned the source successfully. No other author's text or scan is copied into this record.

Bibliography support status for this input: VERIFIED, exact cited statement matched. Suggested event: PERIOD-EXPERT-07, primary-source verification of origin-preserving elliptic morphism implies group homomorphism, PASS.

## Final delta: exact filtration and bigrading degree for E7

The paragraph added after the initial expert read, beginning “For the exact bigrading degree, choose an oriented period ratio,” was opened and checked on 30 November 2026. Its mathematics is correct. Write a period lattice as Lambda = Z*omega1 + Z*omega2 and tau=omega2/omega1. An isogeny to the conjugate gives a nonzero complex scalar lambda for which lambda*conjugate(Lambda) is commensurable with Lambda. Consequently both lambda*conjugate(omega1) and lambda*conjugate(omega2) are rational linear combinations of omega1 and omega2, with an invertible rational change-of-basis matrix. Dividing those two equations expresses conjugate(tau) as a rational fractional-linear function of tau. Thus Q(tau,conjugate(tau))=Q(tau).

The orientation creates no error: tau is in the upper half-plane, so the rational matrix taking tau to conjugate(tau) has negative determinant. The statement requires only nonzero determinant, which is enough for its argument. Choosing an upper-half-plane parameter for the conjugate would instead insert a minus sign; this does not alter the generated fields.

The Hodge line in a rational cycle-dual basis has projective coordinates (omega1,omega2), so its field is Q(tau). The two conjugate Hodge lines together give the bigrading field Q(tau,conjugate(tau)). Applying the quoted Schneider theorem to the algebraic j-invariant, non-CM excludes algebraic tau. Hence the common field has transcendence degree exactly one.

One wording repair was recommended: replace the last phrase “the common field has degree one” by “the common field has transcendence degree one.” Its algebraic field-extension degree over Q is infinite, so the type of degree should be explicit.

Suggested event: PERIOD-EXPERT-08, targeted proof check of the E7 exact filtration/bigrading transcendence degree, PASS with terminology clarification. Schneider's original source locator was verified by the parent; this worker checked the implication and the lattice argument, not that source page anew.
