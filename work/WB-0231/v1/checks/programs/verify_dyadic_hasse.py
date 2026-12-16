"""Exact small squareclass checks of the normalization in A41.

This checks the explicit rational representatives, not the
isocrystal-classification or geometric hypotheses of the proof.
"""

from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


def valuation_unit(x):
    x = Fraction(x)
    assert x
    a = 0
    n, d = x.numerator, x.denominator
    while n % 2 == 0:
        n //= 2
        a += 1
    while d % 2 == 0:
        d //= 2
        a -= 1
    return a, (n * pow(d, -1, 8)) % 8


def hilbert2(x, y):
    a, u = valuation_unit(x)
    b, v = valuation_unit(y)
    exponent = ((u - 1) // 2) * ((v - 1) // 2)
    exponent += a * ((v * v - 1) // 8)
    exponent += b * ((u * u - 1) // 8)
    return (-1) ** (exponent % 2)


def hasse(diagonal):
    ans = 1
    for x, y in combinations(diagonal, 2):
        ans *= hilbert2(x, y)
    return ans


checks = []
for a in (1, 3, 5, 7):
    reference_q = [-4, 4, 2 * a]
    fixed_q = [-4, 20, 10 * a]
    ratio = hasse(fixed_q) * hasse(reference_q)
    assert ratio == hilbert2(-2 * a, 5) == -1
    checks.append({"basic_unit": a, "ordinary_bilinear_hasse_ratio": ratio})

for m in range(6):
    value = hasse([1, -1] * (2 * m))
    assert value == (-1) ** m
    checks.append({"hyperbolic_planes": 2 * m, "hasse": value})

packet_count = 0
for scalar_val, scalar_unit, c_val, c_unit in product(
    range(-2, 3), (1, 3, 5, 7), range(-3, 4), (1, 3, 5, 7)
):
    a = Fraction(2) ** scalar_val * scalar_unit
    c = -(Fraction(2) ** c_val) * c_unit
    actual = hasse([a, 3 * a, -a * c, -3 * a * c])
    expected = -hilbert2(-3, c)
    assert actual == expected == (-1) ** ((1 + c_val) % 2)
    packet_count += 1

out = {
    "status": "PASS",
    "scope": "Exact Q2 squareclass normalization checks only; not a proof.",
    "explicit_checks": checks,
    "scalar_packet_checks": packet_count,
}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({"status": "PASS", "basic_checks": 4, "hyperbolic_checks": 6, "packet_checks": packet_count}))
