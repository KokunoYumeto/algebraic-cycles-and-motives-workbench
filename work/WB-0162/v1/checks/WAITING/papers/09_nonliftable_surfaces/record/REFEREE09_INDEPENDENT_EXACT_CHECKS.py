from pathlib import Path
from itertools import combinations, product
from fractions import Fraction
from collections import Counter
from math import gcd, lcm, prod
import hashlib, json, time
import sympy as sp

OUT=Path('/tmp/paper09_referee_checks.json')

def signature(seq):
    return -1 if sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))%2 else 1

def stabilizer():
    quads=list(combinations(range(8),4))
    def xor(q):
        z=0
        for i in q:z^=i
        return z
    support=[q for q in quads if xor(q)==0]
    coeff={q:i+1 for i,q in enumerate(support)}
    determinants=[]
    for d in range(8):
        rows=[q for q in quads if xor(q)==d][:8]
        ri={q:i for i,q in enumerate(rows)}
        M=[[0]*8 for _ in rows]
        for q,b in coeff.items():
            for j in q:
                z=[j^d if x==j else x for x in q]
                if len(set(z))<4:continue
                row=tuple(sorted(z))
                if row in ri:M[ri[row]][j]+=signature(z)*b
        determinants.append(int(sp.Matrix(M).det()))
    return {'support':support,'determinants':determinants,'mod101':[x%101 for x in determinants]}

def localization(g,mode):
    n=2*g; m=n-4; r=m*(m-1)//2; delta=4*m-r
    t=[i if mode==1 else i*i+7 for i in range(1,n+1)]
    ans=Fraction(0)
    for I in combinations(range(n),4):
        J=[j for j in range(n) if j not in I]
        h=-sum(t[i] for i in I)
        numerator=h**delta*prod(h-t[j]-t[k] for j,k in combinations(J,2))
        denominator=prod(t[j]-t[i] for i in I for j in J)
        ans+=Fraction(numerator,denominator)
    assert ans.denominator==1
    return int(ans)

def bounded_profiles(sizes,g):
    suffix=[0]*(len(sizes)+1)
    for i in range(len(sizes)-1,-1,-1):suffix[i]=suffix[i+1]+sizes[i]
    def rec(i,left,part):
        if i==len(sizes):
            if left==0:yield tuple(part)
            return
        for r in range(max(0,left-suffix[i+1]),min(sizes[i],left)+1):
            yield from rec(i+1,left-r,part+[r])
    yield from rec(0,g,[])

def allowed_masks(weights,divisors=False):
    ans=[]
    for I in combinations(range(len(weights)),4):
        ww=[weights[i] for i in I]
        if sum(ww):continue
        if divisors:
            cc=Counter(ww)
            if cc[0]%2 or any(cc[w]!=cc[-w] for w in cc if w):continue
        ans.append(sum(1<<i for i in I))
    return ans

def block_data(weights):
    return [(w,[i for i,x in enumerate(weights) if x==w]) for w in sorted(set(weights))]

def profile_data(blocks,r):
    P=0; columns=[]
    for (_,indices),rr in zip(blocks,r):
        for j in indices[:rr]:P|=1<<j
        columns.extend((j,k) for j in indices[:rr] for k in indices[rr:])
    return P,columns

def fivefold_distributions():
    out={}
    for m in range(3):
        weights=[-3]*m+[-1]*3+[0]*(4-2*m)+[1]*3+[3]*m
        blocks=block_data(weights); sizes=[len(I) for _,I in blocks]
        masks=allowed_masks(weights)
        cc=Counter()
        for r in bounded_profiles(sizes,5):
            P,cols=profile_data(blocks,r)
            codim=sum((I&P).bit_count()>=3 for I in masks)
            d=len(cols)
            if m==1 and any(w==0 and rr==1 for (w,_),rr in zip(blocks,r)):d-=1
            cc[codim-d]+=1
        out[m]={'dimension':len(masks),'profile_count':sum(cc.values()),'distribution':dict(sorted(cc.items()))}
    return out

def polygons(g):
    types=[(Fraction(0),1),(Fraction(1,2),1)]
    for d in range(3,g+1):
        for a in range(1,(d-1)//2+1):
            if gcd(a,d)==1:types.append((Fraction(a,d),d))
    def rec(i,left,part):
        if i==len(types):
            if left==0:yield tuple(part)
            return
        s,d=types[i]
        for count in range(left//d+1):
            yield from rec(i+1,left-d*count,part+([(s,d*count)] if count else []))
    yield from rec(0,g,[])

def weights_of(poly):
    scale=lcm(2,*(s.denominator for s,m in poly))
    weights=[]
    for s,m in poly:
        w=int((s-Fraction(1,2))*scale)
        if w==0:weights.extend([0]*(2*m))
        else:weights.extend([w]*m+[-w]*m)
    return sorted(weights)

def row_entries(I,P,columns):
    entries={}
    for col,(j,k) in enumerate(columns):
        if I>>j&1 and not (I>>k&1):
            J=I^(1<<j)^(1<<k)
            if (J&P).bit_count()>=3:continue
            # Replacing j by k crosses precisely the intervening occupied indices.
            between=sum(I>>z&1 for z in range(min(j,k)+1,max(j,k)))
            entries[col]=(J,-1 if between%2 else 1)
    return entries

def match_count(rows,ncols):
    match=[-1]*ncols
    def aug(i,seen):
        for j in rows[i]:
            if seen[j]:continue
            seen[j]=True
            if match[j]<0 or aug(match[j],seen):
                match[j]=i
                return True
        return False
    return sum(aug(i,[False]*ncols) for i in range(len(rows)))

def value(weights,mask,trial,prime):
    key='P09-referee-v1|'+','.join(map(str,weights))+'|'+str(mask)+'|'+str(trial)
    return int.from_bytes(hashlib.sha256(key.encode()).digest()[:8],'big')%prime

def elimination(M,p):
    M=[row[:] for row in M]
    n=len(M); m=len(M[0]) if n else 0
    r=0; det=1; pivots=[]
    for c in range(m):
        pivot=next((i for i in range(r,n) if M[i][c]%p),None)
        if pivot is None:continue
        if pivot!=r:M[r],M[pivot]=M[pivot],M[r];det=-det
        pv=M[r][c]%p;det=det*pv%p
        inv=pow(pv,-1,p)
        M[r]=[(v*inv)%p for v in M[r]]
        for i in range(r+1,n):
            a=M[i][c]%p
            if a:M[i]=[(x-a*y)%p for x,y in zip(M[i],M[r])]
        pivots.append(c);r+=1
        if r==n:break
    return r,pivots,det%p

def decide(weights,divisors):
    g=len(weights)//2; blocks=block_data(weights); sizes=[len(I) for _,I in blocks]
    masks=allowed_masks(weights,divisors)
    profiles=[]
    for r in bounded_profiles(sizes,g):
        P,columns=profile_data(blocks,r)
        rows=[I for I in masks if (I&P).bit_count()>=3]
        profiles.append((len(rows)-len(columns),r,P,columns,rows))
    profiles.sort(key=lambda x:(x[0],len(x[4]),x[1]))
    reasons=Counter(); unresolved=[]
    for _,r,P,columns,rows in profiles:
        c=len(rows)
        if c==0:return {'answer':False,'certificate':'no_incidence_equations','profile':r,'allowed_dimension':len(masks),'profile_total':len(profiles)}
        if c>len(columns):reasons['more_rows_than_columns']+=1;continue
        entry=[row_entries(I,P,columns) for I in rows]
        if any(not e for e in entry):reasons['zero_row']+=1;continue
        matching=match_count(entry,len(columns))
        if matching<c:reasons['matching_deficiency']+=1;continue
        ranks=[]
        for trial in range(4):
            p=1009
            M=[[0]*len(columns) for _ in range(c)]
            for i,e in enumerate(entry):
                for j,(mask,sign) in e.items():M[i][j]=sign*value(weights,mask,trial,p)%p
            rank,pivots,det=elimination(M,p);ranks.append(rank)
            if rank==c:
                return {'answer':False,'certificate':'nonzero_specialized_maximal_minor','profile':r,'allowed_dimension':len(masks),'profile_total':len(profiles),'prime':p,'trial':trial,'row_count':c,'column_count':len(columns),'pivot_columns':[columns[j] for j in pivots],'det_mod_prime':det,'value_rule':'first8bytes SHA256(P09-referee-v1|comma-separated weights|mask|trial) mod prime'}
        unresolved.append({'profile':r,'rows':c,'columns':len(columns),'matching':matching,'ranks':ranks})
    if unresolved:return {'answer':None,'allowed_dimension':len(masks),'profile_total':len(profiles),'structural_deficiency_counts':dict(reasons),'unresolved':unresolved}
    return {'answer':True,'allowed_dimension':len(masks),'profile_total':len(profiles),'certificate':'every_profile_structurally_deficient','structural_deficiency_counts':dict(reasons)}

def main():
    start=time.time()
    out={'stabilizer':stabilizer(),'grassmannian':{},'fivefold_profiles':fivefold_distributions(),'newton':[]}
    for g in [5,6]:
        vals=[localization(g,mode) for mode in [1,2]]
        out['grassmannian'][g]={'two_exact_weight_specializations':vals,'mod1009':vals[0]%1009,'mod10007':vals[0]%10007}
    print(json.dumps({k:v for k,v in out.items() if k!='newton'}),flush=True)
    for g in range(4,11):
        polys=list(polygons(g)); results=[]
        for poly in polys:
            weights=weights_of(poly)
            row={'polygon':[(str(s),m) for s,m in poly],'weights':weights,'algebraic':decide(weights,False),'divisors':decide(weights,True)}
            results.append(row)
        counts={'g':g,'all':len(polys),'algebraic':sum(x['algebraic']['answer'] is True for x in results),'divisors':sum(x['divisors']['answer'] is True for x in results),'unresolved_algebraic':sum(x['algebraic']['answer'] is None for x in results),'unresolved_divisors':sum(x['divisors']['answer'] is None for x in results)}
        out['newton'].append({'counts':counts,'rows':results})
        OUT.write_text(json.dumps(out,indent=2)+'\n')
        print(json.dumps(counts),flush=True)
    out['elapsed_seconds']=time.time()-start
    OUT.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'saved':str(OUT),'elapsed_seconds':out['elapsed_seconds']}),flush=True)

if __name__=='__main__':main()
