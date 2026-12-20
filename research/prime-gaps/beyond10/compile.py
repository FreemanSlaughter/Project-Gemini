"""Build one compact 621-bit prime-gap scanner. Select GAP_WHEEL at run time."""
import argparse
from pathlib import Path
import subprocess
import sys
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--gmp',action='store_true',help='Use original strike marking and GMP base-2 screening')
p.add_argument('-o',type=Path,required=True)
args=p.parse_args()
root=args.root.resolve()
code=(root/'rank8/compile.py').read_text()
exec(compile(code[code.index('sys.path[:0]'):code.index("flags=['-DPROFILE331'")],'rank8/compile.py','exec'))
if not args.gmp:
    start=src.index('        for(int group=begin/16;')
    end=src.index('\n    }\n    bool hit(',start)
    src=src[:start]+(root/'compact9/compact.inc').read_text()+src[end:]
patch('constexpr int wheel=PRIMORIAL_BOUND;','''const int wheel=[](){
    auto env=std::getenv("GAP_WHEEL");
    if(env)for(int q:{367,373,379,383,389,397,401,409,419,421,431,433,439,443})
        if(std::to_string(q)==env)return q;
    std::cerr<<"Set GAP_WHEEL to a prime from 367 through 443.\\n";
    std::exit(2);
}();''')
patch('static_assert(wheel>=97 && wheel<=409, "unsupported primorial bound");','')
patch('constexpr int words=9,limit=569;', 'constexpr int words=10,limit=621;')
patch('#include "../wide8/test.h"', '#include "screen621.h"')
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=409']
if args.gmp:flags.append('-DREFERENCE_GMP')
subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',
                '-I',here,*flags,'-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],input=src,text=True,check=True)
