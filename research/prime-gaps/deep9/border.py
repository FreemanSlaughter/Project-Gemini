"""Build a selective fifth stage restricted to the fourth-stage cutoff band."""
from pathlib import Path
import argparse
import subprocess
import sys

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('-o',type=Path,required=True)
args=p.parse_args()
root=args.root.resolve()
code=(root/'rank8/compile.py').read_text()
base=code[code.index('sys.path[:0]'):code.index("flags=['-DPROFILE331'")]
exec(compile(base,'rank8/compile.py','exec'))
patch('#include "stages.hpp"','#include "stages.hpp"\n#include "fifth.h"')
patch('if(!base&&!dump&&!cascade&&!slide)return 1;', 'if(!cascade)return 1;')
patch(' long entered=0,pass32=0,pass65=0;', ''' Fifth extra(262143,A,B,deep.left,blocks);
 const int maximum=(int(ceiling)*440+225)/450;
 vector<int> one(1);
 long entered=0,pass32=0,pass65=0,marked=0;''')
patch('if(d>ceiling)continue;', '''if(d>ceiling+1)continue;
        if(d>ceiling-2){
            ++marked;
            one[0]=i;
            extra.mark(tmp.data(),deep.cells,one,blk);
            if(stages.count(tmp.data())>maximum)continue;
        }''')
patch('<<" pass65 "<<pass65;', '<<" pass65 "<<pass65<<" marked "<<marked;')
subprocess.run(['g++','-std=c++17','-march=native','-O3','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',
                '-I',here,'-DPROFILE331','-DPRIMORIAL_BOUND=367','-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],
               input=src,text=True,check=True)
