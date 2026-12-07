#!/usr/bin/env python3
"""Reconstructed exact supplemental checks for paper 01.

This is newly written source, not a byte recovery of the lost checks.py.
The mathematics checked here is finite symbolic/rational algebra.  In
particular, c values below are hypothetical odd integers, not computed
orders of motivic cohomology groups.

Run in a directory containing this file:
    python -I -B checks.py

The only output file is check_results.json.  All mathematical inputs and
sample ranges are embedded below; no manuscript or external data is read.
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
from fractions import Fraction
from pathlib import Path

import mpmath
import sympy as sp


CONFIG = {
    "homogeneity_r": list(range(2, 9)),
    "sign_n": list(range(4, 129)),
    "denominator_e": list(range(2, 41, 2)),
    "denominator_c": list(range(1, 40, 2)),
    "tower_e": list(range(2, 25, 2)),
    "tower_c": list(range(1, 20, 2)),
    "tower_a": list(range(1, 9)),
    "mobius_N": list(range(2, 129)),
    "mobius_e": list(range(2, 17, 2)),
}


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def v2(n: int) -> int:
    require(n > 0, "v2 requires a positive integer")
    return (n & -n).bit_length() - 1


def prime_factorization(n: int) -> dict[int, int]:
    require(n >= 1, "factorization requires n >= 1")
    factors: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def mobius(n: int) -> int:
    factors = prime_factorization(n)
    if any(exponent > 1 for exponent in factors.values()):
        return 0
    return (-1) ** len(factors)


def homogeneity_checks() -> int:
    """One case per complete u,v-dependent tuple, not per assertion."""
    u, v, w, P = sp.symbols("u v w P", nonzero=True)
    cases = 0
    for r in CONFIG["homogeneity_r"]:
        k = r - 1
        a = sp.symbols(f"a1:{k + 1}", nonzero=True)
        numerator = sp.prod(u - aj * v for aj in a)

        ordinary = [
            numerator / ((u - P * v) * (u - v) ** (k - 1)),
            *[v * aj / u for aj in a],
            v / u,
            u / (v * P),
        ]
        ordinary_expected = [
            sp.prod(w - aj for aj in a)
            / ((w - P) * (w - 1) ** (k - 1)),
            *[aj / w for aj in a],
            1 / w,
            w / P,
        ]
        special = [
            (u - v / P) * numerator / (u - v) ** r,
            *[v * aj / u for aj in a],
            v / (u * P),
            u / v,
        ]
        special_expected = [
            (w - 1 / P) * sp.prod(w - aj for aj in a)
            / (w - 1) ** r,
            *[aj / w for aj in a],
            1 / (w * P),
            w,
        ]
        for label, raw, expected in [
            ("ordinary", ordinary, ordinary_expected),
            ("special", special, special_expected),
        ]:
            require(len(raw) == len(expected), f"tuple length r={r}")
            for position, (lhs, rhs) in enumerate(zip(raw, expected)):
                substituted = sp.cancel(lhs.subs(u, w * v))
                require(
                    sp.cancel(substituted - rhs) == 0,
                    f"{label} homogeneity r={r} position={position}",
                )
                require(
                    v not in substituted.free_symbols,
                    f"{label} v dependence r={r} position={position}",
                )
            # The first block and B have no u or v; the final v-1 is
            # deliberately free and is not included in raw.
            cases += 1
    return cases


def sign_checks() -> int:
    cases = 0
    for n in CONFIG["sign_n"]:
        j = n - 1
        infinity_sign = -((-1) ** (j - 1))
        first_correction_scalar = Fraction((-1) ** (n - 1), n - 3)
        require(
            infinity_sign * first_correction_scalar == Fraction(1, n - 3),
            f"infinity sign n={n}",
        )
        cases += 1
    return cases


def denominator_checks() -> int:
    cases = 0
    for e in CONFIG["denominator_e"]:
        factorial = math.factorial(e)
        for c in CONFIG["denominator_c"]:
            numerator = c * (2**e - 1)
            x_coordinate = Fraction(numerator, factorial)
            y_coordinate = Fraction(-numerator, 2**e * factorial)
            x_formula = factorial // math.gcd(factorial, numerator)
            y_formula = (
                2**e * factorial
                // math.gcd(2**e * factorial, numerator)
            )
            require(x_coordinate.denominator == x_formula, f"x e={e} c={c}")
            require(y_coordinate.denominator == y_formula, f"y e={e} c={c}")
            require(y_formula == 2**e * x_formula, f"scale e={e} c={c}")
            require(v2(x_formula) == v2(factorial), f"v2(x) e={e} c={c}")
            require(
                v2(y_formula) == e + v2(factorial),
                f"v2(y) e={e} c={c}",
            )
            # The zeta-normalized auxiliary class is distinct from x_m.
            auxiliary = Fraction(c, factorial)
            require(
                auxiliary.denominator == factorial // math.gcd(factorial, c),
                f"auxiliary e={e} c={c}",
            )
            if e >= 4:
                require(
                    v2(factorial) > v2(e - 2),
                    f"proposed multiplier obstruction e={e}",
                )
            cases += 1
    return cases


def tower_checks() -> int:
    cases = 0
    for e in CONFIG["tower_e"]:
        factorial = math.factorial(e)
        for c in CONFIG["tower_c"]:
            for a in CONFIG["tower_a"]:
                N = 2**a
                A = N**e * factorial
                P = 1 - 2**e
                coordinate = Fraction(c * P, A)
                formula = A // math.gcd(A, abs(c * P))
                require(coordinate.denominator == formula, f"tower gcd {e,c,a}")
                require(
                    v2(formula) == a * e + v2(factorial),
                    f"tower valuation {e,c,a}",
                )
                cases += 1
    return cases


def mobius_checks() -> int:
    cases = 0
    for N in CONFIG["mobius_N"]:
        divisors = [d for d in range(1, N + 1) if N % d == 0]
        primes = tuple(prime_factorization(N))
        for e in CONFIG["mobius_e"]:
            integer_sum = sum(mobius(d) * d**e for d in divisors)
            product = math.prod(1 - p**e for p in primes)
            require(integer_sum == product, f"Mobius product N={N} e={e}")
            primitive_coefficient = sum(
                (Fraction(mobius(N // d), d**e) for d in divisors),
                start=Fraction(0),
            )
            require(
                primitive_coefficient == Fraction(product, N**e),
                f"primitive trace coefficient N={N} e={e}",
            )
            cases += 1
    return cases


def main() -> None:
    counts = {
        "homogeneity_cases": homogeneity_checks(),
        "sign_cases": sign_checks(),
        "denominator_cases": denominator_checks(),
        "two_adic_tower_cases": tower_checks(),
        "mobius_trace_cases": mobius_checks(),
    }
    examples = {
        "m3_c1": {
            "x_denominator": Fraction(3, 2).denominator,
            "y_denominator": Fraction(-3, 8).denominator,
        },
        "m5_any_odd_c_illustrated_by_c1": {
            "x_denominator": Fraction(15, 24).denominator,
            "y_denominator": Fraction(-15, 384).denominator,
        },
        "m7_hypothetical_c1_y_coordinate": str(Fraction(-63, 64 * 720)),
        "m7_hypothetical_c5_y_coordinate": str(Fraction(-5 * 63, 64 * 720)),
    }
    result = {
        "status": "passed",
        "provenance": "New reconstruction; not old script bytes or old replay.",
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "versions": {
            "python": platform.python_version(),
            "sympy": sp.__version__,
            "mpmath": mpmath.__version__,
        },
        "configuration": CONFIG,
        "case_counts": counts,
        "total_cases": sum(counts.values()),
        "examples": examples,
        "limitations": [
            "Finite exact checks supplement the written universal proofs.",
            "No computation of actual c_m values occurs.",
            "Hypothetical odd c inputs are not motivic cohomology claims.",
            "No admissibility, regulator comparison, or special-value theorem "
            "is established by this finite replay.",
            "No Lean or other formal proof assistant is run.",
        ],
    }
    Path("check_results.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("Paper 01 reconstructed supplemental checks: PASSED")
    for name, count in counts.items():
        print(f"{name}: {count}")
    print(f"total_cases: {sum(counts.values())}")
    print("output: check_results.json")


if __name__ == "__main__":
    main()
