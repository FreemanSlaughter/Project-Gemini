"""Build a compact or GMP 621-bit search supporting nonconsecutive fixed primes."""
from pathlib import Path
import sys, argparse
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--beyond',type=Path)
p.add_argument('--gmp',action='store_true')
p.add_argument('-o',type=Path,required=True)
a=p.parse_args()
root=a.root.resolve()
beyond=(a.beyond or root/'beyond10').resolve()
source=(beyond/'compile.py').read_text()
import subprocess
args=a
exec(compile(source[source.index("code=(root/"):source.index("patch('constexpr int wheel=")],'beyond10/compile.py','exec'))
patch('constexpr int words=9,limit=569;', 'constexpr int words=10,limit=621;')
patch('#include "../wide8/test.h"', '#include "screen621.h"')
patch('"cover/custom."+to_string(N)+"."+to_string(wheel)','"patterns.txt"')
patch('if(p>wheel)break;', 'if(p>541)break;')
patch('r<0 || r>=p','r< -1 || r>=p')
patch('for(int j=r;j<N;j+=p)covered[j]=1;', '''if(r==-1){if(p<373)return 2;continue;}
  fixed_prime[p]=true;
  for(int j=r;j<N;j+=p)covered[j]=1;''')
patch('for(int q:primes)if(q>wheel){','for(int q:primes)if(!fixed_prime[q]){')
rank=(root/'window7/rank.hpp').read_text()
assert rank.count('if(q>wheel) continue;')==1
rank=rank.replace('if(q>wheel) continue;', 'if(!fixed_prime[q]) continue;')
patch('#include "stages.hpp"', 'static bool fixed_prime[16385]={};\n'+(root/'rank8/stages.hpp').read_text().replace('#include "rank.hpp"',rank))
patch('if(!dump&&a>c32)','if(a>c32)')
patch('if(!dump&&b>c65)','if(b>c65)')
patch('if(dump){','if(d>ceiling)continue;\n        if(dump){')
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=409']
if args.gmp:flags.append('-DREFERENCE_GMP')
subprocess.run(['g++','-O3','-std=c++17','-march=native','-I',root/'highengine','-I',beyond,*flags,'-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],input=src,text=True,check=True)
