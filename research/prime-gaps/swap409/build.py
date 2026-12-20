"""Build the 419# two-omission sweep, including the 401# control."""
from pathlib import Path
import argparse
import subprocess
import sys

here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=here.parent)
parser.add_argument('--gmp',action='store_true')
parser.add_argument('-o',required=True,type=Path)
args=parser.parse_args()
root=args.root.resolve()
code=(root/'rank8/compile.py').read_text()
exec(compile(code[code.index('sys.path[:0]'):code.index("flags=['-DPROFILE331'")],'rank8/compile.py','exec'))
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=419']
if args.gmp:
    flags.append('-DREFERENCE_GMP')
else:
    start=src.index('        for(int group=begin/16;')
    end=src.index('\n    }\n    bool hit(',start)
    src=src[:start]+(root/'compact9/compact.inc').read_text()+src[end:]

# Two of the eight largest primes are variable, including 409 and 419 in the control.
patch('wheel<=409','wheel<=419')
patch('"cover/custom."+to_string(N)+"."+to_string(wheel)','"patterns.txt"')
patch('mpz_class A=1,B=0;', '''if(!(data>>q1>>q2) || q1>=q2 || q1<373 || q2>419 ||
    !binary_search(primes.begin(),primes.end(),q1) || !binary_search(primes.begin(),primes.end(),q2))return 2;
 mpz_class A=1,B=0;''')
patch('for(int j=r;j<N;j+=p)covered[j]=1;','''if(variable(p))continue;
  for(int j=r;j<N;j+=p)covered[j]=1;''')
patch('for(int q:primes)if(q>wheel){','for(int q:primes)if(variable(q)){')
rank=(root/'window7/rank.hpp').read_text()
assert rank.count('if(q>wheel) continue;')==1
rank=rank.replace('if(q>wheel) continue;','if(variable(q)) continue;')
stages=(root/'rank8/stages.hpp').read_text().replace('#include "rank.hpp"',rank)
patch('#include "stages.hpp"', '''static int q1,q2;
inline bool variable(int p){return p>wheel || p==q1 || p==q2;}
'''+stages)
# Only generate scores on selected windows in the diagnostic pass.
patch('if(!dump&&a>c32)','if(a>c32)')
patch('if(!dump&&b>c65)','if(b>c65)')
patch('if(dump){','if(d>ceiling)continue;\n        if(dump){')
subprocess.run(['g++','-O3','-march=native','-std=c++17','-I',root/'highengine',*flags,
                '-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],text=True,input=src,check=True)
