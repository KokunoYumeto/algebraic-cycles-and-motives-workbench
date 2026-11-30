#!/usr/bin/env python3
"""Exact arithmetic checks only; not a certificate of the Honda--Tate proofs."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt

def mul(x, y, radicand):
    a,b=x; c,d=y
    return (a*c+radicand*b*d, a*d+b*c)

def conj(x): return (x[0],-x[1])
def norm(x, radicand):
    n=mul(x,conj(x),radicand)
    assert n[1]==0
    return n[0]

def phi(n):
    return sum(gcd(a,n)==1 for a in range(1,n+1))

omega=(F(1,2),F(1,2))
eta=(F(3,2),F(-1,2))
gamma=(F(12),F(-4))
assert mul(eta,(F(3,2),F(1,2)),-23)==(8,0)
assert norm(eta,-23)==8 and norm(gamma,-23)==512
assert 2*eta[0]==3 and 2*gamma[0]==24
assert all(a*a+23*b*b!=8 for b in range(-1,2) for a in range(-3,4))
assert (6+3)==9 and F(6,9)==F(2,3) and F(3,9)==F(1,3)
assert 3*3//gcd(3,2*2-3)==9
print('Nine-exponent example: norm(eta)=8, trace(eta)=3; norm(gamma)=512, trace(gamma)=24; slopes=2/3,1/3; n0=9.')

eta2=(F(1),F(1)); alpha=(F(3),F(3))
assert norm(eta2,-2)==3 and norm(alpha,-2)==27 and 2*alpha[0]==6
assert gcd(1,3)==gcd(2,3)==1
assert F(2,3)*3==2 and F(1,3)*3==1
# (T^3-alpha)(T^3-conjugate(alpha)) is exact by trace and norm.
poly={6:F(1),3:-2*alpha[0],0:norm(alpha,-2)}
assert poly=={6:1,3:-6,0:27}
print('Maximum-lowering example: norm(alpha)=27, trace(alpha)=6; polynomial=T^6-6*T^3+27; local degree 3 kills both Brauer invariants.')

M=6
orders=[m for m in range(1,2*M*M+1) if phi(m)<=M]
torsion_orders=[m for m in range(1,2*M*M+1) if M%phi(m)==0]
b=lcm(*orders)
assert b==2520
assert torsion_orders==[1,2,3,4,6,7,9,14,18]
print('For M=6: admissible cyclotomic orders by degree bound='+str(orders)+'; b=2520.')
print('For a degree-six field: phi(m)|6 permits '+str(torsion_orders)+'.')
print('PASS: all exact arithmetic assertions; field embeddings and geometric realization are proved in the paper, not certified by this program.')
