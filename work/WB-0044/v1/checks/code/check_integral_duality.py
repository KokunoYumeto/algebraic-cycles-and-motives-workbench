#!/usr/bin/env python3
"""Exact finite calculations used in the integral-incidence candidate.

This verifies the displayed exterior-algebra coefficient, the ordinary
hyperelliptic example, and the finite S_7-module calculation.  It does not
certify the geometric monodromy or specialization arguments.
Run: python3 code/check_integral_duality.py
"""
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


def add(*polys):
    result = {}
    for poly in polys:
        for word, value in poly.items():
            result[word] = result.get(word, 0) + value
    return {word: value for word, value in result.items() if value}


def scale(poly, coefficient):
    return {word: value * coefficient for word, value in poly.items() if value * coefficient}


def wedge(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if set(a) & set(b):
                continue
            inversions = sum(x > y for x in a for y in b)
            word = tuple(sorted(a + b))
            result[word] = result.get(word, 0) + (-1) ** inversions * ca * cb
    return {word: value for word, value in result.items() if value}


def basis(i):
    return {(i,): Fraction(1)}


def theta_difference(offset):
    # Variables ordered x_1,...,x_6,t_1,...,t_6,s_1,...,s_6.
    return add(*(wedge(add(basis(2 * i), scale(basis(offset + 2 * i), -1)),
                       add(basis(2 * i + 1), scale(basis(offset + 2 * i + 1), -1)))
                 for i in range(3)))


def normalized_curve_class(offset):
    theta_x = add(*(wedge(basis(2 * i), basis(2 * i + 1)) for i in range(3)))
    translated = theta_difference(offset)
    return scale(add(wedge(translated, translated), scale(wedge(theta_x, theta_x), -1)),
                 Fraction(1, 2))


def parameter_degree_one(poly, offset):
    return {word: value for word, value in poly.items()
            if sum(offset <= i < offset + 6 for i in word) == 1}


def pushforward_x(poly):
    # Integral x_1 wedge ... wedge x_6 = 1.  Other x-degrees integrate to zero.
    return {tuple(i for i in word if i >= 6): value
            for word, value in poly.items() if tuple(i for i in word if i < 6) == tuple(range(6))}


def det3(matrix):
    return sum((-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
               * matrix[0][p[0]] * matrix[1][p[1]] * matrix[2][p[2]]
               for p in itertools.permutations(range(3)))


def swap_bits(vector, i, j):
    return vector ^ ((1 << i) | (1 << j)) if ((vector >> i) ^ (vector >> j)) & 1 else vector


def binary_span(vectors):
    span = {0}
    for vector in vectors:
        span |= {v ^ vector for v in tuple(span)}
    return span


def main():
    checks = []
    def require(name, condition):
        assert condition, name
        checks.append(name)

    curve_t = parameter_degree_one(normalized_curve_class(6), 6)
    curve_s = parameter_degree_one(normalized_curve_class(12), 12)
    incidence = pushforward_x(wedge(curve_t, curve_s))
    principal = add(*(add(wedge(basis(6 + 2 * i), basis(12 + 2 * i + 1)),
                         scale(wedge(basis(6 + 2 * i + 1), basis(12 + 2 * i)), -1))
                      for i in range(3)))
    require('exact mixed incidence equals minus twice principal pairing', incidence == scale(principal, -2))
    require('all translated curve coefficients are integral',
            all(v.denominator == 1 for v in normalized_curve_class(6).values()))
    require('mixed incidence has exactly six terms', len(incidence) == 6)

    # f=x^7-x over F_5; f^2=x^14+3x^8+x^2.
    square_coefficients = {14: 1, 8: 3, 2: 1}
    cartier = [[square_coefficients.get(5 * i - j, 0) for j in range(1, 4)]
               for i in range(1, 4)]
    require('Cartier-Manin matrix entries', cartier == [[0, 0, 1], [0, 3, 0], [1, 0, 0]])
    require('Cartier-Manin determinant is 2 modulo 5', det3(cartier) % 5 == 2)
    # Check all geometric roots from their defining relation, rather than
    # assuming a check on F_5-rational roots detects geometric smoothness.
    # At a common root, x=0 gives f'=-1; otherwise x^6=1 gives f'=1.
    require('derivative nonzero at zero', (-1) % 5 != 0)
    require('derivative nonzero at every nonzero geometric root', (7 * 1 - 1) % 5 != 0)

    even = {v for v in range(128) if v.bit_count() % 2 == 0}
    require('even-sum module has dimension six', len(even) == 64)
    transpositions = list(itertools.combinations(range(7), 2))
    require('transpositions preserve the module', all(swap_bits(v, i, j) in even for v in even for i, j in transpositions))
    require('every nonzero even vector yields a weight-two difference',
            all(any((v ^ swap_bits(v, i, j)).bit_count() == 2 for i, j in transpositions)
                for v in even if v))
    weight_two = {(1 << i) | (1 << j) for i, j in transpositions}
    require('weight-two orbit spans the entire even-sum module', binary_span(weight_two) == even)
    require('degree-eight equation', 8 ** 2 == 2 ** 6)
    require('kernel-order contradiction', 8 < len(even))

    result = {
        'status': 'PASS',
        'assertions': len(checks),
        'checks': checks,
        'incidence_terms': [{'indices': list(word), 'coefficient': int(value)}
                            for word, value in sorted(incidence.items())],
        'cartier_manin_matrix_mod_5': cartier,
        'cartier_manin_determinant_mod_5': det3(cartier) % 5,
        'even_sum_module_order': len(even),
        'scope': 'Exact finite arithmetic only; geometric hypotheses require the written proof and opened sources.',
        'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
