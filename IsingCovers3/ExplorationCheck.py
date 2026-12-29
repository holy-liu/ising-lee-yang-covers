"""Exact verification of the paired-spin exploration in MomentSums.md.

Compare the complete rational-function numerator from an adaptive exploration
against direct spin enumeration, in the variable t = w/4. Edge factors are
a = exp(2J) for agreement and one for disagreement. No floating point arithmetic.
"""
from fractions import Fraction
from functools import lru_cache
from collections import Counter
from random import Random
from itertools import combinations
from HighFieldCheck import add,shift,mult,minus,powers
from ReconnectionCheck import ratio

def enumerator(edges,weights):
    @lru_cache(None)
    def moment(S,mark=0):
        assert not mark&~S
        if not S:return (1,)
        labels=[i for i in range(len(weights)) if S>>i&1]
        lookup=[1<<i for i in labels]
        total=sum(weights[i] for i in labels)
        cuts=[((1<<u)|(1<<v),k) for u,v,k in edges if S>>u&1 and S>>v&1]
        ans=Counter()
        odd=mark.bit_count()&1
        for l in range(0,1<<len(labels),2):
            T=sum(b for i,b in enumerate(lookup) if l>>i&1)
            f=(-1)**((T&mark).bit_count())
            for edge,k in cuts:
                if not (edge&T) or (edge&T)==edge:f*=k
            j=sum(weights[i] for i in labels if T>>i&1)
            if j*2>total:
                j=total-j
                if odd:f=-f
            ans[j]+=f
        return add(*(shift(powers(total-2*j,odd),j,c) for j,c in ans.items()))
    return moment

def example(n,m,edges,weights,root=0):
    G=[(u,v,a) for u,v,a,p in edges]
    H=[]
    mates={}
    for e,(u,v,a,p) in enumerate(edges):
        for i,j in enumerate(p):
            x=m*u+i
            y=m*v+j
            mates[e,x]=(y,len(H))
            mates[e,y]=(x,len(H))
            H.append((x,y,a))
    gs=(1<<n)-1
    hs=(1<<(n*m))-1
    P=enumerator(G,weights)
    Q=enumerator(H,[v for v in weights for _ in range(m)])
    x=m*root
    direct=minus(mult(Q(hs,1<<x),P(gs)),mult(P(gs,1<<root),Q(hs)))
    denom=mult(P(gs),Q(hs))
    observed=Counter()
    def scan(s,used,cuts,success,factor):
        for e,(u,v,k) in enumerate(G):
            if e in used or (u in s)==(v in s):continue
            if v in s:u,v=v,u
            y,lift=mates[e,s[u]]
            newused=used|{e}
            newcuts=cuts|{lift}
            fail=scan(s,newused,newcuts,success,k*factor)
            active=scan({**s,v:y},newused,newcuts,success+[(s[u],y,k)],factor)
            return add(fail,active)
        S=sum(1<<i for i in s)
        T=sum(1<<i for i in s.values())
        N=sum(weights[i] for i in s)
        rest=[(s[u],s[v],k) for e,(u,v,k) in enumerate(G)
              if e not in used and u in s and v in s]
        rest+=[(u,v,k) for e,(u,v,k) in enumerate(H)
               if e not in cuts and T&((1<<u)|(1<<v))]
        dp=Counter({1<<x:1})
        for j,(i,b,k) in enumerate(success+rest):
            c,d=((k-1)**2,k*k-1) if j<len(success) else (k+1,k-1)
            tmp=Counter()
            for M,val in dp.items():
                tmp[M]+=c*val
                tmp[M^(1<<i)^(1<<b)]+=d*val
            dp=tmp
        coeff=Fraction(factor*(1<<(len(s)+1)),1<<(len(success)+len(rest)))
        outside=()
        for M,val in dp.items():
            if M&T:continue
            assert M.bit_count()%2
            observed[M.bit_count()]+=1
            outside=add(outside,shift(Q(hs^T,M),c=val))
        return shift(mult(P(gs^S),outside),N,coeff)
    expanded=scan({root:x},set(),set(),[],1)
    assert direct==expanded,(n,m,root,weights,edges,direct,expanded)
    upper=max(0,len(G)-n)
    if observed:upper=min(upper,(max(observed)-1)//2)
    gap=ratio(direct,denom,16)
    for _ in range(upper):
        for i in range(1,len(gap)):gap[i]+=gap[i-1]
    assert min(gap)>=0
    P.cache_clear()
    Q.cache_clear()
    return observed

def main():
    if not __debug__:raise RuntimeError("Enable Python assertions.")
    rng=Random(632941)
    count=0
    cardinalities=Counter()
    for n,m,pairs,repetitions in (
        (2,6,[(0,1)]*6,3),
        (3,4,[(0,1),(0,1),(1,2),(1,2),(0,2)],3),
        (4,3,list(combinations(range(4),2)),4),
        (5,2,[(0,1),(1,2),(2,0),(0,3),(3,4),(4,0)],4),
        (5,2,list(combinations(range(5),2)),2),
        (6,2,[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(2,3),(0,4)],3)):
        for i in range(repetitions):
            edges=[(u,v,rng.randrange(2,10),rng.sample(range(m),m)) for u,v in pairs]
            weights=([1]*n) if i%2==0 else [rng.randrange(3) for _ in range(n)]
            cardinalities+=example(n,m,edges,weights,i%n)
            count+=1
    print("Full polynomial numerator identities:",count)
    print("Residual spin set sizes and counts:",sorted(cardinalities.items()))
    print("Summed coefficient checks through degree 16:",count*17)
    print("PASS")
if __name__=="__main__":main()
