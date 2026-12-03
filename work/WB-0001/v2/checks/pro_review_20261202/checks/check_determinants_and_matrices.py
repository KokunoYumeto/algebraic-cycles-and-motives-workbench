#!/usr/bin/env python3
"""Exact checks for E_H01_DELIGNE_v3; new implementation, not old-code replay.
GPT-6 Astra Pro (OpenAI), 2 December 2026. CC0.
Dependency: SymPy. All calculations are exact.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path
import time

import sympy as sp

HERE = Path(__file__).resolve().parent
h, t = sp.symbols("h t")


def determinants():
    rows = []
    for p in [3, 5, 7, 11, 13]:
        inverse4 = pow(4, -1, p)
        ds = [sp.Poly(1, h, modulus=p), sp.Poly(1, h, modulus=p)]
        for k in range(2, 41):
            ds.append(ds[-1] - sp.Poly(inverse4 * h ** 2, h, modulus=p) * ds[-2])
        for k in range(1, 41):
            d = ds[k]
            closed = sp.Poly(sum((-1) ** r * sp.binomial(k-r, r) * inverse4 ** r * h ** (2*r)
                                 for r in range(k//2+1)), h, modulus=p)
            assert d == closed
            derivative = d.diff()
            common = sp.gcd(d, derivative).monic()
            squarefree = common.degree() == 0
            adjacent_gcd = sp.gcd(d, ds[k-1]).monic()
            assert adjacent_gcd.degree() == 0
            if k % 2 == 0:
                assert d.degree() == k
                assert int(d.nth(0)) % p == 1
                assert int(d.LC()) % p == (-1) ** (k//2) * pow(inverse4, k//2, p) % p
                if (k+1) % p:
                    assert squarefree
            rows.append(dict(p=p, k=k, degree=d.degree(), coefficients_low_to_high=[int(d.nth(i)) % p for i in range(d.degree()+1)],
                             derivative_gcd_coefficients=[int(common.nth(i)) % p for i in range(common.degree()+1)],
                             squarefree=squarefree, adjacent_gcd_one=True,
                             sufficient_condition_applies=(k % 2 == 0 and (k+1) % p != 0), outcome="PASS"))
    assert len(rows) == 200
    # Symbolic determinant/recurrence/adjacency formula checks over Q.
    ds = [sp.Integer(1), sp.Integer(1)]
    ps = [sp.Integer(1), t]
    for k in range(2, 11):
        ds.append(sp.expand(ds[-1] - h*h*ds[-2]/4))
        ps.append(sp.expand(t*ps[-1]-ps[-2]))
    for k in range(1, 11):
        matrix = sp.eye(k)
        for j in range(k-1):
            matrix[j,j+1] = matrix[j+1,j] = h/2
        assert sp.expand(matrix.det(method="domain-ge")-ds[k]) == 0
        assert sp.expand((h/2)**k*ps[k].subs(t,2/h)-ds[k]) == 0
    z = sp.symbols("z")
    for k in range(1, 11):
        assert sp.cancel(ps[k].subs(t,z+1/z)-(z**(k+1)-z**(-k-1))/(z-1/z)) == 0
    return dict(range="odd primes <=13, every integer 1<=k<=40", case_count=len(rows),
                squarefree_count=sum(r["squarefree"] for r in rows),
                nonsquarefree_count=sum(not r["squarefree"] for r in rows),
                even_squarefree_count=sum(r["squarefree"] and r["k"] % 2 == 0 for r in rows),
                even_sufficient_condition_count=sum(r["sufficient_condition_applies"] for r in rows),
                symbolic_determinant_cases=10, symbolic_path_identity_cases=10,
                squarefree_when_condition_fails=[dict(p=r["p"],k=r["k"]) for r in rows
                                                if r["k"] % 2 == 0 and (r["k"]+1) % r["p"] == 0 and r["squarefree"]],
                cases=rows)


def exterior(matrix, degree):
    subsets = list(itertools.combinations(range(matrix.rows), degree))
    return sp.Matrix([[matrix.extract(i,j).det() for j in subsets] for i in subsets])


def matrices():
    c, L = sp.symbols("c L", nonzero=True)
    rotation = sp.Matrix([[0,-1],[1,0]])
    exchange = sp.Matrix([[0,1],[1,0]])
    phi = c*exchange
    assert rotation**2 == -sp.eye(2) and rotation**4 == sp.eye(2)
    assert rotation*phi - phi*rotation == sp.diag(-2*c,2*c)
    assert (rotation*phi)**4 == phi**4 == c**4*sp.eye(2)
    diagonal = sp.diag(L, 1/L)
    assert exchange*diagonal*exchange == diagonal.inv()
    assert (exchange*diagonal)**2 == sp.eye(2)
    assert all(sp.trace((exchange*diagonal)**(2*n)) == 2 for n in range(1,9))
    a = sp.Matrix([[0,-1],[1,-1]])
    assert a**3 == sp.eye(2) and a != sp.eye(2)
    assert exchange*a*exchange == a.inv()
    assert (a-sp.eye(2)).det() == 3
    assert sp.trace(exchange*c**3) == 0
    assert all(sp.trace(sp.kronecker_product(*([exchange*c**3]*r))) == 0 for r in range(1,5))
    # Commuting single insertion versus powers of the composite.
    s = sp.diag(1,-1)
    assert all(sp.trace(s*(c*sp.eye(2))**n) == 0 for n in range(1,9))
    assert all((s*c)**(2*n) == c**(2*n)*sp.eye(2) for n in range(1,9))

    N = sp.Matrix([[0,1,0],[0,0,1],[0,0,0]])
    B = sp.Matrix([[0,0,1],[0,-1,0],[1,0,0]])
    I = sp.eye(3)
    assert B == B.T and B.det() == 1
    assert B.inv()*N.T*B == -N and N**3 == sp.zeros(3) and N**2 != sp.zeros(3)
    aa, bb, dd, n = sp.symbols("a b d n")
    u = aa*I + bb*N + dd*N**2
    adjoint = B.inv()*u.T*B
    assert adjoint == aa*I-bb*N+dd*N**2
    assert sp.trace(adjoint*u) == 3*aa**2
    expn = I+n*N+n*n*N**2/2
    assert sp.trace(u*expn) == 3*aa
    assert sp.expand(expn.det()) == 1
    assert (expn.subs(n,1)-I).rank() == 2
    A = c*expn
    assert sp.expand(A.charpoly(t).as_expr()-(t-c)**3) == 0
    exterior_traces = []
    for degree in range(4):
        value = sp.simplify(sp.trace(exterior(A, degree)))
        assert value == sp.binomial(3,degree)*c**degree
        exterior_traces.append(str(value))
    assert sp.simplify(sp.trace(A.inv())) == 3/c
    tensor_traces=[]
    for degree in [1,2,3]:
        value=sp.simplify(sp.trace(sp.kronecker_product(*([A]*degree))))
        assert value == 3**degree*c**degree
        tensor_traces.append(str(value))
    return dict(noncommuting_equal_fourth_powers="(s Phi)^4=Phi^4=c^4 I; commutator diag(-2c,2c)",
                inverse_exchange_counterexample="(s Phi)^2=I, traces of even powers2; eigenvalues L,L^-1",
                S3_relations="a^3=s^2=I; sas=a^-1; trace(s)=0; tensor traces zero for powers1..4",
                commuting_single_insertion="trace(s Phi^n)=0 for n1..8; (s Phi)^(2n)=Phi^(2n)",
                nilpotent_N=[[int(x) for x in N.row(i)] for i in range(3)],
                symmetric_form_B=[[int(x) for x in B.row(i)] for i in range(3)],
                B_determinant=1, N_adjoint="-N", trace_adjoint_square="3*a^2",
                trace_u_exp_nN="3*a", characteristic_polynomial="(t-c)^3",
                exterior_traces=exterior_traces, tensor_traces=tensor_traces, dual_trace="3/c",
                outcome="PASS")


def main():
    started=time.monotonic()
    result=dict(date="2026-12-02",reviewer="GPT-6 Astra Pro (OpenAI); separate mode/effort not exposed",
                provenance="New exact implementation after reading submitted proofs; not replay of unavailable original scripts",
                sympy_version=sp.__version__,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                determinants=determinants(),matrices=matrices(),outcome="PASS",elapsed_seconds=time.monotonic()-started)
    (HERE/'determinants_and_matrices_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({"outcome":result['outcome'],"determinant_cases":result['determinants']['case_count'],
                      "squarefree_count":result['determinants']['squarefree_count'],
                      "elapsed_seconds":result['elapsed_seconds'],"source_sha256":result['source_sha256']}))


if __name__ == '__main__':
    main()
