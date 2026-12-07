"""Definition-led finite counts for the local Taylor-condition normalization."""
import itertools,json
from fractions import Fraction
cases=[]
for q in (2,3,5):
 for length in (1,2):
  for equations in (1,2,3):
   # Coordinates of s independent sections on a finite scheme of F_q-length z.
   all_vectors=list(itertools.product(range(q),repeat=length*equations))
   total=len(all_vectors)
   zero_first=sum(v[0]==0 for v in all_vectors)
   assert total==q**(length*equations)
   assert Fraction(zero_first,total)==Fraction(1,q)
   assert Fraction(total,total)==1
   wrong_full_probability=Fraction(total,q**length)
   assert (wrong_full_probability==1)==(equations==1)
   cases.append({'q':q,'length':length,'equations':equations,'restriction_count':total,'first_coordinate_zero_count':zero_first,'wrong_full_probability':str(wrong_full_probability)})
print(json.dumps({'status':'PASS','cases':cases,'negative_control':'printed q^z denominator rejects probability-one normalization whenever s>1','scope':'Finite restriction-space counts only; no probabilistic Bertini limit is inferred by enumeration.'},indent=2))
