"""Finite arithmetic checks for A40, not a geometric existence proof."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json


def squarefree_mul(left, right):
    out = defaultdict(Fraction)
    for a, ca in left.items():
        for b, cb in right.items():
            if not a & b:
                out[a | b] += ca * cb
    return {k: v for k, v in out.items() if v}


weights = [1] * 6 + [3] * 6
rows = []
for degree in range(5):
    row = [0] * 4
    for subset in combinations(range(12), degree):
        row[sum(weights[j] for j in subset) % 4] += 1
    rows.append(row)
assert rows == [[1, 0, 0, 0], [0, 6, 0, 6], [36, 0, 30, 0],
                [0, 110, 0, 110], [255, 0, 240, 0]]
lower = [sum((-1) ** j * rows[j][r] for j in range(4)) for r in range(4)]
variable_constants = [-2 * lower[r] - rows[4][r] for r in range(4)]
residual_constants = [x - 1 for x in variable_constants]
assert lower == [37, -116, 30, -116]
assert variable_constants == [-329, 232, -300, 232]
assert residual_constants == [-330, 231, -301, 231]
assert sum(variable_constants) == -165

h = {1 << j: Fraction(1) for j in range(6)}
alpha = defaultdict(Fraction)
alpha[(1 << 0) | (1 << 1)] = Fraction(1, 4)
for u in (0, 1):
    for v in (2, 3, 4, 5):
        alpha[(1 << u) | (1 << v)] -= Fraction(1, 12)
for u, v in combinations((2, 3, 4, 5), 2):
    alpha[(1 << u) | (1 << v)] += Fraction(1, 12)
surface = sum(1 << j for j in (2, 3, 4, 5))
product = squarefree_mul(squarefree_mul(h, h), alpha)
assert product == {surface: Fraction(1)}
intersection = squarefree_mul(alpha, {surface: Fraction(1)})[63]
assert intersection == Fraction(1, 4)

# The cubic defining theta is irreducible over F3. The equation itself
# proves (theta,1) lies on E and y != 0 excludes two-torsion.
cubic_values = [(x ** 3 - x - 1) % 3 for x in range(3)]
assert cubic_values == [2, 2, 2]

certificate = {
    "finding_id": "A40",
    "scope": "Exact finite character and squarefree intersection calculations only",
    "character_order": ["1", "i", "-1", "-i"],
    "ambient_exterior_rows_0_to_4": rows,
    "lower_alternating_multiplicities": lower,
    "variable_rank_constants_after_900c": variable_constants,
    "residual_rank_constants_after_900c": residual_constants,
    "h_squared_alpha_at_a1": {str(k): str(v) for k, v in product.items()},
    "alpha_times_surface_at_a1": str(intersection),
    "self_surface_intersection": "6*a^2",
    "four_centre_gram": "6*a^2*I_4 - J_4/(4*a^2)",
    "gram_eigenvalues": ["6*a^2 (multiplicity 3)", "6*a^2 - 1/a^2"],
    "cubic_values_over_F3": cubic_values,
    "explicit_centre_point": "theta^3-theta-1=0, P=(theta,1) in E(F27)",
    "not_certified_by_computation": ["smoothness", "monodromy", "Chebotarev",
                                      "cycle algebraicity", "positivity theorem"],
}
destination = Path(__file__).with_name("c4_axis_certificate.json")
destination.write_text(json.dumps(certificate, indent=2) + "\n")
print(json.dumps(certificate, indent=2))
