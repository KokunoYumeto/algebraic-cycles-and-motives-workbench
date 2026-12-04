#!/usr/bin/env python3
"""Construct the prime-field height equations and check finite examples.

Sparse integer exponent dictionaries are independent of the attached checker.
Coefficient calculations use bounded sparse multiplication, not the claimed
multinomial formula. Prime-field gradient checks are finite illustrations;
the universal geometric and height conclusions require the printed proofs.
"""
from pathlib import Path
from itertools import product
from math import factorial
import argparse
import datetime
import hashlib
import json
import platform


def valuation(number, prime):
    assert number != 0
    answer = 0
    while number % prime == 0:
        answer += 1
        number //= prime
    return answer


def coefficient_seed(prime, height):
    if height == 1:
        size = prime - 1
        terms = {tuple(size if i == j else 0 for i in range(size)): 1
                 for j in range(size)}
        return terms, [1] * size
    size = prime ** height - 1
    weights = ([1] * (2 * prime - 1)
               + [prime ** k for k in range(1, height - 1)
                  for _ in range(2 * prime - 2)]
               + [prime ** (height - 1)] * (prime - 2))
    tail = weights[1:]
    prefix = {0: set()}
    running = 0
    for i, weight in enumerate(tail):
        running += weight
        prefix[running] = set(range(i + 1))
    paths = []
    for target in range(size):
        if target in prefix:
            selected = prefix[target]
        else:
            selected, remainder = set(), target
            for j in reversed(range(len(tail))):
                if tail[j] <= remainder:
                    selected.add(j)
                    remainder -= tail[j]
            assert remainder == 0
        assert sum(tail[j] for j in selected) == target
        paths.append(selected)
    terms = {(size,) + (0,) * (size - 1): 1}
    for j in range(len(tail)):
        exponent = (0,) + tuple(1 + (j in paths[t]) - (j in paths[t - 1])
                                for t in range(1, size))
        assert exponent not in terms and sum(exponent) == size
        terms[exponent] = 1
    assert len(terms) == len(weights) and sum(weights) == size
    return terms, weights


def smooth_equation(seed, parameter):
    size = len(next(iter(seed)))
    m, degree = parameter - 1, parameter + 1
    assert m > size
    result = {}
    def put(exponent, coefficient=1):
        assert len(exponent) == degree and sum(exponent) == degree
        assert exponent not in result
        result[exponent] = coefficient
    for exponent, coefficient in seed.items():
        put(exponent + (1,) * (m - size) + (1, 1), coefficient)
    put((m,) + (0,) * (m - 1) + (1, 1))
    for j in range(m + 1):
        put(tuple(degree if i == j else 0 for i in range(degree)))
    put((1,) + (0,) * (degree - 2) + (parameter,), -1)
    return result


def diagonal_coefficient(terms, power):
    dimension = len(next(iter(terms)))
    target = (power,) * dimension
    admissible = [(a, c) for a, c in terms.items() if max(a) <= power]
    states = {(0,) * dimension: 1}
    largest = 1
    for _ in range(power):
        following = {}
        for a, c in states.items():
            for b, e in admissible:
                exponent = tuple(x + y for x, y in zip(a, b))
                if max(exponent) <= power:
                    following[exponent] = following.get(exponent, 0) + c * e
        states = {a: c for a, c in following.items() if c}
        largest = max(largest, len(states))
    return states.get(target, 0), largest


def projective_points(prime, variables):
    for first in range(variables):
        for tail in product(range(prime), repeat=variables - first - 1):
            yield (0,) * first + (1,) + tail


def evaluate(terms, point, prime, derivative=None):
    value = 0
    for exponents, coefficient in terms.items():
        if derivative is not None:
            coefficient *= exponents[derivative]
            if coefficient % prime == 0:
                continue
        term = coefficient
        for i, (coordinate, exponent) in enumerate(zip(point, exponents)):
            term *= pow(coordinate, exponent - (i == derivative), prime)
        value += term
    return value % prime


def build_example(prime, height, degree=None):
    assert prime >= 2 and all(prime % a for a in range(2, int(prime ** .5) + 1))
    assert height >= 1
    q = prime ** height
    parameter = q + prime if degree is None else degree - 1
    assert parameter % prime == 0 and parameter >= q + prime
    seed, weights = coefficient_seed(prime, height)
    equation = smooth_equation(seed, parameter)
    return seed, equation, weights, parameter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--p', type=int)
    parser.add_argument('--height', type=int)
    parser.add_argument('--degree', type=int)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.p is not None or args.height is not None:
        assert args.p is not None and args.height is not None
        seed, equation, weights, parameter = build_example(args.p, args.height, args.degree)
        result = {'p': args.p, 'height': args.height, 'degree': parameter + 1,
                  'variables': parameter + 1, 'dimension': parameter - 1,
                  'coordinate_order': [f'x{i}' for i in range(1, parameter)] + ['y', 'z'],
                  'integer_terms': [{'coefficient': c, 'exponents': a} for a, c in equation.items()]}
    else:
        started = datetime.datetime.now(datetime.timezone.utc).isoformat()
        result = {'status': 'running', 'started_utc': started, 'python': platform.python_version(),
                  'coefficient_cases': [], 'prime_field_gradient_cases': [], 'scope':
                  'Finite integer coefficient and F_p-point checks; not geometric smoothness or a universal height certificate.'}
        for p, h in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2)]:
            seed, equation, weights, parameter = build_example(p, h)
            q, rows = p ** h, []
            for t in range(1, q + 1):
                before, _ = diagonal_coefficient(seed, t - 1)
                after, peak = diagonal_coefficient(equation, t - 1)
                assert before == after
                if 2 <= t < q:
                    assert after == 0
                rows.append({'t': t, 'coefficient': str(after), 'largest_sparse_state_count': peak})
            numerator = int(rows[-1]['coefficient'])
            assert valuation(numerator, p) == h - 1
            predicted = factorial(q - 1)
            for w in weights:
                predicted //= factorial(w)
            assert numerator == predicted
            leading = (1 - p ** (q - 1)) * (numerator // p ** (h - 1))
            assert leading % p != 0
            result['coefficient_cases'].append({'p': p, 'h': h, 'degree': parameter + 1,
                'rows': rows, 'valuation': h - 1, 'p_series_first_coefficient': str(leading),
                'first_coefficient_mod_p': leading % p, 'passed': True})
            if (p, h) != (3, 2):
                points, zeros = 0, 0
                for point in projective_points(p, parameter + 1):
                    points += 1
                    zeros += evaluate(equation, point, p) == 0
                    assert any(evaluate(equation, point, p, j)
                               for j in range(parameter + 1))
                result['prime_field_gradient_cases'].append({'p': p, 'h': h,
                    'projective_points_examined': points, 'hypersurface_points': zeros,
                    'common_gradient_zeros': 0, 'passed': True})
        result['status'] = 'PASS'
        result['completed_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        result['program_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('x') as stream:
            stream.write(serialized)
        print(json.dumps({'status': result.get('status', 'CONSTRUCTED'), 'output': str(args.output)}))
    else:
        print(serialized, end='')


if __name__ == '__main__':
    main()
