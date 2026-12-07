# Cyclotomic exact-arithmetic audit

Run `python -I -B audit_cyclotomic.py` with Python3 and SymPy1.14.0, redirecting stdout to a JSON file. The delivered output is audit_results.json. REPLAY.json records a second run from an empty directory containing only the delivered script, geometry_cases.json and requirements.txt; stdout matches byte for byte.

This program was reconstructed from definitions after deletion of the earlier working directory. It is not byte-identical recovery of the earlier code. The182 numeric cases are re-extracted from the supplied certificate, whose fingerprint is recorded in geometry_cases.json. The absent named historical geometry program was never represented as rerun. Forty-two extra cases are chosen by source-chart conditions before examining the face result, including N=1, nonprimitive roots and characteristic dividingN.

The projective-coordinate test inserts both face values at every position of the leading and first correction graphs, then tests their defining equations. All182 supplied cases retain exactly one lift, the expected B-infinity face. Extra cases report accidental finite-field intersections with other faces rather than pretending every chart point is generic. All224 contain the required face. The omission tests reconstruct every omitted coordinate. Homogeneity is tested by independently evaluating u=wv at three different values ofv. Polynomial tests over characteristics2,3,5 certify nonzero defining differences in their specified specializations.

Arithmetic uses every odd hypothetical c from1through255 in weights3through41 and six odd hypothetical orders for conductors2through128 in odd weights3through19. These are inputs, not computed motivic group orders. Primitive-root sums use Newton sums of the cyclotomic polynomial, exact1024-term rational series and rigorous integral-tail bounds. Controls reject the wrong multiplier32, a missing factorial, half the transfer, and cyclicity of every unit group. The residual-denominator gcd identity is checked for all transfer cases.

## Development failure retained

The first reconstruction incorrectly asserted that every new chart point must have a unique face lift. It failed at n=8,N=2,p=103,xi=1,t=(2,3,4,5,6,102),u=2, with W1-infinity faces in positions6and7. At this special point the ordered tail relation coincides because t_r=-1. The proof claims distinct generic components, not disjoint components at every point. The case is retained, no sampling condition was added to filter by the expected outcome, and all observed additional face intersections are reported. This is a corrected test-scope assumption, not a change to the theorem.

These computations do not prove global admissibility or the motivic regulator comparison, determine c_m, or replay external Lean, K-group determinant or Vandiver computations. Those inputs and proofs are separately cited and checked at their stated interfaces. All program outputs must be interpreted within this scope.
