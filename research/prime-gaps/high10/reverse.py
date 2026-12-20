"""Recheck every retained line and counter with the trial order reversed."""
import argparse,csv,sys
from design import HERE,Path,table
from pilot import execute
p=argparse.ArgumentParser()
p.add_argument('exe',type=Path)
a=p.parse_args()
data=table(HERE/'rows.tsv')
trial=table(HERE/'pilot.tsv')
assert len(trial)==60
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
write(['row','arm','cpu'])
for t in reversed(trial):
    row=int(t['row'])
    r=data[row-1]
    out,v=execute(a.exe,HERE,r,'cascade')
    assert out==(HERE/'logs'/f'{row}.txt').read_text()
    assert [*v[14:19:2],v[2],v[10],v[4],v[12]]==[t[k] for k in 'entered pass32 pass65 selected rejected tests skipped'.split()]
    write([row,t['arm'],v[8][:-1]])
    sys.stdout.flush()
