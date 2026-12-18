"""Replay alongside cb26_routes.py. Prices grouped by d then increasing merge weight."""
import sys,json
from pathlib import Path
red='--red' in sys.argv
if red:sys.argv.remove('--red')
from cb26_routes import Q,bounds,solved,P,choose,logbounds,rat
def read(v):return Q(v['num'],v['den'])
prices=[[2015,57935],[57345,212663],[30231,43786,114453],[41995,69349,73407]]
if red:prices[0][-1]=58000
a={};inc=[];out=[]
for d,b in enumerate(bounds,1):
 ws=sorted(set(read(p['weight']) for p in b['pieces']))
 vals=prices[d-1]
 assert len(ws)==len(vals) and sorted(vals)==vals
 for w,v in zip(ws,vals):a[d,w]=Q(v,100000)
 inc.append(b['slots']*sum(a[d,read(p['weight'])]*logbounds(read(p['right'])/read(p['left']))[1] for p in b['pieces']))
for c in solved:
 ds=[sum(set(p)<=set(t) for t in c['high_triples']) for p in P]
 out.append(sum(w*w/a[d,w] for d in ds if (w:=choose(c['cell'],d))))
print(list(map(float,inc)),list(map(float,out)))
assert max(inc)<1 and max(out)<Q(1594,1000)**2
doc=dict(prices_over_100000=prices,incoming=list(map(rat,inc)),outgoing=list(map(rat,out)),limit=rat(Q(1594,1000)))
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc)+'\n')
assert json.loads(path.read_text())==doc
