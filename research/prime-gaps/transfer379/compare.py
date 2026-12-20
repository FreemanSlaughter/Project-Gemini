"""Compare the accelerated and GMP builds at the two outer rows of the held-out slice."""
import csv,sys
from common import parse,run
from test import policies

a=parse()
assert a.test
a.blocks=1
with (a.work/'limits.tsv').open() as f:
    settings={int(r['row']):policies(r) for r in csv.DictReader(f,delimiter='\t')}
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
write('row start rule selected tests stopped skipped best_gap best_m'.split())
for i in (1,8):
    for name,limits in settings[i]:
        before=a.exe
        fast,x=run(a,i,name,limits)
        a.exe=(a.work/'reference').resolve()
        gmp,y=run(a,i,name,limits)
        a.exe=before
        assert fast==gmp and x[:8]+x[9:]==y[:8]+y[9:]
        top=max(((float(k[0]),int(k[1]),int(k[5])) for k in map(str.split,fast.splitlines())),default=(0.,0,0))
        write([i,a.start,name,x[2],x[4],x[10],x[12],*top[1:]])
