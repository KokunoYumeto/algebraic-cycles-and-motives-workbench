"""Finite exact checks only; not a substitute for the A35 geometric proof."""
from fractions import Fraction
from itertools import product, combinations
import json

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
def scale(x,a): return (x[0]*a,x[1]*a)
def conj(x): return (x[0]-x[1],-x[1])
def norm(x):
    z=mul(x,conj(x)); assert z[1]==0
    return z[0]
roots=[(Fraction(1),Fraction(0)),(Fraction(0),Fraction(1)),(Fraction(-1),Fraction(-1))]
cases=[]
for Q, labels in [(2,[0]),(2,[0,1]),(3,[0,1,2]),(5,[0,1,1,2]),(7,[0,0,0,0]),(11,[1,1,2,2])]:
    v=Fraction(1,Q*Q); weights=[roots[i] for i in labels]; m=len(weights)
    actual=Fraction(0)
    for bits in product([0,1],repeat=m):
        prob=v**sum(bits)*(1-v)**(m-sum(bits)); total=(Fraction(0),Fraction(0))
        for w,b in zip(weights,bits): total=add(total,scale(w,b-v))
        actual+=prob*norm(total)**2
    aq=(Fraction(0),Fraction(0))
    for w in weights: aq=add(aq,mul(w,w))
    sig=v*(1-v); mu=v*(1-v)**4+(1-v)*v**4
    predicted=2*m*m*sig**2+norm(aq)*sig**2+m*(mu-3*sig**2)
    assert actual==predicted
    cases.append({'Q':Q,'weights':labels,'exact_fourth_moment':str(actual),'pass':True})

# h^2 alpha=[S] after cancelling the common factor a^2.
all_indices=set(range(1,7)); q0={1,6}; r0=all_indices-q0
alpha={frozenset(pair):Fraction(3 if set(pair)==q0 else (-1 if len(set(pair)&q0)==1 else 1),12)
       for pair in combinations(range(1,7),2)}
product_coeff={}
for pair in combinations(range(1,7),2):
    for ind,b in alpha.items():
        if set(pair).isdisjoint(ind):
            key=frozenset(pair)|ind
            product_coeff[key]=product_coeff.get(key,Fraction(0))+2*b
assert all(c==(1 if set(ind)==r0 else 0) for ind,c in product_coeff.items())
assert alpha[frozenset(q0)]==Fraction(1,4)
print(json.dumps({'scope':'Finite exact algebra checks; no geometry or monodromy assertion.',
                  'complex_fourth_moment_cases':cases,'lefschetz_inverse_identity':True,
                  'ambient_self_correction':str(alpha[frozenset(q0)])},indent=2))
