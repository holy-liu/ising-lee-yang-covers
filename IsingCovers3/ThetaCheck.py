"""Independent exact checks of the rooted theorem in Theta.md.
Enumerate the spins on the poles. Sum all other spins separately in each
path. Encode the minority-activity polynomial as a large integer without
carries, then convert to w/4 and perform exact formal series division.
"""
from itertools import product
from math import prod
from random import Random
from HighFieldCheck import add, shift, mult, minus, powers


def kernel(bits, bonds, width):
    def entry(s, t):
        total=0
        neg=[0]*len(bits)
        for x in product(range(2),repeat=len(bits)):
            a=(s,)+x+(t,)
            weight=prod(r for i,r in enumerate(bonds) if a[i]==a[i+1])
            w=weight << (width*sum(b*y for b,y in zip(bits,x)))
            total+=w
            for j,y in enumerate(x):
                if y:neg[j]+=w
        return total,neg
    return {(s,t):entry(s,t) for s,t in product(range(2),repeat=2)}


def evaluate(poles,paths,fields,perm):
    m=len(perm[0])
    n=len(fields)
    degree=sum(fields)*m
    # Sum of all coefficients <= 2^(n*m) times the product of all bonds.
    width=1+m*(n+sum(r.bit_length() for a,b,bonds in paths for r in bonds))
    todo=[]
    i=poles
    for (a,b,bonds),transport in zip(paths,perm):
        count=len(bonds)-1
        values=kernel(fields[i:i+count],bonds,width)
        for j,k in enumerate(transport):
            todo.append((m*a+j,m*b+k,values,m*i+j))
        i+=count
    assert i==n
    Z=0
    spin=[0]*(n*m)
    for s in product(range(2),repeat=poles*m):
        wt=1 << (width*sum(x*fields[i//m] for i,x in enumerate(s)))
        parts=[(values[s[a],s[b]],start) for a,b,values,start in todo]
        total=wt*prod(pair[0] for pair,start in parts)
        Z+=total
        for i,x in enumerate(s):
            if x:spin[i]+=total
        for (den,neg),start in parts:
            if neg:
                outer=total//den
                for j,x in enumerate(neg):spin[start+j*m]+=outer*x

    mask=(1<<width)-1
    def expand(b):
        assert not b>>(width*(degree+1))
        return [(b>>(width*j))&mask for j in range(degree+1)]
    coeff=expand(Z)
    assert coeff==coeff[::-1]
    P=add(*(shift(powers(degree-2*j,False),j,
                  weight if 2*j<degree else weight//2)
            for j,weight in enumerate(coeff) if 2*j<=degree))
    def numerator(negative):
        c=[x-2*y for x,y in zip(coeff,expand(negative))]
        assert all(a==-b for a,b in zip(c,c[::-1]))
        return add(*(shift(powers(degree-2*j,True),j,w)
                     for j,w in enumerate(c) if 2*j<degree))
    return P,[numerator(t) for t in spin]


def test(poles,paths,fields,perm,order):
    m=len(perm[0])
    Q,Y=evaluate(poles,paths,fields,perm)
    P,X=evaluate(poles,paths,fields,[[0] for i in paths])
    den=mult(Q,P)
    assert den[0]>0
    scale=[den[0]**i for i in range(order+1)]
    active=0
    for i,y in enumerate(Y):
        num=minus(mult(y,P),mult(X[i//m],Q))
        # r[k] = [s^k](num/den) times den[0]^(k+1).
        r=[]
        for k in range(order+1):
            t=(num[k] if k<len(num) else 0)*scale[k]
            for j in range(1,min(k+1,len(den))):
                t-=den[j]*r[k-j]*scale[j-1]
            assert t>=0,(i,k,paths,fields,perm)
            r.append(t)
        active+=int(any(r))
    return len(Y),active


def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    rng=Random(741193)
    count=0
    for name,poles,ends in [
        ("theta",2,[(0,1),(0,1),(0,1)]),
        ("figure-eight",1,[(0,0),(0,0)]),
        ("barbell",2,[(0,0),(0,1),(1,1)])]:
        tested=active=0
        for i in range(18):
            m=2+i%3
            paths=[]
            perm=[]
            for j,(u,v) in enumerate(ends):
                size=rng.randint(1+(u==v),5) if i%4 else 4
                paths.append((u,v,[rng.randint(2,12) for k in range(size)]))
                if i%3==1:
                    perm.append([(k+j+int(u==v))%m for k in range(m)])
                else:perm.append(rng.sample(range(m),m))
            n=poles+sum(len(b)-1 for u,v,b in paths)
            fields=[1]*n if i%2==0 else [rng.randrange(4) for _ in range(n)]
            allsites,moved=test(poles,paths,fields,perm,24)
            tested+=allsites
            active+=moved
            count+=1
        print(name, "roots",tested,"with a positive coefficient",active)
    print("Covers",count,"orders 0 to 24, all gaps nonnegative")
    print("PASS")
if __name__=="__main__":main()
