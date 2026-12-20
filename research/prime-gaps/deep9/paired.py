"""Two measured passes with reversed orders, plus a common extra-deep scorer."""
import sys,csv,math
from pathlib import Path
from profile5 import parse,prof,run,stage

policies=((0,0,0),(262143,1,440),(524287,2,417),(1966079,0,381))
def evaluate(opt,i,first,blocks):
    _,_,_,d=stage(opt,i)
    data={}
    for depth,extra,z in policies[1:]:
        records,_=prof(opt,i,first,blocks,depth)
        data[depth]={m:(c,v,s,b) for m,c,v,s,b in records}
    ultimate=data[1966079]
    assert all(set(a)==set(ultimate) for a in data.values())
    assert all(all(x[m][0]==r[0] for x in data.values()) for m,r in ultimate.items())
    order=(i-5)%4
    seq=policies[order:]+policies[:order]
    for rep,settings in enumerate((seq,seq[::-1]),1):
        for j,(depth,extra,z) in enumerate(settings):
            bound=(d*z+225)//450
            t,out=run(opt,i,first,blocks,depth,extra,bound)
            keep={m for m,r in ultimate.items() if r[0]<=d+extra and (not depth or data[depth][m][1]<=bound)}
            assert int(t[2])==len(keep)
            best=max(((float(v[0]),int(v[1]),int(v[5])) for v in map(str.split,out.splitlines())),default=(0.,0,0))
            if best[-1]:assert best[-1] in keep
            yield (i,first,blocks*16384,rep,j+1,depth,d+extra,bound,len(keep),
                   sum(ultimate[m][0]>d for m in keep),t[4],t[12],t[10],t[8][:-1],
                   t[22] if depth else '0',f'{math.fsum(ultimate[m][2] for m in keep)*1.e-13:.12g}',*best)
if __name__=='__main__':
    opt=parse()
    with (opt.dest/'paired.tsv').open('w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('row first windows pass order bound max196 max5 selected new tests skipped stopped cpu_s fifth_s mass best_merit gap multiplier'.split())
        for i in range(5,13):
            for r in evaluate(opt,i,23592961,16):
                write(r)
                f.flush()
            print('row',i,'verified',flush=True)
