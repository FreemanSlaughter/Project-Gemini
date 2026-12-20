"""Replicate the 367# boundary rule at larger primorials. No cutoff training."""
import argparse
from pathlib import Path
import subprocess
import sys

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--wheel',type=int,required=True,choices=[379,401])
p.add_argument('--gmp',action='store_true')
p.add_argument('-o',type=Path,required=True)
args=p.parse_args()
root=args.root.resolve()
code=(root/'rank8/compile.py').read_text()
base=code[code.index('sys.path[:0]'):code.index("flags=['-DPROFILE331'")]
exec(compile(base,'rank8/compile.py','exec'))
patch('#include "stages.hpp"','#include "stages.hpp"\n#include "fifth.h"')
patch('if(!base&&!dump&&!cascade&&!slide)return 1;', 'if(!cascade&&!dump)return 1;')
patch(' long entered=0,pass32=0,pass65=0;', ''' Fifth extra(262143,A,B,deep.left,blocks);
 const int maximum=(int(ceiling)*440+225)/450;
 if(dump){
    ranker.p*=extra.ratio;
    ranker.f=1.-ranker.p;
    for(int i=1;i<=N;i++)ranker.empty[i]=ranker.empty[i-1]*ranker.f;
 }
 vector<int> one(1);
 long entered=0,pass32=0,pass65=0,marked=0;''')
patch('if(!dump&&a>c32)continue;', 'if(a>c32)continue;')
patch('if(!dump&&b>c65)continue;', 'if(b>c65)continue;')
i=src.index('        if(dump){')
j=src.index('        if(d>ceiling)continue;',i)
src=src[:i]+r'''        if(d>ceiling+1)continue;
        if(dump||d>ceiling-2){
            ++marked;
            one[0]=i;
            extra.mark(tmp.data(),deep.cells,one,blk);
            int v=stages.count(tmp.data());
            if(dump){
                auto result=ranker.score(i,sieve,xs,mid,deep,tmp.data());
                if(v!=result.first)throw runtime_error("fifth count mismatch");
                cout<<first+long(blk)*batch+i<<" "<<c<<" "<<a<<" "<<b<<" "<<d<<" "<<v<<" "<<result.second<<"\n";
                continue;
            }
            if(v>maximum)continue;
        }'''+src[j+len('        if(d>ceiling)continue;'):]
patch('<<" pass65 "<<pass65;', '<<" pass65 "<<pass65<<" marked "<<marked;')
subprocess.run(['g++','-std=c++17','-march=native','-O3','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',
                '-I',root/'deep9',*(['-DREFERENCE_GMP'] if args.gmp else []),'-DPROFILE331',f'-DPRIMORIAL_BOUND={args.wheel}','-x','c++','-','-o',args.o,
                '-lgmpxx','-lgmp'],input=src,text=True,check=True)
