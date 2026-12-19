"""Build packed screening with a conditional probability cutoff."""
import argparse
import subprocess
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=here.parent)
parser.add_argument('--gmp',action='store_true')
parser.add_argument('-o',type=Path,default=Path('search'))
args=parser.parse_args()
root=args.root.resolve()
sys.path[:0]=[str(root/'filter5'),str(root/'cheap6')]
from build import generate
from make import add_deep
from batch import batching
src=batching(add_deep(generate((root/'highengine/search.cpp').read_text())))
def patch(a,b):
    global src
    if src.count(a)!=1:raise ValueError(a)
    src=src.replace(a,b)
patch('int main(int argc','#include "rank.hpp"\nint main(int argc')
patch('if(argc<7||argc>9){','if(argc!=9){')
patch('[DEEP_MAX [RADIUS]]','DEEP_MAX THRESHOLD')
patch('const int deepmax=argc>7?atoi(argv[7]):262144,radius=argc>8?atoi(argv[8]):1100;', '''const int depth=atoi(argv[7]);
 const double threshold=atof(argv[8]);
 if(depth<16384||depth>262144||!isfinite(threshold))return 1;
 const bool extended=depth>16384;
 const int deepmax=extended?depth:196607,radius=extended?N/2:600;''')
patch('vector<uint8_t> strikes,snapshots;', '''vector<uint8_t> strikes,snapshots,tmp(deep.cells);
 Rank coarse(N,A,B,blocks,prefix,primes,deep,false),fine(N,A,B,blocks,prefix,primes,deep,extended);
 long shortlist=0;
 cout<<setprecision(15);
 cerr<<"goal "<<fine.goal<<" coarse "<<setprecision(15)<<coarse.p<<" fine "<<fine.p<<setprecision(6)<<endl;''')
patch('jobs.push_back(', '''++shortlist;
     if(extended)deep.mark(i,tmp.data());
     if(threshold!=0){
        auto current=fine.score(i,sieve,xs,mid,deep,extended?tmp.data():nullptr);
        if(threshold<0){
            auto original=coarse.score(i,sieve,xs,mid,deep,nullptr);
            if(original.first!=c)throw runtime_error("count mismatch");
            cout<<first+long(blk)*batch+i<<" "<<c<<" "<<current.first<<" "
                <<original.second<<" "<<current.second<<"\\n";
            continue;
        }
        if(current.second<threshold)continue;
     }
     if(!extended)deep.mark(i,tmp.data());
     strikes.insert(strikes.end(),tmp.begin(),tmp.end());
     jobs.push_back(''')
patch('     deep.mark(index,strikes.data()+i*deep.cells);','')
patch('   jobs.clear();','   jobs.clear();strikes.clear();')
patch('cerr<<" skipped "<<skipped;', 'cerr<<" skipped "<<skipped<<" shortlist "<<shortlist;')
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=359']
if args.gmp:flags.append('-DREFERENCE_GMP')
subprocess.run(['g++','-O3','-march=native','-std=c++17','-I',root/'highengine','-I',root/'cheap6',
                '-I',here,*flags,'-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],text=True,input=src,check=True)
