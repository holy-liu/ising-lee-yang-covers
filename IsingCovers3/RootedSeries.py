"""Exact checks of the rooted series and the two leading differences.

Python standard library. An edge is (u,v,d,permutation), where d=exp(2J)
is an integer. Parallel edges are distinguished. Root=(vertex 0, sheet 0).
"""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import comb, prod
from random import Random


def inverse(p):
    t=[0]*len(p)
    for j,q in enumerate(p):
        t[q]=j
    return tuple(t)


def transports(n,edges):
    """Return None for disconnected, False for obstructed, True for a section."""
    adj=[[] for _ in range(n)]
    for u,v,d,p in edges:
        adj[u].append((v,p))
        adj[v].append((u,inverse(p)))
    at=[None]*n
    at[0]=0
    queue=[0]
    bad=False
    for u in queue:
        for v,p in adj[u]:
            if at[v] is None:
                at[v]=p[at[u]]
                queue.append(v)
            elif at[v]!=p[at[u]]:
                bad=True
    return not bad if len(queue)==n else None


def cases(n,es):
    for mask in range(1,1<<len(es)):
        edges=[e for j,e in enumerate(es) if (mask>>j)&1]
        vertices=sorted(set(v for e in edges for v in e[:2]))
        if vertices[0]!=0:
            continue
        ren={v:k for k,v in enumerate(vertices)}
        el=[(ren[u],ren[v],d,p) for u,v,d,p in edges]
        if transports(len(vertices),el) is False:
            yield len(vertices),mask,vertices,el


def split_count(n,edges,v):
    inc=[i for i,e in enumerate(edges) if v in e[:2]]
    count=0
    for choice in product((0,1),repeat=len(inc)):
        a=edges.copy()
        for idx,r in zip(inc,choice):
            if r:
                u,t,d,p=a[idx]
                a[idx]=(n if u==v else u,n if t==v else t,d,p)
        if transports(n+1,a) is not False:
            count+=1
    return count


def predicted(n,es):
    listed=sorted(cases(n,es))
    if len(listed)==0:
        return None
    g=listed[0][0]
    b=[F(1,prod(d for u,t,d,p in es if v in (u,t))) for v in range(n)]
    positive=[F(0),F(0)]
    negative=F(0)
    minimal=[]
    for j,mask,verts,edges in listed:
        if j>g+1:
            break
        weight=prod(b[v] for v in verts)*prod(d*d-1 for u,t,d,p in edges)
        positive[j-g]+=weight
        if j!=g:
            continue
        if len(edges)==g:
            minimal.append(mask)
        witness=next(m for m in minimal if mask&m==m)
        deg=[sum(v in e[:2] for e in edges) for v in range(g)]
        base=[sum(v in e[:2] and (witness>>i)&1 for i,e in enumerate(es)) for v in verts]
        assert sum((1+(v==0))*2**(k-1) for v,k in enumerate(base))==2*(g+1)
        for v,o in enumerate(verts):
            count=split_count(g,edges,v)
            bound=(2**base[v])*(1+F(deg[v]-base[v],2))
            assert count<=bound,(es,verts,v,count,bound)
            negative+=weight*b[o]*F(1+(v==0),2)*count
    assert negative<2*(g+1)*positive[0]
    return g,positive[0],positive[1]-negative


def activity(n,edges,through):
    # Normalization is the weight of the all-minority-free state.
    Z=[F(0)]*(through+1)
    N=Z.copy()
    pairs=[(1<<u,1<<v,d) for u,v,d in edges]
    for size in range(min(n,through)+1):
        for c in combinations(range(n),size):
            mask=sum(1<<j for j in c)
            q=prod(d for u,v,d in pairs if bool(u&mask)!=bool(v&mask))
            Z[size]+=F(1,q)
            if mask&1:
                N[size]+=F(1,q)
    assert Z[0]==1
    for t in range(1,through+1):
        N[t]-=sum(Z[j]*N[t-j] for j in range(1,t+1))
    return N


def lifted(es):
    m=len(es[0][-1])
    return [(u*m+j,v*m+p[j],d) for u,v,d,p in es for j in range(m)]


def check(n,es):
    p=predicted(n,es)
    m=len(es[0][-1])
    k=n+1 if p is None else p[0]+1
    G=activity(n,[e[:3] for e in es],k)
    H=activity(n*m,lifted(es),k)
    D=[u-v for u,v in zip(G,H)]
    if p is None:
        assert transports(n,es)
        assert not any(D)
        return 0
    g,a,b=p
    assert not any(D[:g]) and D[g:]==[a,b],(n,es,p,D)
    for i in (g,g+1):
        qgap=F(2,4**i)*sum(D[j]*comb(2*i,i-j) for j in range(i+1))
        assert qgap>0
    return g

def main():
    if not __debug__:
        raise RuntimeError("Assertions are needed")
    hist={}
    def run(n,es):
        g=check(n,es)
        hist[g]=hist.get(g,0)+1
    # Star of transpositions, allowing many possible splits of the root.
    for m in range(3,10):
        rows=[]
        for i in range(1,m):
            p=list(range(m))
            p[0],p[i]=p[i],p[0]
            rows.append((0,1,2+(i%2),tuple(p)))
        run(2,rows)
    # A simple cycle reached through a path.
    for n in range(3,10):
        for stem in range(n-1):
            rows=[(i,i+1,2+i%3,(0,1)) for i in range(n-1)]
            run(n,rows+[(stem,n-1,3,(1,0))])
    # Rooted covers with marked parallel edges.
    rng=Random(814921)
    for n in range(2,7):
        for m in range(2,4):
            perms=list(permutations(range(m)))
            for _ in range(40):
                e=[(rng.randrange(v),v) for v in range(1,n)]
                for _ in range(1+rng.randrange(5)):
                    e.append(tuple(rng.sample(range(n),2)))
                run(n,[(u,v,rng.randrange(2,6),rng.choice(perms)) for u,v in e])
    print("instances",sum(hist.values()))
    print("counts by minimum obstructed size (0 = one-sheeted component)",dict(sorted(hist.items())))
    print("PASS")

if __name__=='__main__':
    main()

