"""Exact finite checks for one statement-only mathematical attempt.

This checks the relation matrices and arithmetic of the construction.
It is not a proof of the universal theorem and does not check smoothness
of the general family over F_p.  No other project file is read.
"""
import sys
from itertools import combinations
from math import factorial
import sympy as sp

def weight_system(p, h):
    groups = []
    weights = []
    counts = [2*p-1] + [2*p-2]*(h-2) + [p-2]
    for j, size in enumerate(counts):
        if not size:
            continue
        start = len(weights)
        groups.append((j, list(range(start, start+size))))
        weights.extend([p**j]*size)
    return weights, groups

def relation_matrix(p, h):
    w, groups = weight_system(p,h)
    rows = []
    r = len(w)
    for _, inds in groups:
        for i in inds[1:]:
            row = [0]*r
            row[i], row[inds[0]] = 1, -1
            rows.append(row)
    for (_, lower), (_, upper) in zip(groups, groups[1:]):
        row = [0]*r
        row[upper[0]] = 1
        for i in lower[:p]:
            row[i] = -1
        rows.append(row)
    return w, sp.Matrix(rows)

def vp_factorial(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total

def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total+1):
        for tail in compositions(total-first,parts-1):
            yield (first,)+tail

print("Python:",sys.version.split()[0])
print("SymPy:",sp.__version__)
print("Relation, variable-count, and valuation checks:")
cases = [(2,h) for h in range(2,9)]
cases += [(3,h) for h in range(2,7)]
cases += [(5,h) for h in range(2,5)]
cases += [(7,h) for h in range(2,4)]
for p,h in cases:
    q=p**h
    d=q+p+1
    m=q-1
    w,V=relation_matrix(p,h)
    r=len(w)
    assert sum(w)==m
    assert r==(2*h-1)*(p-1)
    assert V.rows==r-1 and V.cols==r
    assert V.rank()==r-1
    assert V*sp.Matrix(w)==sp.zeros(r-1,1)
    assert all(v in [-1,0,1] for v in V)
    padding=d-2*(r-1)
    assert padding>=3
    rows=[]
    for row in V.tolist():
        rows.append([1+a for a in row])
        rows.append([1-a for a in row])
    rows.extend([[1]*r for _ in range(padding)])
    E=sp.Matrix(rows)
    assert E.rows==d and E.cols==r
    assert all(sum(E[:,j])==d for j in range(r))
    assert E*sp.Matrix(w)==sp.ones(d,1)*m
    assert len({tuple(E[:,j]) for j in range(r)})==r
    val=vp_factorial(m,p)-sum(vp_factorial(a,p) for a in w)
    assert val==h-1
    print(f"p={p}, h={h}, d={d}, r={r}, padding={padding}, valuation={val}: PASS")

print("Small direct multiplicity enumeration:")
for p,h in [(2,2),(2,3),(3,2)]:
    w,V=relation_matrix(p,h)
    m=p**h-1
    solutions=[]
    for a in range(1,m+1):
        hits=[]
        for k in compositions(a,len(w)):
            if all(sum(V[i,j]*k[j] for j in range(len(w)))==0 for i in range(V.rows)):
                hits.append(k)
        if a<m:
            assert hits==[]
        else:
            assert hits==[tuple(w)]
        if hits:
            solutions.append((a,hits))
    B=factorial(m)
    for a in w:
        B//=factorial(a)
    assert B==factorial(m)//sp.prod(factorial(a) for a in w)
    print(f"p={p}, h={h}, first balanced multiplicities={solutions}, B={B}: PASS")

print("Characteristic-two septim Euclidean certificate:")
x=sp.symbols("s")
poly=lambda e: sp.Poly(e,x,modulus=2)
A=poly(x**13+x+1)
B=poly(x**21+x**11+x**7+1)
R1=poly(x**11+x**9+x**8+x**7+1)
R2=poly(x**10+x**8+x**7+x**2+x)
R3=poly(x**7+x**3+x**2+1)
R4=poly(x**6+x**5+x**4+x**3+1)
R5=poly(x**2+x)
identities=[
    B-poly(x**8)*A-R1,
    A-poly(x**2+1)*R1-R2,
    R1-poly(x)*R2-R3,
    R2-poly(x**3+x+1)*R3-R4,
    R3-poly(x+1)*R4-R5,
    R4-poly(x**4+x**2)*R5-poly(1),
]
assert all(t.is_zero for t in identities)
assert sp.gcd(A,B)==poly(1)
assert poly(x**26+x**2+1)==A*A
assert poly(x**42+x**22+x**14+1)==B*B
print("All six displayed identities, gcd=1, and square reductions: PASS")
print("VERDICT REMAINS PARTIAL: no general F_p smoothing has been established.")

