"""Combine fast prime phases and paired snapshots for full 621-bit primorial scans."""
from pathlib import Path
import argparse,subprocess,sys

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent)
p.add_argument('--trace',action='store_true')
p.add_argument('--reference',action='store_true',help='Leave the 621-bit compact scanner unchanged')
p.add_argument('-o',type=Path,required=True)
args=p.parse_args()
args.gmp=False
root=args.root.resolve()
here=root/'beyond10'

# Keep the existing wheel choice, 621-bit bounds, compact marking and Fermat screen.
base=(here/'compile.py').read_text()
exec(compile(base[base.index("code=(root/"):base.rindex("flags=['-DPROFILE331'")],'beyond10/compile.py','exec'))

if not args.reference:
    setup=(root/'opt409/phase.py').read_text()
    exec(compile(setup[setup.index("patch('   int inv=1;'"):setup.index("if args.exhaustive:")],'opt409/phase.py','exec'))
    if args.trace:
        # Check every translated phase by direct substitution into m*A + B + x.
        patch('   sieve.add(q,starts.data());','''   for(int j=0;j<length;j++){
       if(starts[j]>=q || (uint64_t(starts[j])*a+unsigned(b)+xs[j])%q!=0)
           throw runtime_error("incorrect strike row");
   }
   sieve.add(q,starts.data());''')
# Reuse the same paired-mask code and optional event logging in both trace builds.
paired=(root/'fast367/compile.py').read_text()
exec(compile(paired[paired.index('if not args.reference:'):paired.rindex("flags=['-DPROFILE331'")],'fast367/compile.py','exec'))
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=409']
subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',
                '-I',here,*flags,'-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],input=src,text=True,check=True)
