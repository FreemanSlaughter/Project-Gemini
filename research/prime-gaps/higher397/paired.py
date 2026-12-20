"""Compare four decisions using the same independent holdout and deep marks."""
from pathlib import Path
import csv
import math
import sys
import subprocess

exe=Path(sys.argv[1]).resolve()
first=48234497
blocks=12
def read(name):
    with Path(name+'.tsv').open() as f:return list(csv.DictReader(f,delimiter='\t'))
rows,moments,tuned=map(read,('rows','moments','limits'))
def policy(i):
    c=int(rows[i-1]['baseline'])
    def vector(key):
        return tuple(int(r[key]) for r in moments if int(r['row'])==i)
    return {'base':(c,0,0,0),'ratio':vector('ratio'),'standardized':vector('limit'),
            'tuned':tuple(map(int,list(tuned[i-1].values())[1:]))}
def run(i,mode,limits):
    a,x,y,z=limits
    cmd=[exe,*map(str,[15000,i,first,blocks,a,56,mode,x,y,z])]
    p=subprocess.run(cmd,capture_output=True,check=True,text=True)
    log=p.stderr.splitlines()[-1].split()
    assert int(log[0])==blocks*16384
    return log,[v.split() for v in p.stdout.splitlines()]

print('row','pass','order','choice','windows','entered','pass32','pass65','selected',
      'added','tests','skipped','stopped','cpu','expected','best_merit','best_gap','best_m',sep='\t')
for i in range(1,9):
    counts,lines=run(i,'dump',(625,0,0,0))
    assert len(lines)==int(counts[14])
    data=[(int(m),int(a),int(x),int(y),int(z),float(s)) for m,a,x,y,z,s in lines]
    methods=policy(i)
    order=list(methods)
    shift=(i-1)%4
    order=order[shift:]+order[:shift]
    ref={}
    for phase,keys in enumerate((order,order[::-1]),1):
        for j,choice in enumerate(keys,1):
            lim=methods[choice]
            mode='base' if choice=='base' else 'cascade'
            log,hits=run(i,mode,lim)
            if choice in ref:
                assert ref[choice]==(log[:8]+log[9:],hits)
            else:ref[choice]=(log[:8]+log[9:],hits)
            keep=data
            stage=[]
            for k,limit in enumerate(lim,1):
                if mode=='base' and k>1:break
                keep=[r for r in keep if r[k]<=limit]
                stage.append(len(keep))
            if mode=='base':stage.extend([0,0,len(keep)])
            assert stage==list(map(int,[log[14],log[16],log[18],log[2]]))
            ids={v[0] for v in keep}
            assert all(int(h[5]) in ids for h in hits)
            merit,gap,m=max(((float(h[0]),int(h[1]),int(h[5])) for h in hits),default=(0,0,0))
            added=sum(r[1]>methods['base'][0] for r in keep)
            expected=1e-13*math.fsum(v[-1] for v in keep)
            print(i,phase,j,choice,blocks*16384,*stage,added,log[4],log[12],log[10],
                  log[8][:-1],f'{expected:.12g}',merit,gap,m,sep='\t',flush=True)
