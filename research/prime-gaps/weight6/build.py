"""Build a positional ranker from the earlier screening and model sources."""
import argparse
from pathlib import Path
import sys, subprocess
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--model',action='store_true')
p.add_argument('--gmp',action='store_true')
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('-o',type=Path,required=True)
args=p.parse_args()
root=args.root.resolve()
sys.path.insert(0,str(root/'filter5'))
from build import generate
src=generate((root/'highengine/search.cpp').read_text())
def sub(old,new):
    global src
    if src.count(old)!=1:raise ValueError(old)
    src=src.replace(old,new)
sub('if(argc!=7){','if(argc!=8){')
sub('BLOCKS CUTOFF PREFIX_PAIRS','BLOCKS CUTOFF PREFIX_PAIRS MINIMUM')
sub('int main(int argc','#include "rank.hpp"\nint main(int argc')
sub('vector<Work> jobs;', '''const double minimum=atof(argv[7]);
 if(!isfinite(minimum) || minimum<0) return 1;
#ifdef MEASURE
 if(prefix>64) return 1;
#endif
 Rank ranker(N,A,B,blocks,primes,xs);
 vector<Work> jobs;''')
sub('hist[c]++; if(c>cut)continue;', '''hist[c]++; if(c>cut)continue;
     double value=minimum>0?ranker.score(i,c,sieve):0;
     if(value<minimum)continue;''')
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=359']
if args.model:
    profile=(root/'filter5/profile.hpp').read_text()
    profile=profile.replace('void add(int row','void add(int prefix,int row')
    profile=profile.replace('col.totals[t][k]+=both;', '''if(k==prefix)cout<<" "<<both;''')
    sub('#include "profile.hpp"',profile)
    flags.extend(['-DMEASURE','-DINCLUDE24'])
    sub('model.add(i,c,sieve,xs,mid);','''cout<<setprecision(12)<<first+long(blk)*batch+i<<" "<<c<<" "<<value;
     model.add(prefix,i,c,sieve,xs,mid);
     cout<<'\\n';''')
    sub('model.show();','')
if args.gmp:flags.append('-DREFERENCE_GMP')
subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',root/'highengine',
                '-I',here,*flags,'-x','c++','-','-lgmpxx','-lgmp','-o',args.o],
               input=src,text=True,check=True)
