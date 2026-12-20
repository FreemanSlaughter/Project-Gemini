"""Compile an alternative vectorized strike path for the staged sieve."""
from pathlib import Path
import subprocess,argparse,sys
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--wheel',type=int,choices=(367,379,397,401,409),default=367)
p.add_argument('--self-test',action='store_true')
p.add_argument('-o',type=Path,required=True)
args=p.parse_args()
root=args.root.resolve()
code=(root/'rank8/compile.py').read_text()
exec(compile(code[code.index('sys.path[:0]'):code.index("flags=['-DPROFILE331'")],'rank8/compile.py','exec'))
start=src.index('        for(int group=begin/16;')
end=src.index('\n    }\n    bool hit(',start)
src=src[:start]+(here/'compact.inc').read_text()+src[end:]
if args.self_test:src=src[:src.index('int main(int argc')]+(here/'check.inc').read_text()
flags=['-DPROFILE331',f'-DPRIMORIAL_BOUND={args.wheel}']
subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',
                *flags,'-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],input=src,text=True,check=True)
