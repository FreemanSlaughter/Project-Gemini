"""Collect counts, prices, held-out scans and a common conditional score."""
from pathlib import Path
from design import here,table,WIDTH,BLOCKS,BATCH,N
import argparse
import subprocess
import sys
import csv
import random
import itertools
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np

def options():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['prices','tune','scan'])
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--build',type=Path,default=here/'build')
    p.add_argument('--folder',type=Path,default=here)
    return p.parse_args()

def run(path,exe,i,mode,cuts):
    args=[exe.resolve(),*map(str,[WIDTH,i,1,BLOCKS,cuts[0],56,mode,*cuts[1:]])]
    r=subprocess.run(args,cwd=path,check=True,text=True,capture_output=True)
    log=r.stderr.splitlines()[-1].split()
    assert int(log[0])==N
    return r.stdout,log

def base(r):return np.array([int(r[k]) for k in ('cut16','cut32','cut65','cut196')])
def stamp(log):return tuple(int(log[j]) for j in (14,16,18,2))
def pool(path,exe,i,cap):
    raw,log=run(path,exe,i,'dump',[cap,0,0,0])
    z=np.fromstring(raw,sep=' ').reshape(-1,6)
    assert len(z)==int(log[14])==int(log[16])==int(log[18])
    return z

write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow

def prices(a):
    case=a.root/'lift9'
    rows=table(case/'rows.tsv')
    write('row pass order config entered pass32 pass65 selected screens cpu'.split())
    for i in [2,35,65,116]:
        c=base(rows[i-1])
        upper=c[0]+19
        configs=[[0,0,0,0],[upper,-1,-1,-1],[upper,999,-1,-1],[upper,999,999,-1],c]
        for rep,order in enumerate((range(5),reversed(range(5))),1):
            for j,idx in enumerate(order,1):
                raw,log=run(case,a.build/'phase',i,'cascade',configs[idx])
                write([i,rep,j,idx,*stamp(log),log[4],log[8][:-1]])
                sys.stdout.flush()

def costs():
    rows=table(here/'prices.tsv')
    x=np.array([[N,*[int(r[k]) for k in ('entered','pass32','pass65','selected')]] for r in rows])
    y=np.array([float(r['cpu'])*1e6 for r in rows])
    cost=np.linalg.lstsq(x,y,rcond=None)[0]
    assert min(cost)>0
    return cost

def tune(a):
    case=a.root/'lift9'
    rows=[r for r in table(case/'rows.tsv') if 'anchor' in r['choice']][:16]
    coeff=costs()
    low=np.array([-2,-4,-4,-6])
    high=np.array([8,10,10,5])
    dim=high-low+1
    data=[]
    for r in rows:
        c=base(r)
        z=pool(case,a.build/'phase',r['row'],int(c[0]+high[0]))
        z[:,1:5]-=c
        data.append(z)
    data=np.vstack(data)
    idx=tuple(np.clip(data[:,1:5].astype(int)-low,0,dim).T)
    def cdf(n,weights=1):
        hist=np.zeros(tuple(dim[:n]+1))
        np.add.at(hist,idx[:n],weights)
        for j in range(n):hist=hist.cumsum(axis=j)
        return hist[(slice(None,-1),)*n].reshape(tuple(dim[:n])+(1,)*(4-n))
    first,second,third,kept=[cdf(n) for n in range(1,5)]
    mass=cdf(4,data[:,5])*1e-13
    fixed=coeff[0]*len(rows)*N
    strikes=first*coeff[1]+second*coeff[2]+third*coeff[3]
    cost=kept*coeff[4]
    def speed(deep,test):
        return mass*1e6/(fixed+deep*strikes+test*cost)
    worst=np.ones(mass.shape)
    choices=[]
    for deep in (.8,1.,1.2):
        for test in (.8,1.,1.2):
            v=speed(deep,test)
            worst=np.minimum(worst,v/v.max())
            choices.append((deep,test,np.unravel_index(np.argmax(v),v.shape)))
    best=np.unravel_index(np.argmax(worst),worst.shape)
    write('model deep test delta16 delta32 delta65 delta196 count expected rate worst_fraction'.split())
    def record(name,deep,test,j):
        write([name,deep,test,*(low+j),int(kept[j]),f'{mass[j]:.10g}',f'{speed(deep,test)[j]:.10g}',f'{worst[j]:.8f}'])
    for deep,test,j in choices:record('best',deep,test,j)
    record('lift9',1.,1.,tuple(-low))
    record('boost9',1.,1.,tuple([4,3,3,-2]-low))
    record('robust',1.,1.,best)

def adjustments():
    best=table(here/'fit.tsv')[-1]
    return np.array([int(best[k]) for k in ('delta16','delta32','delta65','delta196')])

def alternatives(r):
    c=base(r)
    return {'compact':c,'phase':c,'transfer':c+[4,3,3,-2],'fit':c+adjustments()}

def timing(a):
    rows=table(a.folder/'rows.tsv')
    rng=random.Random(40915200)
    rng.shuffle(rows)
    write('row order method cut16 cut32 cut65 cut196 entered pass32 pass65 selected early tests skipped mass cpu merit gap m x y extras'.split())
    for ix,r in enumerate(rows):
        i=r['row']
        cases=alternatives(r)
        info=pool(a.folder,a.build/'phase',i,max(t[0] for t in cases.values()))
        order=list(itertools.permutations(cases))[ix%24]
        ref={}
        for k,name in enumerate(order,1):
            c=cases[name]
            raw,log=run(a.folder,a.build/('new' if name=='compact' else 'phase'),i,'cascade',c)
            z=info
            counts=[]
            for j,limit in enumerate(c,1):
                z=z[z[:,j]<=limit]
                counts.append(len(z))
            assert tuple(counts)==stamp(log)
            signature=raw,log[:8]+log[9:]
            assert ref.setdefault(tuple(c),signature)==signature
            keep=set(z[:,0].astype(int))
            hits=[]
            for v in map(str.split,raw.splitlines()):
                merit=float(v[0])
                g,p,q,row,m,x,y=map(int,v[1:])
                assert g==q-p==y-x and row==int(i) and m in keep
                hits.append((merit,g,m,x,y))
            hits.sort(reverse=True)
            best=hits[0] if hits else (0.,0,0,0,0)
            assert abs(best[0]-float(log[6]))<.000051
            extra=','.join('/'.join(map(str,t)) for t in hits[1:] if t[0]>=24) or '-'
            write([i,k,name,*c,*counts,log[10],log[4],log[12],f'{z[:,5].sum()*1e-13:.12g}',log[8][:-1],*best,extra])
            sys.stdout.flush()

if __name__=='__main__':
    a=options()
    {'prices':prices,'tune':tune,'scan':timing}[a.mode](a)
