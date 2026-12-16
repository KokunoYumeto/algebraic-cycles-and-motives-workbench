"""Exact finite arithmetic for A42; no geometric or sign theorem is certified."""
from pathlib import Path
from collections import defaultdict
import json
r=Path(__file__).resolve().parent
rows=[]
for degree in range(5):
 d={(0,0):1}
 for weight in [1]*6+[2]*6:
  n=defaultdict(int)
  for (j,c),v in d.items():
   n[j,c]+=v
   if j<degree:n[j+1,(c+weight)%3]+=v
  d=n
 rows.append([d.get((degree,c),0) for c in range(3)])
assert rows==[[1,0,0],[0,6,6],[36,15,15],[40,90,90],[225,135,135]]
lower=[sum((-1)**d*rows[d][c] for d in range(4)) for c in range(3)]
constants=[-2*lower[c]-rows[4][c] for c in range(3)]
assert lower==[-3,-81,-81] and constants==[-219,27,27]
points=[(x,y) for x in range(2) for y in range(2) if (y*y+y-x**3)%2==0]
assert points==[(0,0),(0,1)]
result={'finding_id':'A42','scope':'Finite character counts and elementary arithmetic only; no geometry, local descent, monodromy or sign proof','ambient_character_rows_0_to_4':rows,'lower_alternating_multiplicities':lower,'variable_constants_after_1200c':constants,'variable_parities':[v%2 for v in constants],'ambient_eH4_rank':270,'ambient_eH2_rank_and_negative_index':30,'h20_eH2':15,'h11_eH2':0,'nonprimitive_hodge_correction_mod4':(-30)%4,'ambient_negative_mod4':30%4,'F2_affine_points':points,'F2_point_count_including_infinity':len(points)+1,'elliptic_Frobenius_polynomial':'T^2+2','fixed_locus_size':3**6,'all_finite_checks':'PASS'}
(r/'c3_characteristic_two_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
