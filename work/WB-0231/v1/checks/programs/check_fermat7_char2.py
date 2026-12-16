#!/usr/bin/env python3
"""Exact finite certificate for the F_7^4 / F_2 character calculation.

No cycle-class injectivity or positivity is inferred by this computation.
Finite-field addition is XOR; multiplication is modulo T^3+T+1.
Cyclotomic integers are represented in Z[z]/(1+z+...+z^6).
"""
import json
from pathlib import Path


def mul(x, y):
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= 0b1011
    return z


powers = [1]
for _ in range(6):
    powers.append(mul(powers[-1], 2))
assert len(set(powers)) == 7 and mul(powers[-1], 2) == 1
logs = {x: i for i, x in enumerate(powers)}


def reduce_cyclotomic(v):
    assert len(v) == 7
    return [v[i] - v[6] for i in range(6)]


def jacobi(a):
    # First coordinate fixed to 1. Since char=2 and sum(a)=0 mod7,
    # the remaining coordinates sum to 1, and sign (-1)^4 is +1.
    state = [[0] * 7 for _ in range(8)]
    state[0][0] = 1
    for exponent in a[1:]:
        nxt = [[0] * 7 for _ in range(8)]
        for s in range(8):
            for e in range(7):
                if not state[s][e]:
                    continue
                for x in powers:
                    nxt[s ^ x][(e + exponent * logs[x]) % 7] += state[s][e]
        state = nxt
    return reduce_cyclotomic(state[1]), state[1]


def hodge(a, t):
    residues = [(t * x) % 7 for x in a]
    assert all(residues) and sum(residues) % 7 == 0
    q = sum(residues) // 7 - 1
    return {"multiplier": t, "residues": residues, "sum": sum(residues),
            "hodge_type": [4 - q, q]}


alpha = [1, 1, 1, 3, 3, 5]
beta = [1, 1, 1, 1, 1, 2]
report = {"field": "F2[T]/(T^3+T+1)", "primitive_element_powers": powers,
          "frobenius_subgroup_mod7": [1, 2, 4],
          "alpha": {"tuple": alpha, "orbit": []},
          "beta": {"tuple": beta, "orbit": []},
          "scope": "Finite character and Jacobi-sum checks only; algebraicity is proved separately by the geometric construction F13, not by this computation."}
for name, a in [("alpha", alpha), ("beta", beta)]:
    for t in range(1, 7):
        item = hodge(a, t)
        item["jacobi_coefficients"], item["raw_counts"] = jacobi(item["residues"])
        report[name]["orbit"].append(item)

assert all(x["jacobi_coefficients"] == [64, 0, 0, 0, 0, 0]
           for x in report["alpha"]["orbit"])
assert sorted(x["hodge_type"][1] for x in report["alpha"]["orbit"]) == [1, 1, 2, 2, 3, 3]
assert sum(report["beta"]["orbit"][t - 1]["hodge_type"][1]
           for t in [1, 2, 4]) == 3
assert sum(report["beta"]["orbit"][t - 1]["hodge_type"][1]
           for t in [3, 5, 6]) == 9
report["beta"]["normalized_crystalline_slopes"] = [1, 3]
out = Path(__file__).with_name("fermat7_char2_certificate.json")
out.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"alpha_jacobi": report["alpha"]["orbit"][0]["jacobi_coefficients"],
                  "alpha_hodge_q": [x["hodge_type"][1] for x in report["alpha"]["orbit"]],
                  "beta_jacobi": report["beta"]["orbit"][0]["jacobi_coefficients"],
                  "beta_slopes": report["beta"]["normalized_crystalline_slopes"],
                  "certificate": out.name}))
