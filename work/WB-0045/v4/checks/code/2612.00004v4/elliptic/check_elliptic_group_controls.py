#!/usr/bin/env python3
"""Finite controls from element-set definitions; Python standard library only.

Run in an empty directory containing only this file:
    python3 -I p01_elliptic_fresh_finite_controls.py
These controls check abstract group bookkeeping, not the geometric theorem.
"""

from itertools import product
import json


def elements(p, lengths):
    moduli = tuple(p ** length for length in lengths)
    return moduli, set(product(*(range(m) for m in moduli)))


def mul(x, scalar, moduli):
    return tuple((scalar * a) % modulus for a, modulus in zip(x, moduli))


def ilog_p(cardinality, p):
    exponent = 0
    while cardinality > 1:
        assert cardinality % p == 0
        cardinality //= p
        exponent += 1
    return exponent


def profile_from_sets(p, moduli, group):
    zero = (0,) * len(moduli)
    layers = []
    image = set(group)
    while True:
        socle = {x for x in image if mul(x, p, moduli) == zero}
        layers.append(ilog_p(len(socle), p))
        if image == {zero}:
            break
        image = {mul(x, p, moduli) for x in image}
    invariants = [layers[i] - layers[i + 1] for i in range(len(layers) - 1)]
    return layers, invariants


def expected_profile(lengths):
    return [lengths.count(n + 1) for n in range(max(lengths, default=0))]


def trim_zero_tail(values):
    result = list(values)
    while result and result[-1] == 0:
        result.pop()
    return result


def main():
    results = []
    for p, lengths in [(2, [1, 3]), (3, [1, 3]), (5, [1, 3]),
                       (2, [2, 2]), (3, [2, 2]), (5, [2, 2]),
                       (2, [1, 2, 4]), (3, [1, 2, 3]),
                       (2, [2, 3]), (2, [3, 4])]:
        moduli, group = elements(p, lengths)
        layers, actual = profile_from_sets(p, moduli, group)
        assert actual == expected_profile(lengths)
        p_group = {mul(x, p, moduli) for x in group}
        _, shifted = profile_from_sets(p, moduli, p_group)
        assert trim_zero_tail(shifted) == trim_zero_tail(actual[1:])
        results.append({"p": p, "cyclic_lengths": lengths,
                        "element_count": len(group),
                        "socle_dimensions_of_p_power_images": layers,
                        "finite_ulm_invariants": actual,
                        "shift_under_p_image": "PASS"})

    false_controls = []
    for p in (2, 3, 5):
        ma, a = elements(p, [1, 3])
        mb, b = elements(p, [2, 2])
        la, ua = profile_from_sets(p, ma, a)
        lb, ub = profile_from_sets(p, mb, b)
        assert len(a) == len(b) and la[0] == lb[0]
        assert ua != ub
        # A nonzero p^2-image in A and zero p^2-image in B also distinguish them.
        a_p2 = {mul(x, p ** 2, ma) for x in a}
        b_p2 = {mul(x, p ** 2, mb) for x in b}
        assert len(a_p2) > 1 and len(b_p2) == 1
        false_controls.append({"p": p,
            "false_claim": "Same group order and same p-torsion dimension determine the group",
            "verdict": "REJECTED_AS_REQUIRED",
            "A_lengths": [1, 3], "B_lengths": [2, 2],
            "common_p_torsion_dimension": la[0],
            "A_ulm": ua, "B_ulm": ub})

    print(json.dumps({"status": "PASS", "definition_based_positive_controls": results,
                      "definition_based_false_controls": false_controls,
                      "scope": "Finite abstract groups only; no geometric claim certified."},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
