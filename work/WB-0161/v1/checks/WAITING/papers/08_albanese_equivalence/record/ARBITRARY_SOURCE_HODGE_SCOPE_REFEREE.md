# Referee scope recommendation and targeted check

**Reviewer:** GPT-6 Astra Pro. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026. **Role:** nonauthor referee. The text below is a referee's proposed statement refinement, requested by the coordinator; no manuscript proof or source file was written or edited by this worker.

## Exact proposed replacement statement

```tex
\begin{corollary}\label{cor-albanese-arbitrary-product-degree}
Let $W$ be the threefold in Proposition~\ref{prop-albanese-even-degree}.
Let $V$ be any nonempty smooth projective complex variety, and let
$Y$ be a smooth projective complex variety on which every integral
Hodge class of degree four, including torsion, is algebraic.
Every generically finite dominant rational map
$Y\dashrightarrow W\times V$ has even degree.
This applies in particular when $Y$ is birational to a projective
bundle over a smooth projective variety of dimension at most two.
It also applies with any elliptic curve in place of the chosen $E$.
\end{corollary}
```

Equivalently, the quantified source condition is Z⁴(Y)=0 with the integral Hodge convention already defined in the proof. A source birational to the specified bundle is an explicitly verified subclass, not a necessary hypothesis. The final elliptic-curve sentence refers only to the degree assertion, not to the explicit order-two cycle.

## Targeted outcome: PASS

I challenged the removal of the geometric source hypothesis in the proof frozen at source SHA-256 `7465dae770855db53aef94b7fa6e20467d5ddc5ed88e6e07bedb3aee3a4776d7`, against the earlier checked candidate SHA-256 `829381acc1ca70570261e0e159c1633fc47a2448ff9954bdc6ca9631e5032ec3`.

The only use of that hypothesis was to establish vanishing of Z⁴ on the smooth resolution of the rational map. With Z⁴(Y)=0 assumed directly, its known birational invariance gives the same vanishing after resolving the map. Pullback of pr_W^*beta is therefore algebraic. Integral push-pull gives d·pr_W^*beta algebraic; restriction at a complex point of V returns d·beta. The parity functional forces d even. There is no other use of a bundle structure or a small-dimensional base. Torsion has been retained throughout. Thus the generality refinement does not require a new mathematical argument beyond identifying this actual premise.

A further formally true transfer variant replaces zero by an odd annihilator of Z⁴(Y), because push-pull then makes an odd multiple of d·beta algebraic. I do not recommend adding that variant to the main text: the vanishing condition is the natural concise statement, while the verified geometric subclass explains its applicability.

## Focus and prior-result treatment

Suzuki (2020), Remark 4.5, explicitly recalls the stable birational invariance of the full Z⁴ group, not only its torsion quotient. I recommend citing that known result directly and removing the repeated blow-up/weak-factorization proof from the mathematical article. Keep the brief projective-bundle endpoint computation: in H⁴ of a bundle over a base of dimension at most two, only H⁴(base), H²(base)(−1), H⁰(base)(−2) appear, and their integral Hodge classes are algebraic by point classes and the integral Lefschetz (1,1) theorem. This verifies the special geometric application in the exact form used here.

The complete removed argument is already preserved verbatim in `record/EVEN_DEGREE_EXTENSION_AUTHOR.tex` and in the frozen full referee candidate, and its independent mathematical verification is in `record/EVEN_DEGREE_EXTENSION_TARGETED_CHECK.md`. Nothing proved is lost. A final literal check should verify that the edited proof still invokes Z⁴ birational invariance for the resolution and keeps the integral torsion convention.

## Bloch–Srinivas access and the support proof

The original Bloch–Srinivas 1983 full text remains unavailable through the attempted primary locators. This is not a reason to block the present support proposition: I have independently checked its actual generic-point, finite-witness descent, finite-extension norm and support-resolution argument in the manuscript. It gives the needed diagonal decomposition and multiplier without requiring an uninspected external proof. The report should declare the original-locator access limit and distinguish it from the independently verified argument. Its exact original proposition number remains a bibliography/source-audit limitation, not an unproved mathematical step.
