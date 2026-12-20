"""Extend the 621-bit prime screen to 725 bits for full wheels from 449# to 509#."""
from pathlib import Path
import sys,argparse,subprocess
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--out',type=Path,default=here/'build')
args=p.parse_args()
root=args.root.resolve()
build=args.out.resolve()
build.mkdir(exist_ok=True,parents=True)
old=root/'beyond10'
def transform(file,edits):
    s=(old/file).read_text()
    for x,y in edits:
        if x not in s:raise ValueError(x)
        s=s.replace(x,y)
    return s
header=transform('screen621.h',[
    ('621','725'),('ten 64-bit','twelve 64-bit'),('L=12','L=14'),('twelve low','fourteen low'),
    ('unroll 12','unroll 14'),('unroll 11','unroll 13'),('unroll 10','unroll 12'),
    ('[10]','[12]'),('70,60,50,40,30,20,10,0','84,72,60,48,36,24,12,0'),
    ('i<10','i<12'),('j<10','j<12'),('2^612','2^716'),('e[9]','e[11]'),
    ('624','728'),('j=9','j=11'),('j==9','j==11'),(',36)',',12)'),('?36:64','?12:64'),(',28)',',52)')])
(build/'screen725.h').write_text(header)
check=transform('validate.cpp',[
    ('621','725'),('[10]','[12]'),('(),10,-1','(),12,-1'),
    ('power(612)','power(716)'),('power(611)','power(715)'),('power(576)','power(704)'),
    ('power(520)','power(624)'),('block%19','block%22'),('block<1388','block<1492'),
    ('%620','%724'),('560+rng()%62','660+rng()%66')])
(build/'validate.cpp').write_text(check)
subprocess.run(['g++','-O3','-march=native','-std=c++17',build/'validate.cpp','-o',build/'validate','-lgmpxx','-lgmp'],check=True)
subprocess.run([build/'validate'],check=True)
compiler=transform('compile.py',[
    ('621','725'),('words=10','words=12'),('367,373,379,383,389,397,401,409,419,421,431,433,439,443','449,457,461,463,467,479,487,491,499,503,509'),
    ('367 through 443','449 through 509')])
(build/'compile.py').write_text(compiler)
for name,flags in [('scan',[]),('gmp',['--gmp'])]:
    subprocess.run([sys.executable,build/'compile.py','--root',root,'-o',build/name,*flags],check=True)
