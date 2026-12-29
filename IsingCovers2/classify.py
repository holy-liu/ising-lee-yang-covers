"""Obstruction certificates for deletion of one base vertex.
The group in a surviving component must either have orbits of size <=2
or have a two-port description at a remaining vertex.
Run with assertions enabled.
"""
from collections import Counter
from itertools import permutations,product
import csv
import orbits as o
from split_test import possible

def edges(P,drop):
    return [(i,j+3,o.S[P[i][j]]) for i in range(3) for j in range(4)
            if i!=drop and j+3!=drop]
def components(P,drop):
    # Direct connected-component computation on the lifted graph.
    adj={(a,s):set() for a in range(7) if a!=drop for s in range(3)}
    for u,v,p in edges(P,drop):
        for s,t in enumerate(p):
            adj[u,s].add((v,t))
            adj[v,t].add((u,s))
    sizes=[]
    while adj:
        reached={next(iter(adj))}
        need=reached.copy()
        while need:
            x=need.pop()
            for y in adj.pop(x):
                if y not in reached:
                    need.add(y);reached.add(y)
        assert len(reached)%6==0
        sizes.append(len(reached)//6)
    return sorted(sizes)

def independent_ports(P,drop,pivot):
    # Find sections over the graph with both drop and pivot removed.
    # Then count the distinct transports to the pivot via its ports.
    arcs=[]
    for u,v,p in edges(P,drop):
        arcs.extend([(u,v,p),(v,u,tuple(p.index(i) for i in range(3)))])
    start=min(set(range(7))-{drop,pivot})
    sec={start:tuple(range(3))}
    at_root=set()
    stack=[start]
    while stack:
        v=stack.pop()
        for u,w,p in arcs:
            if u!=v:continue
            new=tuple(p[t] for t in sec[u])
            if w==pivot: at_root.add(new)
            elif w in sec:
                if sec[w]!=new:return None
            else: sec[w]=new;stack.append(w)
    assert len(sec)==5
    return sorted(at_root)

def name(i):
    return ('u','v','w','a','b','c','d')[i]
def describe(P):
    comps=[components(P,d) for d in range(7)]
    loc={d for d in range(7) if max(comps[d])==1}
    pairs={d for d in range(7) if max(comps[d])==2}
    full=[(d,x,independent_ports(P,d,x)) for d in range(7) for x in range(7) if d!=x]
    sp=[(d,x) for d,x,z in full if z and len(z)<=2]
    assert sp==possible(P)
    assert tuple(max(a) for a in comps)==o.degen(P)
    if loc: return 'trivial',name(min(loc)),'','',''
    if pairs:return 'double',name(min(pairs)),'','',''
    if sp:
        d,x=min(sp); p,q=independent_ports(P,d,x)
        return 'split',name(d),name(x),''.join(map(str,p)),''.join(map(str,q))
    return 'open','','','',''

def main():
    cases=o.catalog()
    rec=Counter()
    with open('deletions.csv','w',newline='',encoding='utf-8') as out:
        writer=csv.writer(out)
        writer.writerow(['key','group','normalized_orbit_size','method','delete','split_vertex','first_transport','second_transport'])
        for key,g,n,unused in cases:
            flags=describe(o.array(key))
            rec[g,flags[0]]+=1
            writer.writerow([o.label(key),g,n,*flags])
    print('classes checked',len(cases))
    print('trivial, double, split, remaining')
    for g in ('C3','S3'):
        print(g,*(rec[g,c] for c in ('trivial','double','split','open')))
    print('total',*(sum(rec[g,c] for g in ('C3','S3')) for c in ('trivial','double','split','open')))
    assert sum(v for (g,k),v in rec.items() if k!='open')==63

if __name__=='__main__':
    main()

