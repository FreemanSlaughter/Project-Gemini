"""Apply both 401# count rules to earlier certified hits."""
import csv
import sys
from pathlib import Path
from common import HERE,load_rows
from measure import new_rows

def history(root):
    old=load_rows(root)
    new=new_rows()
    w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    w('run m gap merit depth16 depth32 depth65 depth196 pooled retuned'.split())
    with (root/'adapt401/retention.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            i=int(r['run'][1:])
            counts=[int(r[k]) for k in ('depth16','depth32','depth65','depth196')]
            def passes(v):
                return int(all(c<=limit for c,limit in zip(counts,v,strict=True)))
            assert int(r['pooled'])==passes(old[i][1:])
            w([r['run'],r['m'],r['gap'],r['merit'],*counts,passes(old[i][1:]),passes(new[i])])

if __name__=='__main__':history(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent)
