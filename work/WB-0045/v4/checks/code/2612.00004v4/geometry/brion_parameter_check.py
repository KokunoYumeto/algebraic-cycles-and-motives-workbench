"""Check the two-point parameter repair; no geometric normality theorem is sampled."""
import json

def roots_and_derivatives(p, coefficients):
    roots=[]
    for z in range(p):
        value=sum(c*pow(z,i,p) for i,c in enumerate(coefficients))%p
        if value==0:
            derivative=sum(i*c*pow(z,i-1,p) for i,c in enumerate(coefficients) if i)%p
            roots.append([z,derivative])
    return roots

rows=[]
for p in (2,3,5,7,11,13):
    corrected=roots_and_derivatives(p,(0,-1,1))
    assert len(corrected)==2 and all(d for z,d in corrected)
    assert {z for z,d in corrected}=={0,1}
    original=roots_and_derivatives(p,(-1,0,1))
    if p==2:
        assert original==[[1,0]]
        assert len([z for z,d in corrected if z!=0])==1
    else:
        assert len(original)==2 and all(d for z,d in original)
    rows.append({'p':p,'original_roots_derivatives':original,'corrected_roots_derivatives':corrected})
print(json.dumps({'status':'PASS','rows':rows,'negative_controls':['original parameter has one double root at characteristic two','using punctured A1 after the repair removes a required contraction point'],'scope':'Checks only the parameter roots and derivatives. Étale-local cone normality and the torsor gluing are proved in the written argument.'},indent=2))
