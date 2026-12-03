# Complete reasons and proof checks — paper 9

Reviewer: GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. Run /root, 2 December 2026.

## 1. Scope of the named assurance

The sole substantive named CHANGES reason is “No statement or proof is changed.” The actual four-hunk diff changes the date, the mathematical explanation identifying the elliptic curve with Ellenberg's family, the historical check account, and the Ellenberg bibliography entry. All nine numbered statements and all nine proof environments are identical between the two inputs. Thus the assurance is accepted in that precise scope and revised where it could imply that no mathematical explanation changed. Every affected passage is addressed below. This is not a claim that the entire source is unchanged.

## 2. Coordinate normalization, including its direction

Write Ellenberg's curve at A=1, B=−2 as

Y² = X³ + 2(1+i)X² + (−2+i)X.

Choose an algebraic u with u²=q=1/(1+i)=(1−i)/2. Define new point coordinates x=u²X and y=u³Y. Equivalently, substitute X=x/u² and Y=y/u³ into the old equation and multiply by u⁶. The result is

y² = x³ + 2(1+i)q x² + (−2+i)q² x.

Here q²=−i/2, so 2(1+i)q=2 and (−2+i)q²=1/2+i. This is precisely E7. The map is invertible because u is nonzero. It is an isomorphism over the algebraic closure; no claim that the chosen u belongs to Q(i) is needed. The submitted paragraph's word “substitution” makes its calculations valid, but its arrow with reused coordinates permits the opposite point-map reading. The revision states both coordinate conventions unambiguously. It does not treat that notational ambiguity as a refuted theorem.

This specialization uses the displayed curve family and its algebraic two-isogeny, without assuming that A⁴+B² is a pth power for a large p. For these particular parameters A⁴+B²=5, and the curve is smooth. The removed original scope caveat is restored. No generalized Fermat theorem is being applied to this parameter pair.

## 3. The cited family and its credit

Ellenberg's author preprint dated 22 July 2003 displays the family in §4, equation (4.7), printed p.15. The sentence immediately after that equation attributes the antecedent to Darmon; printed p.16 gives the explicit degree-two isogeny to the Galois conjugate. Both locators were opened and checked in this run. The bibliography rewording is accurate; the final in-text citation includes both equation and pages. The credit remains phrased through Ellenberg's explicit attribution, rather than pretending that Darmon's earlier chapter was independently opened.

Source: Ellenberg, J. S. (2004). Galois representations attached to Q-curves and the generalized Fermat equation A⁴+B²=Cᵖ. American Journal of Mathematics, 126, 763–787. Operative version: author preprint, 22 July 2003, §4, equation (4.7), pp.15–16, https://people.math.wisc.edu/~ellenberg/A4B2Cp.pdf. Retrieved bytes: 274111; SHA256 d5cf0340cff1f4dc4504d92e336b7b31e09664fa2cef2144cefd3e15e751e014.

## 4. Connected elliptic argument

For a smooth curve y²=x(x²+ax+b), put x′=x+a+b/x and y′=y(1−b/x²). Multiplication gives

x′((x′−a)²−4b)=x′(x−b/x)²=y²(1−b/x²)².

Hence the target has coefficients a′=−2a and b′=a²−4b. The quadratic x²+(a−x′)x+b=0, together with y=y′/(1−b/x²), bounds the function-field degree by two. The source origin and (0,0) both map to infinity, so it is not degree one. Equivalently, the nontrivial involution (x,y)↦(b/x,−by/x²) fixes x′ and y′ and proves the lower bound. Extension over missing points and the origin-preserving homomorphism criterion are the cited standard curve/abelian-variety facts. The map is thus a two-isogeny.

For E7, a=2 and b=1/2+i give target coefficients −4 and 2−4i. Scaling the conjugate curve by u0²=−2 gives exactly these coefficients. Its source discriminant is 40+80i and its target discriminant is 2560−5120i, both nonzero. The invariant calculation gives j=(−56512+38144i)/25 and norm 929714176/125. An algebraic integer has integral rational norm, so this j is not integral; the cited CM integrality theorem rules out CM. Its nonreal j prevents a model over any real field in the indicated embedding.

The isogeny induces an isomorphism of rational h¹ motives after algebraic extension; hence the joint category adds no new geometric group and v=0. Non-CM gives the stated GL2 group and u=1. The five strict upper bounds therefore follow from the dimension theorem, without requiring a real model or claiming the stronger coordinate-field equality K=k(α).

For the exact Hodge-bigrading degree, the period lattices of an isogenous curve and its conjugate are commensurable after scale. Expressing two generators of one in terms of the other and clearing a finite index gives a rational invertible matrix relating their ratios. Thus bar(τ)=(aτ+b)/(cτ+d), with rational coefficients and nonzero determinant. Consequently Q(τ,bar(τ))=Q(τ). The cited Schneider theorem and the non-CM conclusion imply that τ is transcendental. The common field has transcendence degree one.

These arguments are checks of the existing proof, not a replacement proof claiming independence from it. The exact polynomial and invariant inputs were also executed twice from separately reviewed code.

## 5. Connected dimension and fibre checks

The joint Hodge cocharacter lies in J because motivated tensors are Hodge tensors. The surjective differential J⁰→G⁰ respects weights, so its nonnegative-weight part surjects. Therefore B_J⁰→B⁰ is surjective with kernel dimension n_B. The missing negative-weight contribution of N2 has dimension v=n−n_B, between zero and u.

On the opposed open locus, the pair of flags and its intersection bigrading determine one another. Its stabilizer has dimension b+n_B, so the bigrading image has dimension g+n−b−n_B=u+v. Fixing both the first comparison and its splitter has stabilizer J∩(1×B−), dimension n_B, yielding g+v. Fixing the inverse composite allows J∩(U×B−), dimension u+n_B, yielding b+v. The projection to U is onto; within each inverse-composite fibre the splitter ranges over all Q. Therefore the joint image in (splitter,inverse-composite) coordinates is the product of Q and the inverse-composite image. This proves the two remaining relative bounds without subtracting unrelated absolute inequalities.

For the first-coordinate relative bound, the kernel in the second factor is normal. Its stabilizer dimensions in the flag variety are constant under conjugacy. Fixing the first comparison therefore leaves a pure v-dimensional constructible orbit image, restricted to a nonempty opposed open set. The flag-to-splitter operation is an algebraic isomorphism there. Taking the constructible fibre over the residue-field point of the actual comparison proves the relative bound v at that point; genericity of the point is not used.

Genericity of the joint comparison makes each rational image generic in its closure; then additivity gives the exact relative degrees. For the original motive alone, genericity supplies g and u for the comparison and flag, while the already proved relative bounds give u−v and b as lower bounds for the splitter and inverse composite. When v=0, they meet the upper bounds. The quotient's positive Hodge-weight dimension is u−v, and reductivity pairs opposite weights, proving the central-cocharacter criterion.

For a real model, rational real Frobenius reconstructs the conjugate Betti flag from the original. Intersection and forgetting give the two inverse rational recoveries of the fields of the bigrading and filtration. Transport by the comparison similarly makes the normalized splitter rational over its ordinary period field. The rational elliptic example has discriminant −368 and j=−6912/23, hence no CM, and gives (g,b,u,v)=(4,3,1,0). The stated five bounds follow.

The other normalization proposition is also sound: changing the graded normalization by a one-dimensional central torus adds one dimension. A G-equivariant section of G/L→G/B would require a B-fixed point in a simply transitive U-fibre; this is impossible for u>0. For GL2 even a nonequivariant section would be a fixed-point-free morphism of P1, contradicted by the homogeneous equation XQ−YP or by the fixed value of a constant map.

## 6. Dates and recorded identities

The supplied original dates Version 2 to 1 December; the queued edit dates it to 3 December while this review occurs on 2 December. Under decision D011 the intended release is retained as planned, with preparation and actual review dates separated. Neither the future date nor the queue label proves a completed publication event.

The original says that the 30 November proof checks and independent re-proofs belong to the first version. The edited “present revision” wording misassigns those checks to Version 2. Restoring the original scope corrects that chronology.

The original explicitly identifies the 1 December checker as GPT-6 Astra Pro, with mode/effort unexposed. The queued edit substitutes GPT-6 Astra in ChatGPT Pro mode and adds a Claude check. No supplied supporting record establishes those replacements. The original sentence is restored verbatim; the added historical event is preserved here as an unverified assertion from the queued edit, not denied. The current review is identified by its actual runtime identity and actual scope. All current exposed-proof reads are targeted checks; no new blind re-proof or formal verification is claimed.

## 7. Computation and RH scope

The new exact script verifies the normalization in Q(i), invariant scaling, the generic two-isogeny and its nontrivial involution, both elliptic examples, and all displayed period-matrix identities. A rational section in independent nonzero coordinates c,d,D proves the matrix-image dimension three. Code inspection and a separate execution agree byte for byte. The code does not claim to prove numerical transcendence.

The source audit subsequently located the two actual historical programs in WB-0043/v1 of the cited workbench, at commit 1d31cf37e338ce1e16b24c3575d3d8921f69b893. Both were fully read by the computation instance and by root, then independently executed with assertions enabled. The first has 36 lines, SHA256 287cc72df448b4161b134a5880ab5ccf1c3d382282296941d593a20603bf7413, and seven exact checks. The second has 46 lines, SHA256 d161295f153c214a0b3c9f13361199c28b101e778057c2c2036e26f03156375d, and checks the arithmetic and isogeny/matrix residuals. Both current executions agree byte for byte with each other and with the pinned historical outputs: respectively aaf1ad8c03517b8ffefd6ab06d21406970304e7665e9104f7f6cdc405ffd1341 and c2bc03e5aee90dd9dda819eb6af3cc9f7bebf9e7ad32c5ccbd5d7803c69df0a1. These are actual historical-code replays, separately identified from the new normalization checker. The portable companion retains the requested programs and fresh current outputs, while fetched historical prose and paper copies remain excluded.

The supplied RH scope does not imply period genericity for a fixed motive. The existing dimension and elliptic arguments contain no RH/GRH hypothesis to remove. The subject-catalogue overlap is recorded separately with exact identifiers; no analytic theorem is promoted to an unrelated numerical-period assertion.
