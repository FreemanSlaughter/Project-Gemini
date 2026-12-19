"""Adapt shape6 scoring range and per-screen cost for packed 359#."""
from pathlib import Path
import sys
src = (Path(sys.argv[1])/'shape6'/'evaluate.cpp').read_text()
for a,b in [('3000000000.+(z+.5)*200000000.','1000000.+(z+.5)*150000000.'),
            ('screens*8.1','screens*7.0')]:
    assert src.count(a)==1
    src = src.replace(a,b)
Path('build/eval.cpp').write_text(src)
