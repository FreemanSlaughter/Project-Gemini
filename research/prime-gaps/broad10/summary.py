"""Combine identical-center comparisons, counting a pair of widths as one sample."""
from design import Path,HERE,WHEELS,WINDOWS,table
import math,sys,csv
pilot=table(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'pilot.tsv')
assert len(pilot)==132
data={(int(r['wheel']),int(r['row']),r['mode']):r for r in pilot}
for p in WHEELS:
    for i in range(1,7):
        a,b=[data[p,i,t] for t in ('fixed','scaled')]
        assert int(a['order'])+int(b['order'])==3 and int(a['width'])==15200
        assert int(b['width'])>15200
        for r in a,b:
            assert WINDOWS>=int(r['entered'])>=int(r['pass32'])>=int(r['pass65'])>=int(r['selected'])>=int(r['rejected'])
            assert 0<=int(r['m'])<=WINDOWS
            assert int(r['gap'])==int(r['y'])-int(r['x'])
def values(sample,mode):
    subset=[t for t in sample if t['mode']==mode]
    mass=math.fsum(float(t['expected']) for t in subset)
    cost=math.fsum(float(t['seconds']) for t in subset)
    return mass,cost,mass/cost
out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
out('wheel mode windows selected screens skipped expected seconds rate ratio omit_min omit_max best_wheel row m gap merit'.split())
for wheel in (*WHEELS,'all'):
    rows=[r for r in pilot if wheel=='all' or int(r['wheel'])==wheel]
    for mode in ['fixed','scaled']:
        group=[t for t in rows if t['mode']==mode]
        def ratio(sample):return values(sample,mode)[2]/values(sample,'fixed')[2]
        sensitivity=[ratio([r for r in rows if int(r['row'])!=i]) for i in range(1,7)]
        best=max(group,key=lambda r:float(r['merit']))
        out([wheel,mode,len(group)*WINDOWS,*(sum(int(t[k]) for t in group) for k in ('selected','screens','skipped')),
             *(f'{v:.11g}' for v in (*values(rows,mode),ratio(rows),min(sensitivity),max(sensitivity))),
             *(best[k] for k in ('wheel','row','m','gap','merit'))])
