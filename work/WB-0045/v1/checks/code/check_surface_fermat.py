#!/usr/bin/env python3
"""Exact arithmetic for the surface criterion's two constructions.

Checks all eigenvalue-exponent pairs and coordinate-point values for the
two degrees used in the paper. This is not a certificate of smoothness,
existence of the quotient, coherent cohomology, or the Lefschetz theorem.
Those geometric statements are proved in the manuscript.
The Hilbert-square calculation expands the nonexceptional pairing in
the formal intersection ring of a product of two surfaces, then uses
the separately proved blowup relation b_*(E^2)=-[diagonal].
"""
from pathlib import Path
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
import argparse
import hashlib
import json


def incidence_pairing():
    pair_names = {('alpha', 'gamma'): 'C', ('alpha', 'h'): 'A',
                  ('gamma', 'h'): 'B', ('h', 'h'): 'H'}
    expansion = Counter()
    # Expand (alpha_1+alpha_2)(gamma_1+gamma_2)(h_1+h_2)^2.
    for factors in product((0, 1), repeat=4):
        terms = [[], []]
        for factor, symbol in zip(factors, ['alpha', 'gamma', 'h', 'h']):
            terms[factor].append(symbol)
        if any(len(term) != 2 for term in terms):
            continue  # Every other bidegree integrates to zero.
        names = [pair_names[tuple(sorted(term))] for term in terms]
        expansion['*'.join(sorted(names))] += 1
    # Restriction to the diagonal gives (2 alpha)(2 gamma).
    exceptional_coefficient = -sum(1 for _ in product((0, 1), repeat=2))
    answer = {'a^2*H*C': Fraction(expansion['C*H'], 2),
              'a^2*A*B': Fraction(expansion['A*B'], 2),
              'b^2*C': Fraction(exceptional_coefficient, 2)}
    assert answer['a^2*H*C'] == 1
    assert answer['a^2*A*B'] == 2
    assert answer['b^2*C'] == -2
    return {'before_trace_division': dict(expansion),
            'exceptional_before_division': exceptional_coefficient,
            'trace_degree': 2,
            'pairing_coefficients': {k: str(v) for k, v in answer.items()},
            'assertions': 3}


def check():
    assertions = 0
    actions = []
    coordinates = []
    for degree in (5, 7):
        for power in range(1, degree):
            exponents = [(power * weight) % degree for weight in range(4)]
            for first, second in combinations(exponents, 2):
                assert first != second
                assertions += 1
            actions.append({'degree': degree, 'power': power,
                            'exponents': exponents})
        for index in range(4):
            point = [int(j == index) for j in range(4)]
            value = sum(x ** degree for x in point)
            assert value == 1
            assertions += 1
            coordinates.append({'degree': degree, 'point': point,
                                'integer_fermat_value': value})
    assert assertions == 68
    pairing = incidence_pairing()
    return {'status': 'PASS', 'assertions': assertions + pairing['assertions'],
            'fermat_assertions': assertions, 'incidence_pairing': pairing,
            'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'actions': actions, 'coordinate_points': coordinates,
            'scope': 'Finite exponent arithmetic and a formal intersection expansion; no geometric formal certificate.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = check()
    text = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(text)
    print(text, end='')
