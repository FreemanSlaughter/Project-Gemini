"""Specialize the 331# search for 359# at 517 bits."""
from pathlib import Path
import sys
p=Path(sys.argv[1] if len(sys.argv)>1 else '../covers331')
def prepare(name,replacements):
    text=(p/name).read_text()
    for old,new in replacements:
        assert old in text,old
        text=text.replace(old,new)
    Path('generated',name).write_text(text)
bounds=[('2500000000.','3000000000.'),('6000000000.','12000000000.'),('q=337','q=367'),('custom.13900.331','custom.15200.359')]
prepare('optimize.cpp',bounds[:-1]+[('13900','15200'),('14016','15424'),('317,331','317,331,337,347,349,353,359'),('1201','1301'),('c<=1200','c<=1300'),('c>1200','c>1300'),('12000000000.', '13000000000.')])
prepare('align.cpp',[('0.18','0.06')])
prepare('evaluate.cpp',bounds)
prepare('cutoffs.py',[('range(337','range(367'),('13900','15200'),('.331','.359'),('from selectrows import ps,Path','from pathlib import Path\nps=[i for i in range(2,360) if all(i%d for d in range(2,isqrt(i)+1))]')])
