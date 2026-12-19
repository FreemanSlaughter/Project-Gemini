"""Extend the cover optimizer to 401# and the 569-bit search profile."""
from pathlib import Path
import sys
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent

def edit(src,replacements):
    code = (root/src).read_text()
    for old,new in replacements:
        if code.count(old)!=1:
            raise ValueError(old)
        code=code.replace(old,new)
    (Path('build')/Path(src).name).write_text(code)

edit('wheel5/base.h',[
    ('N=12000','N=15200'),
    ('W=14016','W=17024'),
    ('short y','unsigned short y'),
    ('[1201][1201]','[1501][1501]'),
    ('c<=1200','c<=1500'),
    ('c>1200','c>1500'),
    ('317,331','317,331,337,347,349,353,359,367,373,379,383,389,397,401'),
    ('q=337','q=409'),
    ('2500000000.+(i+.5)*200000000.','1.+(i+.5)*33554432.'),
    ('2.7477813854449926','2.3263478740408408'),
    ('.94+.58*c/1030.','1.96+.56*c/1098.'),
])
edit('wheel5/optimize.cpp',[
    ('reduce(singles,48)','reduce(singles,60)'),
    ('reduce(pairs,24)','reduce(pairs,48)'),
    ('reduce(groups,1000)','reduce(groups,768)'),
    ('dx=-900;dx<=900;dx+=60','dx=-1500;dx<=1500;dx+=75'),
    ('best-59;dx<=best+59;dx++','best-70;dx<=best+70;dx+=5'),
])
edit('shape6/evaluate.cpp',[
    ('q=367','q=409'),
    ('3000000000.+(z+.5)*200000000.','1.+(z+.5)*33554432.'),
    ('s*screens*8.1','s*screens*8.7'),
])
