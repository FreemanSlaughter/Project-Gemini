"""Check all reports and certify the best pair for every wheel and every hit above 24."""
from decimal import Decimal as D
from design import *
from pilot import compare
import os
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root',type=Path,default=HERE.parent)
parser.add_argument('--build',type=Path,default=HERE/'build')
parser.add_argument('--generate',action='store_true')
parser.add_argument('--blocks',action='store_true')
opt=parser.parse_args()
root=opt.root.resolve()
sys.path.insert(0,str(root/'pursuit'))
from review import catalogue,expand,cover,cutoff
v=root/'verify'
proofs=HERE/'proofs'
if opt.generate:proofs.mkdir(exist_ok=True)
cat=catalogue()
def key(row):return (int(row['wheel']),int(row['row']),row['mode'])
plans={key(r):r for r in table(HERE/'rows.tsv')}
runs={key(r):r for r in table(HERE/'pilot.tsv')}
assert plans.keys()==runs.keys() and len(runs)==132
pairs={}
bywheel={p:set() for p in WHEELS}
needed=set()
for (p,i,mode),row in sorted(runs.items()):
    cfg=plans[p,i,mode]
    n=int(cfg['width'])
    a,b=cover(p,n,i,HERE)
    data=(HERE/'logs'/f'{p}-{i}-{mode}.txt').read_text().splitlines()
    top=(D(0),0,0,0,0)
    for line in data:
        val,j,lo,hi,k,m,x,y=line.split()
        g,lo,hi,k,m,x,y=map(int,(j,lo,hi,k,m,x,y))
        origin=a*m+b
        merit=D(g)/D(lo).ln()
        assert 1<=m<=WINDOWS and k==i and origin+x==lo and origin+y==hi
        assert x<n//2<=y and 0<hi-lo==g and abs(merit-D(val))<D('1e-9')
        top=max(top,(merit,m,g,x,y))
        old=expand(cat[g])
        info=(merit,lo,hi,g,p,i,m,old)
        bywheel[p].add(info)
        pairs.setdefault(lo,[]).append((cfg,info))
        if merit>24 or lo<old:needed.add(info)
    assert abs(top[0]-D(row['merit']))<D('1e-9')
    assert tuple(int(row[k]) for k in ('m','gap','x','y'))==top[1:]
for p,hits in bywheel.items():needed.add(max(hits))
for lo,versions in pairs.items():assert len({r[1] for r in versions})==1
emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
emit('wheel row modes multiplier first_prime second_prime gap merit previous_merit target'.split())
for info in sorted(needed,reverse=True):
    merit,lo,hi,g,p,i,m,old=info
    modes=[]
    for cfg,_ in pairs[lo]:
        n=int(cfg['width'])
        modes.append(cfg['mode'])
        x0=lo-cover(p,n,i,HERE)[1]-m*prod(q for q in primes if q<=p)
        alive=bytearray([1])*n
        bounds=[16384,32768,65536,196607]
        caps=[int(cfg[k]) for k in ('max16','max32','max65','max196')]
        last=1
        for depth,cap in zip(bounds,caps):
            for q in primes:
                if q>depth:break
                if q<=last:continue
                j=(x0-lo)%q
                alive[j::q]=bytes(len(range(j,n,q)))
            assert sum(alive)<=cap
            if depth==16384:
                for seq in (range(n//2-1,-1,-1),range(n//2,n)):
                    prefix=[lo-x0+j for j in seq if alive[j]][:56]
                    assert len(prefix)==56 and all(lo<r<hi and pow(2,r-1,r)!=1 for r in prefix)
            last=depth
        if opt.blocks:
            out,_=compare(opt.build,cfg,1+(m-1)//16384*16384)
            assert any(t[2:4]==[str(lo),str(hi)] for t in map(str.split,out.splitlines()))
    base=proofs/f'{p}-{i}-{m}'
    w=base.with_suffix('.tsv')
    e=base.with_suffix('.json')
    if opt.generate:
        if not w.exists():subprocess.run([os.environ.get('GAPCHECK',v/'gapcheck'),str(lo),str(g),w],check=True,stdout=subprocess.DEVNULL)
        if not e.exists():subprocess.run([sys.executable,v/'certify.py',str(lo),str(g),e],check=True,stdout=subprocess.DEVNULL)
    with w.open() as f:assert f.readline().split()==['gap-v1',str(lo),str(g)]
    subprocess.run([sys.executable,v/'replay.py',w,e],check=True,stdout=subprocess.DEVNULL)
    emit([p,i,'+'.join(modes),m,lo,hi,g,f'{merit:.15f}',f'{D(g)/D(old).ln():.15f}',cutoff(lo)[0]])
    sys.stdout.flush()
