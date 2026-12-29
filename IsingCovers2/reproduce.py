"""Rebuild the records in a separate directory using a system C compiler.
Python 3.11+ with assertions enabled. The C programs target GCC or Clang.
"""
import argparse
from pathlib import Path
from subprocess import run
import os
import sys
from orbits import catalog,label
from audit import audit

def main():
    if not __debug__:raise RuntimeError('Assertions are required.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true',help='also recompute every coefficient directly')
    parser.add_argument('--spin',action='store_true',help='also compare direct spin sums at unequal rational inputs')
    parser.add_argument('--cc',default=os.environ.get('CC','cc'))
    parser.add_argument('--cc-arg',action='append',default=[])
    parser.add_argument('--out',default='recomputed')
    args=parser.parse_args()
    here=Path(__file__).resolve().parent
    out=Path(args.out).resolve()
    assert here!=out
    out.mkdir(exist_ok=True,parents=True)
    keys=[label(k) for k,*_ in catalog()]
    def compile_one(name):
        target=out/(name+('.exe' if os.name=='nt' else ''))
        run([args.cc,*args.cc_arg,'-std=c11','-O3','-Wall',str(here/(name+'.c')),'-o',str(target)],check=True)
        return str(target)
    def collect(cmd,name):
        with (out/name).open('wb') as f:run(cmd,stdout=f,check=True)
        print('verified',name,flush=True)
    flow=compile_one('flow')
    sector=compile_one('sector') if args.full else None
    for j in range(4):
        for r in range(3):
            collect([flow,str(j),str(r),'0',*keys],f'flow_{j}_{r}.log')
            if sector:collect([sector,str(r),str(j),*keys],f'verify_{j}_{r}.log')
    audit(out,'--full' if sector else '--fast')
    if args.spin:
        collect([sys.executable,'-B',str(here/'spin_check.py'),compile_one('rawdump')],'spin_check.log')
if __name__=='__main__':main()
