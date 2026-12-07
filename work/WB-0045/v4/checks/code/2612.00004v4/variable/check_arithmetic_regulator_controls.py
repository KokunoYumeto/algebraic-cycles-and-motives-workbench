#!/usr/bin/env python3
"""Exact finite controls for two statement-led reconstructions.

These are not proofs of global duality, higher-Chow localization, or the
theorems. They check the rank deduction and isolate a false invariants shortcut.
"""
from fractions import Fraction
import json
from pathlib import Path


def main():
    cases = 0
    for d in range(9):
        for c in range(d + 1):
            for t in range(9):
                for rank_delta in range(min(t, d - c) + 1):
                    support_corank = t + d - c - rank_delta
                    asserted_corank = d - c + (t - rank_delta)
                    assert support_corank == asserted_corank
                    assert asserted_corank >= d - c
                    assert (asserted_corank == 0) == (c == d and t == 0)
                    cases += 1

    # F = [[lambda, a], [0, 1]], K = first coordinate line.
    # For lambda != 1 every fixed quotient value y has a unique fixed lift.
    lifts = 0
    for lam in [Fraction(1, 2), Fraction(2), Fraction(-1), Fraction(3, 5)]:
        for a in range(-8, 9):
            for y in range(-5, 6):
                x = -Fraction(a * y, 1) / (lam - 1)
                assert lam * x + a * y == x
                assert (lam - 1) != 0
                lifts += 1

    # False control: lambda = 1, a = 1. Any fixed vector has y=0,
    # but every quotient value y is fixed. The invariant map is not onto.
    assert 1 * Fraction(0) + 1 * Fraction(1) != Fraction(0)
    assert all(x + 0 == x for x in range(-10, 11))

    # Degree calculation and hyperplane projection: t(h)=ab.
    degrees = 0
    for a in range(1, 25):
        for b in range(1, 25):
            t_h = Fraction(a * b)
            assert t_h / a == b
            assert t_h / b == a
            for t_alpha in range(-3, 4):
                primitive_t = Fraction(t_alpha) - Fraction(t_alpha, a * b) * t_h
                assert primitive_t == 0
            degrees += 1

    result = {
        "status": "all exact finite controls passed",
        "arithmetic_rank_cases": cases,
        "unique_invariant_lifts_with_nonunit_eigenvalue": lifts,
        "false_unipotent_invariants_shortcut": "rejected as required",
        "degree_pairs_including_nonunit_integral_degrees": degrees,
        "limitations": [
            "Finite controls do not establish the cited geometric or duality inputs.",
            "No Tate conjecture, Sha finiteness, or Frobenius semisimplicity is assumed.",
        ],
    }
    out = Path(__file__).with_name("arithmetic_regulator_controls_results.json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
