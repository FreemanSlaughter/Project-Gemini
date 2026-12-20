"""Create a sieve that only computes 64-odd windows actually requested by the search."""
from pathlib import Path
import sys,os
here=Path(__file__).resolve().parent
root=Path(os.environ.get('GAP_ROOT',here.parent))
def transform(src,cut):
    tbl=[]
    for p in range(3,cut+1,2):
        if all(p%q for q in range(3,int(p**.5)+1,2)):
            i=len(tbl)
            tbl.append(f'        r &= masks[{i}].ok[(off+masks[{i}].phase)%{p}];')
    inc=(here/'tail.hpp').read_text().replace('TAIL_CUTOFF',str(cut)).replace('        // TABLES','\n'.join(tbl))
    s=src[:src.index('struct Wheel {')]+inc+src[src.index('static inline U nearest'):]
    assert s.count('filter.latest(head[j],limit[j])')==1
    return s.replace('filter.latest(head[j],limit[j])','filter.latest(head[j],limit[j],j)')
if __name__=='__main__':
    print(transform((root/'speed11/sparse.cpp').read_text(),int(sys.argv[1])))
