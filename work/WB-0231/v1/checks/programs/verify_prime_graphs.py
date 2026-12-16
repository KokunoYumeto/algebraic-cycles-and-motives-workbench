"""Exact finite-field check for A14b, independent of tensor search.

The four rows are the ac, ad, bc, bd divisor combinations.  Multiplying
each by the four graph columns must give the corresponding coordinate
vector for every nonzero residue of p modulo 5.
"""

import json

records = []
for p in range(1, 5):
    inverse = pow(p, -1, 5)
    columns = [[0, 1, 4, 0], [0, 3, 3, 0], [1, 0, 0, p],
               [2, 0, 0, 3 * p % 5]]
    coefficients = [[0, 0, 3, 4], [3, 1, 0, 0], [2, 1, 0, 0],
                    [0, 0, -2 * inverse % 5, inverse]]
    products = [[sum(c[j] * columns[j][i] for j in range(4)) % 5
                 for i in range(4)] for c in coefficients]
    assert products == [[int(i == j) for j in range(4)] for i in range(4)]
    records.append({"p_mod_5": p, "columns": columns,
                    "coefficients": coefficients, "products": products})

print(json.dumps({"finding": "A14b", "all_residues_pass": True,
                  "records": records}, indent=2))
