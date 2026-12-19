"""Adapt the 331# density model to the 359# profile."""
from pathlib import Path
import sys

source = Path(sys.argv[1] if len(sys.argv)>1 else '..') / 'wheel5'


def edit(src, replacements):
    code = (source/src).read_text()
    for old, new in replacements:
        if code.count(old)!=1:
            raise ValueError(old)
        code = code.replace(old,new)
    (Path('build')/src).write_text(code)


edit('base.h',[
    ('12000','13000'),
    ('14016','15424'),
    ('317,331','317,331,337,347,349,353,359'),
    ('q=337','q=367'),
    ('2500000000.','3000000000.'),
    ('2.7477813854449926','2.408915545815461'),
    ('.94+.58*c/1030.','1.35+.56*c/1098.'),
])
edit('optimize.cpp',[
    ('reduce(singles,48)','reduce(singles,40)'),
    ('reduce(pairs,24)','reduce(pairs,32)'),
    ('reduce(groups,1000)','reduce(groups,720)'),
    ('dx=-900;dx<=900;dx+=60','dx=-1400;dx<=1400;dx+=80'),
    ('best-59;dx<=best+59;dx++','best-70;dx<=best+70;dx+=10'),
])
