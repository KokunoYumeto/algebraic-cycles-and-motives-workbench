# Independent reconstruction of the Jacobian splitting statement

3 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, review-surfaces instance. Input: only the statement of Theorem A sent by the coordinating instance. No Jacobian review, source, posted proof or related search was opened before this record. The attempt below is partial: it proves the split-Jacobian implication to the integral first Künneth class and checks dimension one, but does not claim a full independent proof of the three-way equivalence.

## Conventions and target

A has positive complex dimension g. The first Künneth class is the tensor in H^1(A,Z) tensor H^(2g−1)(A,Z) characterized by the identity on H^1 when the second factor is integrated against its argument. All algebraic cycles used below have integer coefficients. The proposed three assertions are integral algebraicity of this class, an actual homomorphic retract of a product of Jacobians, and integral algebraicity of c_1(P)^(2g−1)/(2g−1)! on A times its dual.

## Reconstruction of the split-Jacobian implication

For a smooth projective connected curve C with a base point p, put J=Pic^0(C) and let a:C->J send x to O(x−p). Let P_C be the universal degree-zero line bundle on J times C, normalized along p and 0. Its pullback along a times id_C is O(Delta_C−C times p−p times C); this follows fiber by fiber from the defining line bundle O(x−p), with the normalization fixing the remaining pullback from the first factor.

Choose a symplectic basis a_i,b_i of H^1(C,Z), and the corresponding basis x_i,y_i of H^1(J,Z) under the integral isomorphism a^*. The preceding pullback identity and Künneth decomposition give

c_1(P_C)=sum_i(−x_i tensor b_i + y_i tensor a_i).

Define the integral codimension-dim(J) cycle

Z_J=(id_J times a)_* c_1(P_C)

on J times J. Its cohomology lies entirely in H^1(J) tensor H^(2dim(J)−1)(J). Its action on x_j, integrating over the second factor, is sum_i[−x_i integral_C(b_i a_j)+y_i integral_C(a_i a_j)]=x_j. Its action on y_j is y_j. Thus its class is exactly the required first Künneth tensor; no rational denominator is used.

For B=product_j J_j, pull this cycle back to the j-th pair of factors and multiply it by the point class [0] on every other second factor, with the unit on every other first factor. The sum over j is an integral codimension-dim(B) cycle Z_B whose cohomology is the first Künneth tensor of B: H^1(B) is the direct sum of the factor H^1 groups, and the second-factor point classes are the integral top-degree generators.

Now let u:A->B and v:B->A have v composed with u=id_A. Define

Z_A=(id_A times v)_* (u times id_B)^* Z_B.

The pullback is the ordinary refined pullback between smooth projective varieties, equivalently graph composition in Chow groups. The pushforward has the relative dimension dim(B)−g, so Z_A has codimension g and still has integer coefficients. On cohomology its tensor is (u^* tensor v_*) cl(Z_B), entirely in H^1(A) tensor H^(2g−1)(A). By the projection formula its action on alpha in H^1(A) is u^* v^* alpha=(v composed with u)^* alpha=alpha. Hence cl(Z_A)=delta_1(A). This proves the requested implication (ii)->(i), with its actual algebraic morphisms and cycle.

## Dimension-one test

For an elliptic curve E, delta_1 is the class of Delta_E−E times {0}−{0} times E, an ordinary integral divisor cycle. Taking C=E gives the identity splitting E=J(E). The third class is c_1(P) itself, also an integral divisor cycle on the surface E times its dual. Thus all three assertions hold in the smallest allowed dimension; the factorial there is 1.

## Attempt on the curve-cycle assertion and remaining obligation

An ordinary integral curve cycle on A times its dual decomposes as a finite integer combination of proper images of smooth normalizations C_i. Its two projections induce f_i:J(C_i)->A and g_i:J(C_i)->A-dual. Dualizing g_i and using the principal polarization of J(C_i) gives a morphism A->J(C_i). The mixed Künneth part of the curve class is the tensor of the resulting composite f_i composed with the dual of g_i. This gives a concrete route from the third assertion to a splitting, by computing the mixed tensor of the divided Poincaré power and its orientation sign. I have not sealed the complete sign calculation here and do not count that implication as independently proved.

The difficult missing step in this attempt is (i)->(iii), or directly (i)->(ii), with ordinary integral cycles. A Fourier transform using the exponential of the Poincaré class introduces precisely the factorial divisions that require justification. A rational factorization or an isogeny splitting would not supply the stated integer identity v u=id. I have not replaced that obligation by a rational argument. The subsequent exposed referee may check the paper’s actual method, but it must be recorded with that different scope.

Seal: this record was written before any exposure to the Jacobian paper or its proof. The SHA-256 is recorded in the accompanying communication.
