"""Check repeated runs and compute paired rate comparisons using the saved CPU times."""
import sys
import csv
from pilot import HERE,METHODS,ROWS,FIRST,WINDOWS,design,schedules,limits_for
from decimal import Decimal as D

def summary():
    with (HERE/'pilot.tsv').open() as f:
        data=list(csv.DictReader(f,delimiter='\t'))
    records={(int(r['row']),r['policy'],int(r['pass'])):r for r in data}
    assert len(records)==len(data)==len(ROWS)*len(METHODS)*2
    for i,(c,*alt) in design().items():
        if i not in ROWS:continue
        for label,limits in limits_for(c,alt).items():
            pair=[records[i,label,j] for j in [1,2]]
            for seq,r in zip(schedules(i),pair):
                assert seq[int(r['order'])-1]==label and int(r['first'])==FIRST
                assert int(r['windows'])==WINDOWS and D(r['cpu_s'])>0
                assert [int(r[k]) for k in ('coarse','c32','c65','c196')]==list(limits)
                assert int(r['stopped'])<=int(r['selected'])<=int(r['entered'])
            assert [k for k in pair[0] if pair[0][k]!=pair[1][k] and k not in {'pass','order','cpu_s'}]==[]
    def evaluate(label,rows,passes):
        s=sum(D(records[i,label,1]['expected']) for i in rows)
        t=sum(D(records[i,label,j]['cpu_s']) for i in rows for j in passes)/len(passes)
        return s/t
    def ratio(label,base,rows=ROWS,passes=(1,2)):
        return evaluate(label,rows,passes)/evaluate(base,rows,passes)
    w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    keys='windows entered pass32 pass65 selected new stopped tests skipped'.split()
    w(['policy',*keys,*'cpu1 cpu2 cpu_mean expected rate ratio_base ratio_transfer ratio_base_1 ratio_base_2 low_omit1 high_omit1 merit gap row m'.split()])
    for label in METHODS:
        rows=[records[i,label,1] for i in ROWS]
        times=[sum(D(records[i,label,j]['cpu_s']) for i in ROWS) for j in [1,2]]
        mass=sum(D(r['expected']) for r in rows)
        omit=[ratio(label,'base',[j for j in ROWS if i!=j]) for i in ROWS]
        best=max(rows,key=lambda r:D(r['best_merit']))
        vals=[ratio(label,'base'),ratio(label,'transfer'),ratio(label,'base',passes=(1,)),ratio(label,'base',passes=(2,)),min(omit),max(omit)]
        w([label,*(sum(int(r[k]) for r in rows) for k in keys),
           *times,sum(times)/2,f'{mass:.11g}',f'{evaluate(label,ROWS,(1,2)):.11g}',
           *(f'{x:.7f}' for x in vals),*(best[t] for t in ('best_merit','gap','row','best_m'))])

if __name__=='__main__':summary()
