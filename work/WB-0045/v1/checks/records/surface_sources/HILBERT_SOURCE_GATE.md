# Hilbert-square alternative: source scope and bounded novelty gate

Checked by GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode, 30 November 2026 UTC. Numerical effort setting not exposed. This work began only after the independent reconstruction was frozen. It does not alter that frozen report.

## Verified exact inputs

1. **Indranil Biswas and Amit Hogadi, _On the fundamental group of a variety with quotient singularities_.** Primary arXiv source `1311.6086v1`, submitted 24 November 2013, identifies the direct result as **Corollary 1.3**: for a connected smooth projective surface over an algebraically closed field and every n>1, the geometric étale fundamental group of its n-point Hilbert scheme is the abelianization of the surface group. There is no characteristic exclusion. Original TeX lines136–173 and arXiv HTML Introduction, Theorems1.1–1.2 and Corollary1.3, were read. The corollary is deduced there from the two preceding theorems. Their broad proofs were not independently re-proved by this source reader.

   The journal metadata is IMRN **2015**, no.5, **1421–1444**, DOI **10.1093/imrn/rnt261**. The publisher search result gives online publication on **10 December 2013**. The direct journal-page opening redirected to an inaccessible Silverchair CDN. The theorem locator is therefore verified in the primary arXiv version, not newly compared to a retrieved journal PDF.

2. **John Fogarty, _Algebraic families on an algebraic surface_, American Journal of Mathematics 90(2) (1968), 511–521.** Original journal scan read in text and visually on all of printed pp.516–518. **Proposition2.3, p.517**, gives connectedness; **Theorem2.4, p.517**, gives smoothness/nonsingularity and dimension2n for the Hilbert scheme of a nonsingular surface; **Corollary2.6, p.518**, gives the birational Hilbert–Chow morphism. The preceding pp.516–517 construct the Chow-form morphism. These geometric results are not restricted to characteristic zero. Fogarty's later coherent-cohomology conclusions do have characteristic-zero restrictions; they are not used to assert coherent H1 vanishing in characteristic two.

3. **Blowup and ampleness operations**, exact attached machine source and current webpages opened:

   - Stacks **02OS**, `divisors.tex`, `lemma-blowing-up-gives-effective-Cartier-divisor`, lines8383–8430: the exceptional inverse image is an effective Cartier divisor and O(-E)=O(1).
   - Stacks **02NS**, `divisors.tex`, `lemma-blowing-up-projective`, lines8622–8654: for a finite-type ideal the blowup is projective and O(1) is relatively ample.
   - Stacks **0892**, `morphisms.tex`, `lemma-pullback-ample-tensor-relatively-ample`, lines8829–8885: a relatively ample L tensored with the pullback of a sufficiently high power of an ample M is ample. Current webpage numbers this **Lemma29.38.7(1)**. An earlier message's numerical label was corrected immediately; the stable tag was always 0892.
   - Stacks **0B5V**, `coherent.tex`, `lemma-surjective-finite-morphism-ample`, lines4548–4554: ampleness descends and ascends along a finite surjective morphism of proper schemes over a Noetherian ring.

   Consequently, once the printed local calculation proves the finite double cover q from the diagonal blowup and the identities q* j(h)=h1+h2 and q* beta=2E, these exact sources give ampleness of `a j(h)-beta` for a sufficiently large integer a. No separate norm/Chow-line ampleness theorem or fibers-only ampleness assertion is needed.

## Characteristic-two boundary

Neither the opened Fogarty statements nor Biswas–Hogadi Corollary1.3 is being cited as the exact proof of the universal two-point-family identification with the diagonal blowup, or of its branch multiplicities in characteristic two. The final merged manuscript prints the local coordinates, the coordinate-free map through the blowup's universal property, and the étale gluing argument. It separately prints the integral graph-correspondence calculation and the distinction between the reduced boundary and its pushforward class in characteristic two. These passages were read in full in this audit. The **source gate is closed by the printed argument**, rather than by inventing a missing literature theorem. The separate expert and statement-only mathematical reports retain their own scopes. The Yuan-model proof remains independent of this second route.

## Wild finite-group quotients

The groups in the optional geometric cover computation can contain a swap of order equal to the characteristic. The free-action Stacks tag07S7 is therefore not used for the entire intermediate quotient. The exact applicable source is **SGA1 V Proposition1.8**, corrected p.90 (original marginal p.109; PDF106): a finite-group action is admissible precisely when its orbits lie in affine opens, equivalently when invariant affine opens cover. There is no freeness or tameness hypothesis. **Proposition1.1**, corrected p.88, constructs affine invariant-ring quotients. **Corollary1.5**, corrected p.89, supplies finiteness when the source is of finite type. The following repeated-number **Corollaries1.7 and1.8**, both corrected p.90, give subgroup quotients and the relative-affine invariant-algebra construction. **Proposition1.9**, pp.90–91, gives flat base-change compatibility. The primary French source, lines7415–7750, and the corrected PDF text on physical pages104–107 were opened and matched.

For the particular projectivity assertion no general wild quotient polarization theorem is needed. The local Hilbert-square calculation identifies the full quotient with the projective Hilbert scheme M. The intermediate subgroup quotient is finite over M by relative affine invariants: on each Noetherian affine base, its invariant algebra is a submodule of the finite algebra of the full cover. A finite scheme over projective M is projective. This is a use of the stated quotient geometry, not exactness of taking invariants on arbitrary coherent modules and not averaging by the group order.

## Bounded literature screen

The additional queries are rows H01 onward in `LITERATURE_SEARCHES.tsv`. They include exact combinations of Tate, Hilbert square/scheme, simple connectedness, Yuan and Biswas–Hogadi, as well as Hexagon and ECCC. The results supplied known divisor-Tate reductions to surfaces (Morrow, and Kahn's prime-subfield reduction), special K3/hyperkähler or cubic results, and unrelated contemporary pages. No exact universal fixed-field Hilbert-square descent to the stated simply connected surface class was identified in the bounded returned set. This is not a first-proof or priority claim.

Biswas–Hogadi and Fogarty should receive explicit credit for the strong known inputs. The optional route is useful as a different proof of the same main theorem, not as another main theorem based solely on a variation of numerical thresholds. Its local-coordinate and incidence computations need their own mathematical checking and precise formulation.

All originals and rendered source-page images remain outside the output directory. SHA-256 values are recorded in `VERIFIED_SOURCES.tsv`.

## Full added-section and final merged read

The entire 721-line editorial section `records/surface_editorial/HILBERT_SECOND_PROOF.tex`, SHA-256 `cba7d491974302378824fe180aedb5803fcf1f9e22d6bc426a4a49297201656e`, and its bibliography snippet, SHA-256 `072ed2b84de83851a353471dad47bfa6b9db002ae92db7ce127f056e3907f329`, were read. The merged manuscript was then independently read in full, all 1029 lines, at SHA-256 `56dde742663ac9c25ce6588dd752e8aa5e67e67c974da018fcd98964573afd6f`.

The integration resolves the two-cuts lemma's overly broad phrase “all properties” by explicitly restricting it to geometric and numerical properties. It replaces the extra Noether-formula dependency by the already verified divisor-sequence and Hilbert-polynomial argument. The duplicate final equivalence and auxiliary-prime proof are replaced by a second proof of the single main theorem using the existing prime lemma. Existing SGA1 and Stacks keys carry the arithmetic and quotient inputs; the redundant 0BTX/0B87 citations were omitted after their statements were nevertheless opened during review. SGA1 uses corrected pp.89–90, avoiding the snippet's imprecise original pagination.

Final source SHA-256 **`660f451c7e8c4df62537135d047f48ae0f9f3f6c4819100887d0c53361284540`** differs only by accurate abstract provenance and a table-of-contents depth setting. That two-part delta was read. **PASS for source scope, known-input credit and newcomer clarity on this final version.** No external theorem is marked verified solely from a search snippet or failed retrieval; no assertion of human verification or literature priority is added.
