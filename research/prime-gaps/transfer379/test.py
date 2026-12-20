"""Compare four decisions with the same data, first in one order and then reversed."""
from common import get,run,parse
import csv,sys
import numpy as np
def policies(row):
    c,x,y,z=[int(row[key]) for key in ['max16','max32','max65','max196']]
    s,t,u=[int(row[key]) for key in ['score16','score32','score65']]
    floor=float(row['floor'])
    assert floor==2.5
    return [('base',(int(row['base']),0,0,0)),('cascade',(c,x,y,z)),('position',(s,t,u,floor)),('margin',(c,x,y,z))]
def choose(data,mode,limits):
    m,c,x,y,z,score=data
    u,v,w,q=limits
    in16=c<=u
    if mode=='base':return in16,[in16.sum(),0,0]
    in32=in16&(x<=v)
    in65=in32&(y<=w)
    if mode=='position': pred=score>=q
    elif mode=='margin':pred=(z<q-2)|((z<=q+2)&(score>=2.5))
    else:pred=z<=q
    return in65&pred,[in16.sum(),in32.sum(),in65.sum()]
def trial():
    a=parse()
    assert a.test
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('row first windows pass order rule entered pass32 pass65 chosen fresh tests skipped stopped cpu_s high gap multiplier expected'.split())
    with (a.work/'limits.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            i=int(row['row'])
            methods=policies(row)
            data=get(a,i)
            old=data[1]<=a.cuts[i]
            j=(i-1)%4
            rotate=methods[j:]+methods[:j]
            for repeat,configs in enumerate([rotate,rotate[::-1]],1):
                for k,(name,limits) in enumerate(configs,1):
                    out,log=run(a,i,name,limits)
                    hit,taken=choose(data,name,limits)
                    assert int(log[2])==hit.sum() and list(map(int,log[14:19:2]))==taken
                    best=max(((float(r[0]),int(r[1]),int(r[5])) for r in map(str.split,out.splitlines())),default=(0,0,0))
                    assert not best[2] or np.any(data[0][hit]==best[2])
                    rate=data[-1][hit].sum()*1.e-13
                    write([i,a.start,16384*a.blocks,repeat,k,name,*taken,hit.sum(),(hit&~old).sum(),log[4],log[12],log[10],log[8][:-1],*best,f'{rate:.12g}'])
                    sys.stdout.flush()
if __name__=='__main__':trial()
