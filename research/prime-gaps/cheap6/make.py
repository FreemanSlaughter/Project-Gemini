"""Build a second sieve on top of the early-stopping search."""
from pathlib import Path
import sys, argparse, subprocess
here=Path(__file__).resolve().parent

def add_deep(s):
    def sub(a,b):
        nonlocal s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    sub('#include "sieve.h"','#include "sieve.h"\n#include "deep.h"')
    sub('if(argc!=7){','if(argc<7||argc>9){')
    sub('CUTOFF PREFIX_PAIRS','CUTOFF PREFIX_PAIRS [DEEP_MAX [RADIUS]]')
    sub(' vector<Work> jobs;', ''' const int deepmax=argc>7?atoi(argv[7]):262144,radius=argc>8?atoi(argv[8]):1100;
 Deep deep(A,B,N,radius,deepmax);
 vector<uint8_t> strikes;
 long skipped=0;
 vector<Work> jobs;''')
    sub('   seen+=batch;', '''   strikes.resize(jobs.size()*deep.cells);
   for(size_t i=0;i<jobs.size();i++) deep.mark(jobs[i].row,strikes.data()+i*deep.cells);
   deep.advance();
   seen+=batch;''')
    sub('         X[i]=x;', '''         if(deep.hit(strikes.data()+size_t(r)*deep.cells,x)){
           ++skipped;++w.scanned;w.side^=1;continue;
         }
         X[i]=x;''')
    sub('if(blk==0){int sum=0;', '''cerr<<" skipped "<<skipped;
    if(blk==0){int sum=0;''')
    return s
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--wheel',type=int,choices=(359,367,373,379,383,389,397,401,409),default=359)
    p.add_argument('--gmp',action='store_true')
    p.add_argument('--packed',action='store_true')
    p.add_argument('-o',default='deep359')
    args=p.parse_args()
    root=args.root
    sys.path.insert(0,str(root/'filter5'))
    from build import generate
    s=add_deep(generate((root/'highengine/search.cpp').read_text()))
    if args.packed:
        from batch import batching
        s=batching(s)
    flags=['-DPROFILE331',f'-DPRIMORIAL_BOUND={args.wheel}']
    if args.gmp:flags.append('-DREFERENCE_GMP')
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',str(root/'highengine'),'-I',str(here),*flags,
                    '-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],text=True,input=s,check=True)
