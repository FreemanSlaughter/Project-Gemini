"""Would the two new gates have accepted certified production hits?"""
import csv
import sys
from math import log
from check import direct
from pilot import parse,gates,select

a=parse()
out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
out('run m gap merit depth16 depth32 depth65 depth196 score max16 max32 max65 max196 slide cascade'.split())
with (a.root/'expansion/counts.tsv').open() as f:
    cuts={r['run']:int(r['cutoff']) for r in csv.DictReader(f,delimiter='\t') if r['primorial_bound']=='367'}
with (a.root/'expansion/results.tsv').open() as f:
    for r in csv.DictReader(f,delimiter='\t'):
        if r['run'] not in cuts:continue
        cut=cuts[r['run']]
        start=int(r['first_prime'])-int(r['left_offset'])
        m=int(r['multiplier'])
        counts,score=direct(start,log(start))
        assert counts[0]==int(r['survivors'])<=cut
        policies=gates(cut)
        kept=[int(bool(select([(m,*counts,score)],g)[0])) for g in policies[1:]]
        out([r['run'],m,r['gap'],r['merit'],*counts,f'{score:.10g}',*policies[2][1:],*kept])
