"""Small exact examples of the two- and three-terminal-copy comparisons.
Python standard library. These calculations are independent of the proof.
"""
from fractions import Fraction as F
from math import prod
from HighFieldCheck import powers,add,shift


def stats(n,edges,bits):
    active=sum((1<<i) for i,b in enumerate(bits) if b)
    N=active.bit_count()
    cuts=[(1<<u,1<<v,d) for u,v,d in edges]
    P=()
    R=[() for i in range(n)]
    # Half the spin configurations, paired with their global flips.
    for S in range(0,1<<n,2):
        weight=prod(d for u,v,d in cuts if bool(u&S)==bool(v&S))
        r=(S&active).bit_count()
        j=min(r,N-r)
        m=N-2*j
        P=add(P,shift(powers(m,False),j,weight))
        M=shift(powers(m,True),j,weight*(1 if r<=N-r else -1))
        for x in range(n):
            R[x]=add(R[x],shift(M,c=-1 if (S>>x)&1 else 1))
    return P,R


def ratio(A,B,n=18):
    r=[]
    for i in range(n+1):
        r.append(F((A[i] if i<len(A) else 0)-sum(c*r[i-j] for j,c in enumerate(B) if j and j<=i),B[0]))
    return r


def test(l,n,core,d,model,fields,extra):
    def graph(step):
        E=core.copy()
        for j in range(l):
            row=(j,(j+step)%l)+tuple(n+d*j+a for a in range(d))
            E.extend((row[u],row[v],k) for u,v,k in model)
        return stats(n+l*d,E,fields+extra*l)
    P,X=graph(0)
    Q,Y=graph(1)
    assert min(ratio(P,Q))>=0
    inside=0
    for i in range(n+d):
        copies=[i] if i<n else [i+k*d for k in range(l)]
        if len(copies)>1:
            for a in copies:
                if any(u>v for u,v in zip(ratio(X[a],P),ratio(Y[a],Q))):
                    inside+=1
        left=ratio(add(*(X[a] for a in copies)),P)
        right=ratio(add(*(Y[a] for a in copies)),Q)
        assert all(u<=v for u,v in zip(left,right))
    return inside

def main():
    if not __debug__:raise RuntimeError("Assertions required")
    used=0
    neg=0
    for l in (2,3):
        for core,fields in (
              ([(0,l,8),(1,l,3)], [1]*(l+1)),
              ([(0,l,10)], [1]*(l+1)),
              ([(0,l,4),(l,1,2)], [1,0]+[0]*(l-2)+[1]),
              ([(1,l,9)], [0]*l+[1])):
            for d,model,extra in (
                (1,[(0,2,3),(1,2,9)],[1]),
                (2,[(0,2,3),(2,3,2),(3,1,5)],[1,1]),
                (2,[(0,2,2),(0,3,4),(1,2,7),(1,3,2),(2,3,3)],[1,0]),
                (2,[(0,2,2),(0,3,4),(1,2,7),(1,3,2),(2,3,3)],[1,1])):
                neg+=test(l,l+1,core,d,model,fields,extra)
                used+=1
    print(used,"instances through order 18")
    print("individual internal sites with a negative gap outside the assertion:",neg)
    ex0=[(0,2,8),(0,3,2),(0,3,2),(1,4,2),(1,4,2)]
    ex1=[(0,2,8),(0,3,2),(1,3,2),(1,4,2),(0,4,2)]
    P,X=stats(5,ex0,[1]*5)
    Q,Y=stats(5,ex1,[1]*5)
    gap=[(ratio(Y[a],Q)[2]-ratio(X[a],P)[2])/16 for a in (3,4)]
    assert gap[0]==F(-3,256)
    print("asymmetric example, order 2 in w:",gap)
    print("PASS")

if __name__=="__main__":
    main()

