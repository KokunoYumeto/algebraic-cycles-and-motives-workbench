# Frozen independent supplement: explicit characteristic-two theorem F

## Independence and disclosure

Date: 6 December 2026. Agent: `/root/p01_brauer_independent`.

This supplement was written from the statement of F supplied by the parent, **before opening the merged manuscript** `audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex`. The earlier statement-only report remains frozen. Runtime instructions identify GPT-6 Astra Pro; inherited reasoning effort is not exposed.

**Verdict:** the stated injections and the displayed infinitesimal subgroup are correct. The essential topology distinction is that `z²=h(t)` is an fppf α₂-torsor; only its pushout to the smooth elliptic curve is interpreted in étale H¹. Treating the original α₂-torsors as étale torsors would be false.

## 1. The curve and its explicit α₂ subgroup

Let `k=F₂`, `S=Spec k[t]`, and

`E : Y²Z + YZ² = X³`, with `O=[0:1:0]`.

The three partial derivatives of the defining cubic are `X²,Z²,Y²`; they cannot vanish simultaneously at a projective point. Thus this is a smooth cubic with a rational point, hence an elliptic curve.

Use the chart Y=1 at O, with coordinates `x=X/Y` and `z=Z/Y`. Its equation is

`z+z²=x³`.

Relative Frobenius is `[X:Y:Z]↦[X²:Y²:Z²]`. Because E is defined over F₂, its Frobenius twist is canonically identified with E, also after the constant base change to S. In the displayed chart, its kernel is cut out by `x²=z²=0`; the curve equation then forces z=0. Consequently its kernel is the length-two subscheme

`Spec k[x]/(x²)`, embedded by `a↦[a:1:0]`.

It remains to check the **group structure**, since the underlying length-two scheme alone does not distinguish α₂ from μ₂. Here is a direct check. On Z=1 put `u=X/Z`, `v=Y/Z`, so `v²+v=u³`. The standard invariant differential is `du/(2v+1)=du`. On the overlap, `u=x/z`, and differentiating the chart equation gives `dz=x² dx`. Therefore

`du=(z dx+x dz)/z²=(z+x³)dx/z²=dx`.

Thus x is a formal parameter with invariant differential exactly dx. A group law on `k[a]/(a²)` has the form

`Δa=a⊗1+1⊗a+c(a⊗a)`.

Its normalized invariant differential is `da/(1+ca)`. Since the restricted invariant differential here is da, c=0. The subgroup law is therefore additive, so the displayed map is a closed **group-scheme** inclusion `α₂↪E` and equals `ker(F)`.

Equivalently, the invariant vector field on the chart is `D(x)=1`, `D(z)=x²`; it satisfies `D²=0`, which yields the same additive height-one subgroup.

## 2. First injection and explicit independent classes

The fppf sequence

`0→α₂→G_a --(square)→G_a→0`

is exact. Since S is affine, `H¹_fppf(S,G_a)=0`. Hence

`H¹_fppf(S,α₂)=k[t]/k[t²]`.

The element represented by h(t) is the torsor `Spec k[t,z]/(z²-h(t))`, with additive α₂-action `z↦z+a`.

Next use the fppf Frobenius-isogeny sequence

`0→α₂→E_S --F→E_S→0`.

The kernel of the induced map `H¹(S,α₂)→H¹(S,E_S)` is `E(S)/F E(S)`. Every morphism `A¹→E` is constant: properness extends it to P¹; a nonconstant extension would contradict Lüroth's theorem, since the elliptic function field would be an intermediate field of `k(t)` and would therefore be rational. Thus `E(S)=E(k)`. Frobenius is the identity on k-rational points, so this kernel is zero. Direct counting gives `E(F₂)={O,(0,0),(0,1)}`, consistently with that conclusion.

The image is killed by 2 because α₂ is killed by 2. Smooth-group comparison gives

`H¹_fppf(S,E_S)=H¹_et(S,E_S)`.

Indeed an fppf torsor under E is smooth and surjective over S, hence has étale-local sections. This proves the claimed first injection into étale 2-torsion.

The quotient `k[t]/k[t²]` has F₂-basis

`t,t³,t⁵,…`.

Accordingly the torsors `z²=t^(2r+1)`, pushed out along the verified subgroup inclusion, give linearly independent classes for every integer `r≥0`.

## 3. Injection into the relative Brauer group

Let `f:E×S→S` and let s be the zero section. We have `f_*G_m=G_m` and

`R¹f_*G_m=Pic_{E×S/S}≅E_S⊕Z`,

where the degree splitting is supplied by the zero section.

Leray gives the filtration statement

`F¹H²(E×S,G_m)/f*H²(S,G_m)≅H¹(S,Pic_{E×S/S})`.

To see why no obstruction survives, `s*f*=1` makes pullback injective in every degree, so all differentials into the q=0 row vanish. In total degree 2 the potentially relevant differential `d₂^{1,1}` is therefore zero. The same section splits the H²(S,G_m) summand, identifying the displayed quotient with an actual subgroup of H²(E×S,G_m).

It follows that the direct summand `H¹(S,E_S)` injects into `H²(E×S,G_m)/f*H²(S,G_m)`. Restricting to 2-torsion gives the second claimed injection. Both schemes are regular, so their H²(G_m) groups are torsion and are their cohomological Brauer groups. The section splitting also ensures that a 2-torsion relative class has a normalized 2-torsion lift.

This argument does not require the stronger assertion `R²f_*G_m=0`. For this particular regular base one could alternatively use the classical pointed-curve Brauer–Jacobian comparison. Also `Br(F₂[t])=0`, but its vanishing is unnecessary for the injection itself.

## 4. Sources, scope, and searches

The computations above are direct. Standard inputs used are the invariant Weierstrass differential, Frobenius isogeny, fppf additive Kummer, smooth torsor comparison, and Leray.

* Milne, J. S. (1980). *Étale cohomology*. Princeton University Press. III, Theorem 3.9 is the smooth-group fppf/étale comparison locator. A directly readable proof by Longke Tang, *Fppf cohomology of smooth groups*, Theorem 1, was located at https://web.math.princeton.edu/~longket/fppf_cohomology_of_smooth_groups.pdf (web reference `turn982872831search11`). The original Milne page was not reopened in this supplement.
* Keller, T. (2016). On the Tate–Shafarevich group of abelian schemes over higher dimensional bases over finite fields. *Journal of Number Theory, 167*, 217–248. Theorem 2.14 and Corollary 2.18 provide the stronger regular pointed-curve comparison in precisely the present regular situation; they are not needed for the filtration proof just given. Author PDF inspected earlier: https://www.timo-keller.de/articles/TateShafarevich.pdf.

Searches before freezing: “y^2+y=x^3 alpha Frobenius kernel”; “supersingular a1 alpha_2 elliptic”; a targeted Stacks search on smooth torsors and fppf/étale comparison; and a targeted Milne search on the Weierstrass invariant differential. Secondary search results were not used as authorities. No merged-manuscript text was read.

**Freeze condition:** this supplement ends the independent statement-only examination of F. Subsequent manuscript review is a separate referee phase and must not be retroactively represented as independent reconstruction.
