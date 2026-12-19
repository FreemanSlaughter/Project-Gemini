"""Adapt the 331# density model and the 359# cutoff scorer to 367#."""
from pathlib import Path
import sys
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
def edit(src, replacements):
    code = (root/src).read_text()
    for old, new in replacements:
        if code.count(old)!=1:
            raise ValueError(old)
        code = code.replace(old,new)
    (Path('build')/Path(src).name).write_text(code)
edit('wheel5/base.h',[
    ('12000','13800'),
    ('14016','15424'),
    ('317,331','317,331,337,347,349,353,359,367'),
    ('q=337','q=373'),
    ('2500000000.+(i+.5)*200000000.','1.+(i+.5)*35258368.'),
    ('2.7477813854449926','2.257129244486225'),
    ('.94+.58*c/1030.','1.78+.56*c/1098.'),
])
edit('wheel5/optimize.cpp',[
    ('reduce(singles,48)','reduce(singles,60)'),
    ('reduce(pairs,24)','reduce(pairs,48)'),
    ('reduce(groups,1000)','reduce(groups,768)'),
    ('dx=-900;dx<=900;dx+=60','dx=-1400;dx<=1400;dx+=70'),
    ('best-59;dx<=best+59;dx++','best-65;dx<=best+65;dx+=5'),
])
edit('shape6/evaluate.cpp',[
    ('q=367','q=373'),
    ('3000000000.+(z+.5)*200000000.','1.+(z+.5)*35258368.'),
    ('s*screens*8.1','s*screens*7.0'),
])
