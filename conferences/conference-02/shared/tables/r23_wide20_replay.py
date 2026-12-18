"""With pinned pruzze source folder as argument, recompute both enclosures.
Without an argument use only the stored endpoints. Run from the Paper 02 folder.
"""
from pathlib import Path
from r23_wide_verify import verify,load,rat
from r23_n3 import replay
from tempfile import TemporaryDirectory
from fractions import Fraction as F
import sys,subprocess
assert __debug__
from r23_wide_verify import window
root=Path(__file__).resolve().parent
rows=load(root/'r23_wide20.json')['rationals']
z=dict(Dlo=rows['D'],Qlo=rows['Q'])
R=rat(rows['R'])
if len(sys.argv)>1:
    with TemporaryDirectory() as folder:
        pair=Path(folder)/'p.json'
        subprocess.run([sys.executable,str(root/'r23_wide_pair20.py'),str(pair)],check=True)
        R=rat(load(pair))
        z=replay(Path(sys.argv[1]),root/'r23_wide_m3.json')
v=verify(window(root),z,R)
assert v['gate_margin']>0
for key in rows:
    if len(sys.argv)==1 or key not in ('Q','D','R','gate_margin'):
        assert v[key]==rat(rows[key])
