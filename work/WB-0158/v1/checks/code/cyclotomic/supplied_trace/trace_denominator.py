"""Exact checks for cyclotomic transfers. Run with Python 3 and SymPy."""
from fractions import Fraction
from math import factorial, gcd, prod
from sympy import divisors, factorint, mobius
from pathlib import Path
import json
def v2(t):
    return (t & -t).bit_length()-1
results={}
for m in range(3,20,2):
    for N in range(2,129):
        trace=sum(Fraction(int(mobius(N//d)),int(d)**(m-1)) for d in divisors(N))
        euler=prod(1-int(p)**(m-1) for p in factorint(N))
        assert trace==Fraction(euler,N**(m-1))
        for c in (1,3,5,9,15,31):
            denominator=(trace*c/factorial(m-1)).denominator
            raw=N**(m-1)*factorial(m-1)
            assert denominator==raw//gcd(raw,c*euler)
            if N & (N-1)==0:
                assert v2(denominator)==v2(N)*(m-1)+v2(factorial(m-1))
                if m>=5:assert ((m-3)*N**(m-1))%denominator!=0
        if m in (3,5) and N in (2,4,8,12):
            results[f'm={m},N={N}']={'trace_zeta_coefficient':str(trace),'primitive_coordinate_for_c_equal_one':str(trace/factorial(m-1))}
print(json.dumps({'weights':[3,19,2],'conductors':[2,128],'odd_test_orders':[1,3,5,9,15,31],'examples':results},indent=2))
