"""Compare the polynomial with direct spin sums at unequal rational inputs.
All computations in this script use unbounded Python integers. This is a
diagnostic only. The universal sign proof uses no sampling.
"""
from itertools import product, permutations
from pathlib import Path
from math import prod, gcd
from subprocess import Popen, PIPE
import sys
from orbits import catalog, label

# X = numerator / denominator, in row-major order.
N=(1,4,2,9, 7,8,3,11, 13,7,11,5)
D=(3,5,7,11, 8,17,10,13, 17,12,15,16)
perms=list(permutations(range(3)))
assert all(0<a<b and gcd(a,b)==1 for a,b in zip(N,D))
assert len({(a,b) for a,b in zip(N,D)})==12

def weights():
    # Weight of one ordinary tensor position, after summing all
    # admissible sector images and clearing all denominators.
    w=[0]*3**12
    count=0
    for d in product(range(2),repeat=12):
        if any(sum(d[4*i:4*i+4])%2 for i in range(3)):continue
        if any(sum(d[j::4])%2==0 for j in range(4)):continue
        count+=1
        part=[1]
        for a,b,v in zip(N,D,d):
            exps=(1,3,5) if v else (4,2,0)
            # Previous edges are the lower-order ternary digits.
            part=[c*k for e in exps for c in [a**e*b**(5-e)] for k in part]
        w=[u+v for u,v in zip(w,part)]
    assert count==64
    return w

def moments(word):
    m=3 if word is not None else 1
    trans=[tuple(range(m)) for _ in range(12)]
    if m==3:
        for e,j in zip((5,6,7,9,10,11),word):trans[e]=perms[j]
    # For each star at a column lift, tabulate the 8 neighbouring
    # row-spin patterns. No high-temperature edge subsets occur here.
    loc=[]
    for j in range(4):
        vals={}
        for signs in product((-1,1),repeat=3):
            v=[prod(D[4*i+j]+s*signs[i]*N[4*i+j] for i in range(3))
               for s in (1,-1)]
            vals[signs]=((v[0]+v[1])//2,(v[0]-v[1])//2)
        loc.append((vals,[[i*m+trans[4*i+j].index(r) for i in range(3)] for r in range(m)]))
    # Each row of out contains the empty sum, the full rooted moment,
    # then the three pairs containing the root alternating with their complements.
    out=[[0]*8 for _ in range(4*m)]
    for rest in product((-1,1),repeat=3*m-1):
        spins=(1,)+rest
        z=[];v=[];agg=[]
        for table,indices in loc:
            terms=[table[tuple(spins[n] for n in index)] for index in indices]
            s=prod(t[0] for t in terms)
            z.append(s)
            v.append([b*(s//a) for a,b in terms])
            agg.append(sum(v[-1]))
        empty=prod(z)
        for j in range(4):
            other=[i for i in range(4) if i!=j]
            all_other=prod(agg[i] for i in other)
            for r in range(m):
                a=out[m*j+r]
                a[0]+=empty
                a[1]+=v[j][r]*all_other
                for ix,i in enumerate(other):
                    k,l=(u for u in other if u!=i)
                    a[2+2*ix]+=v[j][r]*agg[i]*z[k]*z[l]
                    a[3+2*ix]+=agg[k]*agg[l]*z[j]*z[i]
    d=2**(3*m-1)
    assert all(t%d==0 for row in out for t in row)
    return [[t//d for t in row] for row in out]

def polynomial(g,h):
    # Compute the gap from the original fourth cumulants, subtract
    # products of the two-point differences, and cancel one factor h0.
    def signed(a):
        return sum(a[i]*a[i+1] for i in (2,4,6))-a[1]*a[0]
    gap=signed(h)*g[0]**2-signed(g)*h[0]**2
    rem=0
    for i in (2,4,6):
        a=h[i]*g[0]-g[i]*h[0]
        b=h[i+1]*g[0]-3*g[i+1]*h[0]
        assert min(a,b)>0
        rem+=a*b
    assert gap>rem and (gap-rem)%h[0]==0
    return (gap-rem)//h[0]

def run(exe):
    rec=catalog()
    keys=[label(k) for k,*_ in rec]
    base=moments(None)
    answers={}
    for k,*_ in rec:
        answers[label(k)]=[polynomial(base[i//3],h) for i,h in enumerate(moments(k))]
    print('Spin sums ready for',len(answers),'classes.',flush=True)
    w=weights()
    print('All 64 sector weights ready.',flush=True)
    for j,r in product(range(4),range(3)):
        with Popen([str(Path(exe).resolve()),str(j),str(r),*keys],stdout=PIPE) as p:
            f=p.stdout
            for key in keys:
                assert f.readline().strip().decode()==key
                value=0
                for line in f:
                    if line.strip()==b'end':break
                    index,c=line.split()
                    value+=w[int(index)]*int(c)
                assert value==answers[key][3*j+r],(key,j,r,value,answers[key][3*j+r])
            assert not f.read() and p.wait()==0
        print('root',j,r,'exact equalities',len(keys),flush=True)
    print('All 1344 exact spin checks passed.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions are required.')
    run(sys.argv[1])
