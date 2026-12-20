from pathlib import Path
import csv,sys,math
from collections import defaultdict
def main(path):
    with path.open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
    byid=defaultdict(dict)
    for t in rows:
        tset=byid[t['trial']]
        assert t['method'] not in tset
        tset[t['method']]=t
    names=sorted(byid['0'])
    for g in byid.values():
        assert sorted(g)==names and sorted(int(u['order']) for u in g.values())==list(range(len(g)))
        for k in ('start','size','steps','sha256','hits'):assert len(set(u[k] for u in g.values()))==1
    def total(sample,name,key):return sum(float(row[name][key]) for row in sample)
    def speed(rows,name):return total(rows,'base','cpu')/total(rows,name,'cpu')
    groups=list(byid.values())
    print('method trials integers steps screens seconds billion_per_second ratio omit_min omit_max faster'.replace(' ','\t'))
    for name in names:
        speeds=[speed(groups[:i]+groups[i+1:],name) for i in range(len(groups))]
        size,steps,screens=(int(total(groups,name,k)) for k in ('size','steps','tests'))
        sec=total(groups,name,'cpu')
        print(name,len(groups),size,steps,screens,f'{sec:.6f}',f'{size*1e-9/sec:.6f}',
              *(f'{x:.6f}' for x in (speed(groups,name),min(speeds),max(speeds))),
              sum(speed([g],name)>1 for g in groups),sep='\t')
if __name__=='__main__':main(Path(sys.argv[1]))
