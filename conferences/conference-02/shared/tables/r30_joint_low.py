"""Low-length replay on the joint vectors. Run with r30_low.py."""
import json,sys,runpy
from pathlib import Path
assert __debug__
base=Path(__file__).resolve()
low=runpy.run_path(str(base.with_name('r30_low.py')))
vectors={'4':[19,-21,4,-2],'6':[51,-59,19,-13,4,-2],'8':[62,-56,-4,2,-2,-3,2,-1]}
if __name__=='__main__':
    doc={}
    for j,d in [('4',24),('6',36),('8',44)]:
        row=low['certify'](vectors[j],d)
        doc[j]=row
        if '--red' in sys.argv:assert low['val'](row['C3']['upper'])<6,'C3 exceeds six at J=4'
    f=base.with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
    assert json.loads(f.read_text())==doc
    print('PASS')
