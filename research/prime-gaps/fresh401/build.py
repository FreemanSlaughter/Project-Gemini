"""Use the compact 401# engine with a score gate only at the final boundary."""
from pathlib import Path
import argparse,sys,subprocess
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('-o',type=Path,required=True)
p.add_argument('--gmp',action='store_true')
args=p.parse_args()
root=args.root.resolve()
code=(root/'compact9/compile.py').read_text()
here=root/'compact9'
exec(compile(code[code.index("code=(root/"):code.index("if args.self_test:")],'compact9/compile.py','exec'))
patch('if(!base&&!dump&&!cascade&&!slide)return 1;', 'const bool border=mode=="border"; if(!border&&!cascade&&!dump)return 1;')
patch('if(d>ceiling)continue;', '''if(!border){
            if(d>ceiling)continue;
        }else{
            if(d>ceiling+5)continue;
            if(d>ceiling-5 && ranker.score(i,sieve,xs,mid,deep,tmp.data()).second<3.15)continue;
        }''')
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=401']
if args.gmp:flags.append('-DREFERENCE_GMP')
subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',*flags,'-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],input=src,text=True,check=True)
