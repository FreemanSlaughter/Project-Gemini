"""Location-weighted count study.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
from pathlib import Path
import argparse,csv,os,subprocess,sys
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
HERE=Path(__file__).resolve().parent
def options():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=HERE.parent)
    p.add_argument('--bin',type=Path,default=HERE/'build')
    p.add_argument('--fit',action='store_true')
    p.add_argument('--controls',action='store_true')
    return p.parse_args()
def table(folder,name):
    with (folder/(name+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def output(*row):
    print(*row,sep='\t',flush=True)
def readcover(root,row):
    return list(map(int,(root/'cascade/cover/custom.13800.367').read_text().splitlines()[row-1].split()))
def norm(root,row):
    c,*res=readcover(root,row)
    alive=bytearray([1])*13800
    for q,r in zip(wheel,res,strict=True):
        alive[r::q]=bytes(len(range(r,len(alive),q)))
    assert sum(alive)==c
    return c,sum(abs(2*x+1-13800) for x,a in enumerate(alive) if a)
def run(root,path,row,m,blocks,cuts,dump=False):
    co,*later=cuts
    cmd=[path.resolve(),*map(str,[13800,row,m,blocks,co,56,'dump' if dump else 'cascade',*later])]
    p=subprocess.run(cmd,cwd=root/'cascade',check=True,text=True,capture_output=True)
    last=p.stderr.splitlines()[-1].split()[:19]
    assert int(last[0])==blocks*16384
    return p.stdout,last
def sample(a,row,m,blocks):
    lim=limits(row)
    text,log=run(a.root,a.bin/'weighted',row,m,blocks,lim,True)
    v=np.fromstring(text,dtype=float,sep=' ').reshape(-1,9)
    assert len(v)==int(log[14])
    c,total=norm(a.root,row)
    n=v[:,2:5].astype(np.int64)
    sums=v[:,6:9].astype(np.int64)
    shift=c*sums-n*total
    lhs=5*13800*c*(2*n-2*np.array(lim[1:])-1)
    return v,shift,lhs,10*13800*c
def fit(a):
    # Keep coarse cutoffs unchanged and evaluate radius weighting on later counts.
    decoded=[sample(a,i,10000001,16) for i in range(1,5)]
    headers=['gamma10','delta32','delta65','delta196','entered','pass32','pass65','selected','expected','cpu_est','rate']
    output(*headers)
    best=None
    for g in range(11):
        z=np.vstack([np.floor_divide(lhs-g*d+den-1,den) for v,d,lhs,den in decoded])
        p=np.concatenate([v[:,5] for v,d,lhs,den in decoded])
        bins=tuple(np.clip(z.T+2,0,5))
        def profile(dims,weights=1):
            arr=np.zeros((6,)*dims)
            np.add.at(arr,bins[:dims],weights)
            for j in range(dims):arr=arr.cumsum(axis=j)
            return arr[(slice(None,-1),)*dims]
        nx=profile(1)
        ny=profile(2)
        nz=profile(3)
        mass=profile(3,p)*1e-13
        cost=(511318+2.4*len(z)+4.3*nx[:,None,None]+12.4*ny[:,:,None]+126*nz)*1e-6
        rate=mass/cost
        arg=np.unravel_index(np.argmax(rate),rate.shape)
        best=max((rate[arg],g,*np.subtract(arg,2)),best or (-1.,))
        for idx in [(2,2,2),arg]:
            i,j,k=idx
            output(g,*np.subtract(idx,2),len(z),int(nx[i]),int(ny[i,j]),int(nz[idx]),f'{mass[idx]:.11g}',f'{cost[idx]:.9g}',f'{rate[idx]:.11g}')
    assert tuple(best[1:])==(4,0,1,0)
def policies(row):
    base=limits(row)
    return {'original':(0,base),'weighted':(4,(base[0],base[1],base[2]+1,base[3]))}
def selected(data,cuts,gate):
    gamma,adapted=gate
    v,d,lhs,den=data
    decisions=(lhs-gamma*d)<=den*(np.array(adapted[1:])-np.array(cuts[1:]))
    a,b,c=decisions.T
    return np.array([len(a),sum(a),sum(a&b)]),a&b&c
def pilot(a):
    # ABBA BAAB, with the labels reversed on even-numbered rows.
    output(*'row first windows pair order policy max16 max32 max65 max196 entered pass32 pass65 selected changed tests skipped stopped cpu_s merit gap multiplier expected'.split())
    for row in range(5,19):
        m,blocks=16777217,16
        data=sample(a,row,m,blocks)
        v=data[0]
        cfg=policies(row)
        estimates={name:selected(data,limits(row),config) for name,config in cfg.items()}
        ref=estimates['original'][1]
        stable={}
        for rep,flip in enumerate((False,True,True,False),1):
            order=list(cfg)
            if flip^(row%2==0):order.reverse()
            for j,name in enumerate(order,1):
                gamma,cuts=cfg[name]
                text,log=run(a.root,a.bin/name,row,m,blocks,cuts)
                counts,mask=estimates[name]
                assert np.array_equal(counts,list(map(int,log[14:19:2]))) and sum(mask)==int(log[2])
                obs=text,log[:8]+log[9:]
                assert stable.setdefault(name,obs)==obs
                best=max(((float(t[0]),int(t[1]),int(t[5])) for t in map(str.split,text.splitlines())),default=(0.,0,0))
                if best[2]:assert best[2] in set(v[mask,0])
                output(row,m,blocks*16384,rep,j,name,*cuts,*counts,sum(mask),sum(mask&~ref),log[4],log[12],log[10],log[8][:-1],*best,f'{float(v[mask,5].sum())*1e-13:.12g}')
def controls(a):
    # Vary the taper and the 65,536 cutoff separately at the held-out locations.
    output(*'g add65 entered pass32 pass65 selected added expected estimated_s rate'.split())
    population=[(r,sample(a,r,16777217,16)) for r in range(5,19)]
    for g in (0,4):
        for extra in (0,1):
            total=np.zeros(6)
            for row,data in population:
                cuts=limits(row)
                adapt=(*cuts[:2],cuts[2]+extra,cuts[3])
                cnt,mask=selected(data,cuts,(g,adapt))
                old=selected(data,cuts,(0,cuts))[1]
                total+=[*cnt,sum(mask),sum(mask&~old),float(data[0][mask,5].sum())*1e-13]
            price=(len(population)*127829.5+total[:4]@[2.4,4.3,12.4,126])*1e-6
            output(g,extra,*map(int,total[:5]),f'{total[5]:.12g}',f'{price:.9g}',f'{total[5]/price:.12g}')

if __name__=='__main__':
    a=options()
    sys.path[:0]=[str(a.root/'rank8'),str(a.root/'cascade')]
    from groups import limits
    from check import wheel
    if a.fit:fit(a)
    elif a.controls:controls(a)
    else:pilot(a)
