"""Build the fifth-stage experiment using the four-stage search as its starting point."""
from pathlib import Path
import argparse
import subprocess
import sys

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--gmp',action='store_true')
p.add_argument('-o',type=Path,required=True)
args=p.parse_args()
root=args.root.resolve()
code=(root/'rank8/compile.py').read_text()
base=code[code.index('sys.path[:0]'):code.index("flags=['-DPROFILE331'")]
exec(compile(base,'rank8/compile.py','exec'))
patch('#include "stages.hpp"','#include "stages.hpp"\n#include "fifth.h"')
patch('if(argc!=11){','if(argc!=13){')
patch('MAX196_OR_SCORE','MAX196 BOUND MAX5')
patch('if(!base&&!dump&&!cascade&&!slide)return 1;', 'if(!dump&&!cascade)return 1;')
patch(' long entered=0,pass32=0,pass65=0;', ''' const int bound5=atoi(argv[11]),c5=atoi(argv[12]);
 Fifth layer(bound5,A,B,deep.left,blocks);
 Rank deep_model=ranker;
 deep_model.p*=layer.ratio;
 deep_model.f=1.-deep_model.p;
 for(int z=1;z<=N;z++)deep_model.empty[z]=deep_model.empty[z-1]*deep_model.f;
 vector<int> rows,d196;
 vector<uint8_t> pool;
 long entered=0,pass32=0,pass65=0,pass196=0;
 double spent=0;''')
patch('size_t before=jobs.size();','size_t before=jobs.size();rows.clear();d196.clear();pool.clear();')
patch('if(!dump&&a>c32)continue;', 'if(a>c32)continue;')
patch('if(!dump&&b>c65)continue;', 'if(b>c65)continue;')
i=src.index('        if(dump){')
j=src.index('     jobs.push_back(',i)
src=src[:i]+'''        if(d>ceiling)continue;
        ++pass196;
        rows.push_back(i);
        d196.push_back(d);
        pool.insert(pool.end(),tmp.begin(),tmp.begin()+deep.cells);
     }
   }
   pool.resize(pool.size()+3);
   auto started=clock();
   if(bound5)layer.mark(pool.data(),deep.cells,rows,blk);
   spent+=double(clock()-started)/CLOCKS_PER_SEC;
   for(size_t h=0;h<rows.size();h++){
     int i=rows[h];
     auto *mark=pool.data()+h*deep.cells;
     int count=d196[h];
     if(bound5){
       stages.take(sieve,i,length);
       count=stages.count(mark);
     }
     if(dump){
        auto result=deep_model.score(i,sieve,xs,mid,deep,mark);
        if(count!=result.first)throw runtime_error("count mismatch");
        int alive=0;
        for(int side=0;side<2;side++){
            int cursor=side?mid:0;
            for(int j=0;j<prefix;j++){
               int id=sieve.next(i,cursor,side?length:mid);
               if(id<0)throw runtime_error("short prefix");
               alive+=!deep.hit(mark,xs[id]);
            }
        }
        cout<<first+long(blk)*batch+i<<" "<<d196[h]<<" "<<count<<" "<<result.second<<" "<<alive<<"\\n";
        continue;
     }
     if(count>c5)continue;
     strikes.insert(strikes.end(),mark,mark+deep.cells);
'''+src[j:]
patch('<<" pass65 "<<pass65;', '<<" pass65 "<<pass65<<" pass196 "<<pass196<<" fifth "<<spent;')
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=367']
if args.gmp:flags.append('-DREFERENCE_GMP')
subprocess.run(['g++','-std=c++17','-march=native','-O3','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',
                '-I',here,*flags,'-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],input=src,text=True,check=True)
