"""Build the staged search. Pass --gmp to replace all vector screens."""
import argparse
import subprocess
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--wheel',type=int,choices=(367,373,379,383,389,397,401,409),default=367)
parser.add_argument('--root',type=Path,default=here.parent)
parser.add_argument('--gmp',action='store_true')
parser.add_argument('--prefix-counts',action='store_true',help='In dump mode append prefix survivors after deep sieving')
parser.add_argument('-o',type=Path,default=Path('search'))
a=parser.parse_args()
root=a.root.resolve()
sys.path[:0]=[str(root/'filter5'),str(root/'cheap6')]
from build import generate
from make import add_deep
from batch import batching
src=batching(add_deep(generate((root/'highengine/search.cpp').read_text())))
def patch(x,y):
    global src
    if src.count(x)!=1: raise ValueError(x)
    src=src.replace(x,y)
patch('#include "deep.h"',(root/'cheap6/deep.h').read_text().replace('#pragma once',''))
patch('void mark(int row,uint8_t* strike) const {','void mark(int row,uint8_t* strike,int begin,int end) const {')
patch('std::memset(strike,0,cells);','if(!begin)std::memset(strike,0,cells);')
patch('for(const auto &v:packs){','''for(int group=begin/16;group*16<end;group++){
            const auto &v=packs[group];''')
patch('if(mask){','''if(group==begin/16) mask&=65535u<<(begin%16);
            if(group==end/16) mask&=(1u<<(end%16))-1;
            if(mask){''')
patch('int main(int argc','#include "stages.hpp"\nint main(int argc')
patch('if(argc<7||argc>9){','if(argc!=11){')
patch('[DEEP_MAX [RADIUS]]','MODE MAX32 MAX65 MAX196_OR_SCORE')
patch('const int deepmax=argc>7?atoi(argv[7]):262144,radius=argc>8?atoi(argv[8]):1100;', '''const string mode=argv[7];
 const bool base=mode=="base",dump=mode=="dump",cascade=mode=="cascade",slide=mode=="slide";
 if(!base&&!dump&&!cascade&&!slide)return 1;
 const int c32=atoi(argv[8]),c65=atoi(argv[9]);
 const double ceiling=atof(argv[10]);
 if(!isfinite(ceiling)||prefix!=56||N<4000||N>32768||N%2)return 1;
 const int deepmax=196607,radius=base?600:N/2;''')
patch('vector<uint8_t> strikes,snapshots;', '''vector<uint8_t> strikes,snapshots,tmp(deep.cells+3);
 Rank ranker(N,A,B,blocks,prefix,primes,deep,true);
 Stages stages(deep,base?vector<int>{}:xs);
 long entered=0,pass32=0,pass65=0;
 cout<<setprecision(15);''')
patch('jobs.push_back(', r'''++entered;
     if(base||slide){
        deep.mark(i,tmp.data(),0,stages.splits[3]);
        if(slide&&ranker.score(i,sieve,xs,mid,deep,tmp.data()).second<ceiling)continue;
     }else{
        stages.take(sieve,i,length);
        deep.mark(i,tmp.data(),0,stages.splits[1]);
        int a=stages.count(tmp.data());
        if(!dump&&a>c32)continue;
        ++pass32;
        deep.mark(i,tmp.data(),stages.splits[1],stages.splits[2]);
        int b=stages.count(tmp.data());
        if(!dump&&b>c65)continue;
        ++pass65;
        deep.mark(i,tmp.data(),stages.splits[2],stages.splits[3]);
        int d=stages.count(tmp.data());
        if(dump){
            auto result=ranker.score(i,sieve,xs,mid,deep,tmp.data());
            if(d!=result.first)throw runtime_error("deep count mismatch");
            cout<<first+long(blk)*batch+i<<" "<<c<<" "<<a<<" "<<b<<" "<<d<<" "<<result.second;
#ifdef PREFIX_COUNTS
            int left_after=0;
            for(int side=0;side<2;side++){
                int cursor=side?mid:0;
                for(int j=0;j<prefix;j++){
                    int id=sieve.next(i,cursor,side?length:mid);
                    if(id<0)throw runtime_error("short prefix");
                    left_after+=!deep.hit(tmp.data(),xs[id]);
                }
            }
            cout<<" "<<left_after;
#endif
            cout<<"\n";
            continue;
        }
        if(d>ceiling)continue;
     }
     strikes.insert(strikes.end(),tmp.begin(),tmp.begin()+deep.cells);
     jobs.push_back(''')
patch('     deep.mark(index,strikes.data()+i*deep.cells);','')
patch('   jobs.clear();','   jobs.clear();strikes.clear();')
patch('cerr<<" skipped "<<skipped;', 'cerr<<" skipped "<<skipped<<" entered "<<entered<<" pass32 "<<pass32<<" pass65 "<<pass65;')
flags=['-DPROFILE331',f'-DPRIMORIAL_BOUND={a.wheel}']
if a.prefix_counts:flags.append('-DPREFIX_COUNTS')
if a.gmp:flags.append('-DREFERENCE_GMP')
subprocess.run(['g++','-O3','-march=native','-std=c++17','-I',root/'highengine','-I',root/'window7',
                '-I',root/'rank8',*flags,'-x','c++','-','-o',a.o,'-lgmpxx','-lgmp'],text=True,input=src,check=True)
