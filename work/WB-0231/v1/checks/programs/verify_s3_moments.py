"""Exact arithmetic checks for A20/A21; not a proof of geometric existence."""
from fractions import Fraction as F
from itertools import permutations,product
from math import comb
from pathlib import Path
import json
G=list(permutations(range(3)))
one=(0,1,2)
s=(1,0,2)
def mul(g,h):return tuple(g[h[i]] for i in range(3))
def inv(g):return tuple(g.index(i) for i in range(3))
def sign(g):return (-1)**sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))
def char(g):return [1,sign(g),sum(g[i]==i for i in range(3))-1]
def add(a,b):return {g:a.get(g,F(0))+b.get(g,F(0)) for g in G}
def scale(a,c):return {g:v*c for g,v in a.items()}
def conv(a,b):
 out={g:F(0) for g in G}
 for g,x in a.items():
  for h,y in b.items():out[mul(g,h)]+=x*y
 return out
def star(a):return {g:a.get(inv(g),F(0)) for g in G}
delta={g:F(int(g==one)) for g in G}
e1={g:F(1,6) for g in G}; es={g:F(sign(g),6) for g in G}
e2=add(delta,scale(add(e1,es),-1))
pm={g:F(int(g==one)+int(g==s),2) for g in G}
mm={g:F(int(g==one)-int(g==s),2) for g in G}
blocks=[e1,es,conv(e2,pm),conv(e2,mm)]
assert all(conv(a,a)==a and star(a)==a for a in blocks)
assert all(not any(conv(a,b).values()) for i,a in enumerate(blocks) for j,b in enumerate(blocks) if i!=j)
assert all(sum((a[g] for a in blocks),F(0))==delta[g] for g in G)
# Exterior powers of H1 = 4*sign + 4*standard, dimension12.
idchars=[comb(12,j) for j in range(13)]
schars=[sum(comb(4,a)*comb(8,j-a)*(-1)**(j-a) for a in range(max(0,j-8),min(4,j)+1)) for j in range(13)]
rchars=[comb(4,j//3) if j%3==0 else 0 for j in range(13)]
# Char of order3 element: (1+t)^4(1+zeta*t)^4(1+zeta^2*t)^4=(1+t^3)^4.
def mults(values):
 i,t,r=map(F,values)
 return [(i+3*t+2*r)/6,(i-3*t+2*r)/6,(2*i-2*r)/6]
h4=mults([idchars[4],schars[4],rchars[4]])
assert h4==[74,91,165]
lower=[sum((-1)**j*arr[j] for j in range(4)) for arr in [idchars,schars,rchars]]
assert lower==[-165,-5,-3]
# Weighted fourth moments, direct finite Bernoulli enumeration.
checks=[]
for v in [F(1,4),F(1,9),F(1,25)]:
 for weights in [(2,-1,0),(1,1,1,1),(2,0,-1,-1)]:
  actual=F(0)
  for bits in product([0,1],repeat=len(weights)):
   probability=F(1)
   for b in bits:probability*=v if b else 1-v
   value=sum(w*(b-v) for w,b in zip(weights,bits))
   actual+=probability*value**4
  s2=sum(w*w for w in weights);s4=sum(w**4 for w in weights)
  mu4=v*(1-v)**4+(1-v)*v**4
  formula=3*v*v*(1-v)**2*(s2*s2-s4)+mu4*s4
  assert actual==formula
  checks.append({'v':str(v),'weights':weights,'moment':str(actual)})
out={'scope':'Exact arithmetic only; no geometric existence or monodromy theorem certified by this script.',
     'irreducible_character_inner_products':[[str(sum(F(char(g)[i]*char(g)[j],6) for g in G)) for j in range(3)] for i in range(3)],
     'four_idempotents_self_adjoint_orthogonal_sum_one':True,
     'H4_ambient_multiplicities':list(map(int,h4)),
     'alternating_low_degree_character':[int(x) for x in lower],
     'variable_multiplicities':'[5d/6-8c-12, 5d/6+8c-39, 5d/3-57], d=int_X h^6, c=int_FixComponent h^2',
     'variable_parities':[0,1,1],
     'residual_after_regular6_parities':[1,0,1],
     'residual_minimum_potential_tate':3,
     'enumerated_moment_checks':checks}
p=Path(__file__).with_name('s3_moment_certificate.json');p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'certificate':p.name,'H4_multiplicities':out['H4_ambient_multiplicities'],'moment_checks':len(checks),'pass':True}))
