"""Specialize setup for short 409# batches, keeping all compact-marking rules."""
import argparse
from pathlib import Path
import subprocess
import sys
here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=here.parent)
parser.add_argument('--exhaustive',action='store_true')
parser.add_argument('-o',type=Path,required=True)
args=parser.parse_args()
root=args.root.resolve()
args.wheel=409
compact=root/'compact9'
code=(compact/'compile.py').read_text()
payload=code[code.index("code=(root/'rank8"):code.index('if args.self_test:')].replace("here/'compact.inc'","compact/'compact.inc'")
exec(compile(payload,'compact9/compile.py','exec'))
patch('   int inv=1;', '   int inv=1,prev=0;')
patch('''   while((inv*a)%q!=1)++inv;
   for(int i=0;i<length;i++)starts[i]=(q-(long(b)+xs[i])*inv%q)%q;''',
'''   // Extended Euclidean algorithm for the inverse of A modulo q.
   int u=q,v=a;
   while(v){
       int k=u/v;
       int t=u-k*v;
       u=v; v=t;
       t=prev-k*inv;
       prev=inv; inv=t;
   }
   if(u!=1 || (long(prev)*a-1)%q) throw runtime_error("bad inverse");
   unsigned neg=prev<0 ? -prev : q-prev;
   const uint32_t slope=Deep::phase(neg,q);
   if(uint64_t(b+N)*q>=uint64_t(1)<<32) throw runtime_error("unsafe phase");
   for(int i=0;i<length;i++){
       uint32_t phase=slope*uint32_t(b+xs[i]);
       starts[i]=(uint64_t(phase)*q)>>32;
   }''')
if args.exhaustive:
    setup=src[src.index('   int inv=1,prev=0;'):src.index('   sieve.add(q,starts.data());')]
    main=(here/'check.inc').read_text().replace('// insertion point',setup)
    src=src[:src.index('int main(int argc')]+main
subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',
                '-DPROFILE331','-DPRIMORIAL_BOUND=409','-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],input=src,text=True,check=True)
