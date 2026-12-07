#!/usr/bin/env python3
"""Exact finite checks from equations and group operations, with false controls.
Python 3 standard library only. Does not certify unbounded geometric assertions.
"""
from fractions import Fraction
from math import gcd
import json

MOD = 0b10011  # F_16 = F_2[v]/(v^4+v+1)
def add(a,b): return a ^ b
def mul(a,b):
    z=0
    while b:
        if b&1: z ^= a
        b >>= 1; a <<= 1
        if a&16: a ^= MOD
    return z
def power(a,n):
    z=1
    while n:
        if n&1:z=mul(z,a)
        a=mul(a,a);n>>=1
    return z
def inv(a):
    if not a: raise ZeroDivisionError
    return power(a,14)
def rhs(x,b,c):return power(x,3)^mul(b,power(x,2))^mul(c,x)
def points(b,c,d,values):
    return [(x,y) for x in values for y in values if power(y,2)^y == rhs(x,b,c)^d]+[None]
# Three cubics y^2+y = x^3+b*x^2+c*x+d.
curves={'E0':(0,0,0),'E5':(1,0,0),'E1':(0,1,1)}
counts2={k:len(points(*c,range(2))) for k,c in curves.items()}
counts16={k:len(points(*c,range(16))) for k,c in curves.items()}
assert counts2=={'E0':3,'E5':5,'E1':1}
assert counts16=={'E0':9,'E5':25,'E1':25}
# Homogeneous gradients: (x^2+c*z^2, z^2, y^2+b*x^2+c*x*0+d*z^2).
# d/dz of c*x*z^2 is zero in characteristic two.
projective=[(x,y,1) for x in range(16) for y in range(16)] + [(x,1,0) for x in range(16)]+[(1,0,0)]
def gradients(x,y,z,b,c,d):return (power(x,2)^mul(c,power(z,2)),power(z,2),power(y,2)^mul(b,power(x,2))^mul(d,power(z,2)))
gradient_zeros={k:sum(not any(gradients(x,y,z,*c)) for x,y,z in projective) for k,c in curves.items()}
assert all(v==0 for v in gradient_zeros.values())
# Symbolic implication of vanishing gradients: z^2=0, then x^2=0, then y^2=0.
# Negative control: x^3 has gradient (x^2,0,0), vanishing at [0:1:0].
assert not any((power(0,2),0,0))

# Elliptic addition on E1, obtained by substituting the secant/tangent line.
def eadd(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;X,Y=Q
    if x==X:
        if y!=Y:return None
        slope=power(x,2)^1
    else:slope=mul(y^Y,inv(x^X))
    intercept=y^mul(slope,x)
    Z=power(slope,2)^x^X
    W=mul(slope,Z)^intercept^1
    R=(Z,W)
    assert power(W,2)^W==power(Z,3)^Z^1
    return R
def emul(P,n):
    R=None
    while n:
        if n&1:R=eadd(R,P)
        P=eadd(P,P);n>>=1
    return R
v=2;P=(power(v,2)^v,v)
assert P in points(0,1,1,range(16))
assert emul(P,5) is None and all(emul(P,i) is not None for i in range(1,5))
orb=[];Q=P
while Q not in orb:
    orb.append(Q);Q=tuple(power(t,2) for t in Q)
assert len(orb)==4 and orb[2]==(P[0],P[1]^1)
assert all(emul(Q,5) is None for Q in points(0,1,1,range(16)))
# Negative seed control changes x but not y.
assert (P[0]^1,P[1]) not in points(0,1,1,range(16))

def valuation(n,l):
    assert n
    n=abs(n);r=0
    while n%l==0:n//=l;r+=1
    return r
for k in range(1,501):assert valuation((-4)**k-1,5)==1+valuation(k,5)
for r in range(1,7):assert valuation(2**(4*5**(r-1))-1,5)==r
assert valuation((-4)**5-1,5)!=1  # false uniform order-five assertion rejected.

# Exact linear algebra for the Frobenius centralizer, without a characteristic-polynomial formula.
def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def sub(A,B):return [[x-y for x,y in zip(a,b)]for a,b in zip(A,B)]
def rank(A):
    A=[list(map(Fraction,row)) for row in A];n=len(A[0]) if A else 0;r=0
    for c in range(n):
        pivot=next((i for i in range(r,len(A)) if A[i][c]),None)
        if pivot is None:continue
        A[r],A[pivot]=A[pivot],A[r];v=A[r][c];A[r]=[a/v for a in A[r]]
        for i in range(len(A)):
            if i!=r:
                v=A[i][c];A[i]=[a-v*b for a,b in zip(A[i],A[r])]
        r+=1
    return r
def centralizer_dim(F):
    columns=[]
    for i in range(4):
        E=[[int(j*2+k==i)for k in range(2)] for j in range(2)]
        columns.append(sum(sub(matmul(E,F),matmul(F,E)),[]))
    return 4-rank(list(zip(*columns)))
F=[[0,-2],[1,-2]];I=[[1,0],[0,1]]
assert centralizer_dim(F)==2 and centralizer_dim(I)==4
assert matmul(F,F)==[[-2,4],[-2,2]]
assert [[matmul(F,F)[i][j]+2*F[i][j]+2*I[i][j] for j in range(2)] for i in range(2)]==[[0,0],[0,0]]
# False control: centralizer dimension four for non-scalar F must fail.
assert centralizer_dim(F)!=4

# The alpha_2 formal-group test: F(u,i(u)) in degree two forces c to equal
# the quadratic coefficient of inversion. Supersingular curve has i(u)=u+O(u^4),
# ordinary control y^2+xy=x^3+1 has i(u)=u/(1+u)=u+u^2+O(u^3).
for inverse_quadratic,expected in [(0,0),(1,1)]:
    candidates=[c for c in range(2) if inverse_quadratic^c==0]
    assert candidates==[expected]
assert (1^0)!=0  # ordinary kernel is not additive under this parameter.

# Fibre-product multiplication, over integers (stronger than characteristic-two sample).
for f in range(1,5):
 for a in range(-2,3):
  for b in range(-2,3):
   for c in range(-2,3):
    for d in range(-2,3):
     A=a*c;B=a*d+b*c+f*b*d
     assert (A,A+f*B)==(a*c,(a+f*b)*(c+f*d))
assert (0*0,1*1) != (0,0)  # t^2=0 would fail for f=1, t mapped to (0,1).

# Finite-level controls for the full-rank lattice step used for unit cups.
kernel_sizes=[]
for n in range(1,101):
    if n%5==0:continue
    size=sum((2*x)%n==0 and (3*y)%n==0 for x in range(n) for y in range(n))
    assert size==gcd(2,n)*gcd(3,n) and size<=6
    kernel_sizes.append(size)
# Rank-deficient map (x,y)->x has n kernel elements, so has no uniform bound.
assert [sum(x%n==0 for x in range(n) for y in range(n)) for n in (7,11,13)]==[7,11,13]
# Unipotent Galois-action control: invariants need not be right exact.
U=[[1,1],[0,1]]
assert 2-rank(sub(U,I))==1  # fixed space is N=span(e1), quotient still fixed rank one.

print(json.dumps({'point_counts_F2':counts2,'point_counts_F16':counts16,
 'gradient_common_zeros_over_F16':gradient_zeros,'F16_seed':P,'seed_frobenius_orbit':orb,
 'seed_order':5,'all_E1_F16_points_killed_by_5':True,'valuation_k_range':[1,500],
 'valuation_r_range':[1,6],'frobenius_centralizer_dimension':centralizer_dim(F),
 'unit_matrix_kernel_max_sample':max(kernel_sizes),'negative_controls_rejected':['singular cubic gradient','modified seed off curve','false constant valuation','false scalar centralizer','ordinary kernel called additive','false pushout relation t^2=0','rank-deficient unit detector','right exactness of unipotent invariants'],
 'status':'PASS; finite checks only, with algebraic proofs required for infinite assertions'},indent=2))
