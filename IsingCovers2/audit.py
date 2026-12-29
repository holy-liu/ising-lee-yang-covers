"""Audit both coefficient computations. Run with assertions enabled."""
from pathlib import Path
from collections import Counter
import csv
import sys
from orbits import catalog, label

def read(path, header, keys):
    lines=path.read_text(encoding="utf-8-sig").splitlines()
    assert lines[:len(header)]==header, path
    assert lines[-1]==f'total {len(keys)} failed 0', path
    rows=[line.split() for line in lines[len(header):-1]]
    assert [r[0] for r in rows]==keys, path
    return {k:tuple(map(int,vals)) for k,*vals in rows}

def audit(folder,mode):
    reps=catalog()
    keys=[label(k) for k,_,_,_ in reps]
    assert len(keys)==len(set(keys))==112
    assert sum(size for _,_,size,_ in reps)==46466
    assert Counter(g for _,g,_,_ in reps)=={'C3':13,'S3':99}
    print('Connected words and class counts verified.')
    counts=Counter()
    groups=0
    examined=set()
    total=64*3**12
    for j in range(4):
        for r in range(3):
            fp=folder/f'flow_{j}_{r}.log'
            full=folder/f'verify_{j}_{r}.log'
            f=read(fp,['class raw_positive raw_negative raw_min raw_sum calls ok'], keys)
            for k,(p,n,m,s,t,ok) in f.items():
                assert p>0 and n>=0 and p+n<=3**12 and (m<0)==(n>0)
                assert s==2**26 and t>0 and ok==1, (fp,k)
                counts['flow']+=1
                counts['recurse']+=t
                if n:
                    examined.add(k)
                    counts['with_raw_negatives']+=1
                counts['negatives_before']+=64*n
                counts['minimum_before']=min(counts['minimum_before'],m)
            if mode=='--fast':continue
            if mode=='--partial' and (not full.exists() or
               not full.read_text(encoding='utf-8-sig').strip().endswith('total 112 failed 0')):
                continue
            v=read(full,[f'Root column {j}, sheet {r}',
                'case raw_nonzero raw_negative raw_min transformed_positive transformed_negative transformed_min sum'],keys)
            groups+=1
            for k,(cnt,neg,m,pos,bad,low,s) in v.items():
                a,b,c,*_=f[k]
                assert (cnt,neg,m)==(64*(a+b),64*b,c), (j,r,k)
                assert bad==low==0 and 0<pos<=total and pos<=s<=94*2**52, (j,r,k)
                counts['matched']+=1
                counts['slots']+=total
                counts['positive']+=pos
                counts['zero']+=total-pos
                counts['negative']+=bad
    assert counts['flow']==12*112
    assert groups==12 or mode in ('--partial','--fast')
    print('Admissible sectors per instance',64,'coefficients per sector',3**12)
    print('Classes requiring more than raw positivity for some root',len(examined))
    for k,v in counts.items():print(k,v)
    print('Verified by flow for all 12 root choices, with direct expansion matched for',groups,'of 12.')
    if mode=='--full':assert counts['matched']==1344 and counts['slots']==1344*total
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run Python with assertions enabled.')
    mode=sys.argv[1] if len(sys.argv)>1 else '--full'
    assert mode in ('--full','--fast','--partial')
    audit(Path(__file__).resolve().parent,mode)
