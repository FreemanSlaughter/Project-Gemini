"""Reverse order on each cover and compare full scan outputs."""
import csv
import sys
from common import START,BLOCKS,BATCH,options,run,settings

a=options()
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
write('row pass order method windows entered pass32 pass65 selected screens skipped early best gap m seconds'.split())
for i,limits in settings(a).items():
    control=None
    order=('compact','paired') if i%2 else ('paired','compact')
    for rep,seq in enumerate([order,order[::-1]],1):
        for j,method in enumerate(seq,1):
            raw,log,v=run(a,method,i,START,BLOCKS,limits)
            if control is None:control=(raw,log)
            assert control==(raw,log)
            best=max(((float(r[0]),int(r[1]),int(r[5])) for r in map(str.split,raw.splitlines())),default=(0,0,0))
            write([i,rep,j,method,BATCH*BLOCKS,*v[14:19:2],v[2],v[4],v[12],v[10],*best,v[8][:-1]])
            sys.stdout.flush()
