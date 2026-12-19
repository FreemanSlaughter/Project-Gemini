"""Build the 367# early-stop search, packed scanner or conditional model."""
import argparse
from pathlib import Path
import subprocess
import sys

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent)
    variant=parser.add_mutually_exclusive_group()
    variant.add_argument('--packed',action='store_true')
    variant.add_argument('--model',action='store_true')
    parser.add_argument('--gmp',action='store_true')
    parser.add_argument('-o',type=Path,required=True)
    args=parser.parse_args()
    root=args.root.resolve()
    engine=root/'highengine'
    sys.path[:0]=[str(root/'filter5'),str(root/'cheap6')]
    from build import generate
    source=(engine/'search.cpp').read_text()
    needle='wheel>=97 && wheel<=359'
    if source.count(needle)==1:
        source=source.replace(needle,'wheel==367')
    source=generate(source)
    flags=['-DPROFILE331','-DPRIMORIAL_BOUND=367']
    if args.gmp:
        flags.append('-DREFERENCE_GMP')
    if args.model:
        flags.extend(['-DMEASURE','-DINCLUDE24'])
    if args.packed:
        from make import add_deep
        from batch import batching
        source=batching(add_deep(source))
    cmd=['g++','-std=c++17','-O3','-march=native','-I',engine,
         '-I',root/'filter5','-I',root/'cheap6',*flags,'-x','c++','-',
         '-lgmpxx','-lgmp','-o',args.o]
    subprocess.run(cmd,input=source,text=True,check=True)

if __name__=='__main__':
    main()
