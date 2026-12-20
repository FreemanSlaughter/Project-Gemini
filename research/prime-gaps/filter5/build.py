"""Build the early-stop search or its conditional gap model from highengine."""
import argparse
from pathlib import Path
import subprocess

here=Path(__file__).resolve().parent
def generate(source):
    def sub(old,new):
        nonlocal source
        if source.count(old)!=1:
            raise ValueError('Unexpected highengine source: '+old)
        source=source.replace(old,new)
    sub('U center[words];','U center[words]; int scanned=0;')
    sub('if(argc!=6){','if(argc!=7){')
    sub('BLOCKS CUTOFF','BLOCKS CUTOFF PREFIX_PAIRS')
    sub('const long first=atol(argv[3]);','''const long first=atol(argv[3]);
 const int prefix=atoi(argv[6]);
 if(prefix<0||prefix>N) return 1;
 long rejected=0;''')
    sub('int main(int argc', '''#ifdef MEASURE
#include "profile.hpp"
#endif
int main(int argc''')
    sub('vector<Work> jobs;', '''#ifdef MEASURE
 Profile model(N,A,B,blocks,primes);
#endif
 vector<Work> jobs;''')
    sub('jobs.push_back(', '''#ifdef MEASURE
     model.add(i,c,sieve,xs,mid);
     continue;
#endif
     jobs.push_back(''')
    sub('w.found[w.side]=X[i];','''if(w.scanned < 2*prefix) {
           ++rejected;
           rindices[i]=-1;
           continue;
         }
         w.found[w.side]=X[i];''')
    sub('     w.side^=1;\n     }','     ++w.scanned;\n       w.side^=1;\n     }')
    sub('if(blk==0){int sum=0;', '''if(prefix)cerr<<" rejected "<<rejected;
    if(blk==0){int sum=0;''')
    sub('   B+=batch*A;\n }','''   B+=batch*A;
 }
#ifdef MEASURE
 model.show();
#endif''')
    return source


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--engine',type=Path,default=here.parent/'highengine')
    p.add_argument('--wheel',type=int,choices=[97,131,137,331,359,367,373,379,383,389,397,401,409],required=True)
    p.add_argument('--model',action='store_true')
    p.add_argument('--include24',action='store_true',help='Add a third threshold to the model table')
    p.add_argument('--gmp',action='store_true')
    p.add_argument('-o',required=True)
    args=p.parse_args()
    flags=['-DPROFILE331'] if args.wheel>=331 else []
    if args.wheel not in (137,331):flags.append(f'-DPRIMORIAL_BOUND={args.wheel}')
    if args.model:flags.append('-DMEASURE')
    if args.include24:flags.append('-DINCLUDE24')
    if args.gmp:flags.append('-DREFERENCE_GMP')
    source=generate((args.engine/'search.cpp').read_text())
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',str(args.engine),'-I',str(here),*flags,
                    '-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],text=True,input=source,check=True)
