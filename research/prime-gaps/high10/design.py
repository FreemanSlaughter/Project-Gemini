"""Choose a 211 residue, then exchange two or four other wheel primes."""
import csv,math,subprocess,sys,argparse
from pathlib import Path
HERE=Path(__file__).resolve().parent
FIRST=10485761
BLOCKS=16
WINDOWS=BLOCKS*16384
END=FIRST+WINDOWS-1
N=15200
LIMITS=(16384,32768,65536,196607)
prime=bytearray([1])*196608
for q in range(2,444):
    if prime[q]:prime[q*q::q]=bytes(len(range(q*q,len(prime),q)))
P=[q for q in range(2,len(prime)) if prime[q]]
PS=[q for q in P if q<=541]
LOW=[q for q in PS if q<=359]
M=math.prod(LOW)
def table(fn):
    with fn.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def crt(vals):
    rs={q:r for q,r in zip(PS,vals,strict=True) if r>=0}
    assert all(q>367 or q in rs for q in PS)
    assert all(0<=r<q for q,r in rs.items())
    a=math.prod(rs)
    return a,-sum(x*(a//q)*pow(a//q,-1,q) for q,x in rs.items())%a
def project(vals):
    return -sum(x*(M//q)*pow(M//q,-1,q) for q,x in zip(LOW,vals[:len(LOW)],strict=True))%M
def distance(u,v):return min((u-v)%M,(v-u)%M,(u+v)%M,(-u-v)%M)
def earlier(root):
    old=set()
    for name in ['aim','early359','expansion','frontier','cascade','staged9','sprint9','lift9']:
        for path in (root/name/'cover').glob('custom.*'):
            if int(path.suffix[1:])<359:continue
            for s in path.read_text().splitlines():old.add(project(list(map(int,s.split()))[1:]))
    return old
def caps(n,vals):
    fixed={q for q,v in zip(PS,vals,strict=True) if v>=0}
    def survival(depth):
        return math.prod(1-1/q for q in P if q<=depth and q not in fixed)
    # Preserve mean shift relative to the 401# design with 1050 open positions.
    return [round(t+n*survival(depth)-1050*math.prod(1-1/q for q in P if 401<q<=depth)) for t,depth in zip((633,587,547,488),LIMITS,strict=True)]
def design(root,output,exe):
    lines=(root/'covers8/cover/custom.15200.401').read_text().splitlines()
    info=table(root/'covers8/rows.tsv')
    origins=[int(d['origin']) for d in info]
    def run(m):
        s=''
        for i,(line,origin,r) in enumerate(zip(lines,origins,m,strict=True),1):
            s+=f"{i} {origin} {line.partition(' ')[2]} {r}\n"
        raw=subprocess.check_output([exe],text=True,input=s)
        for line in raw.splitlines():
            i,kind,ratio,value,count,*rs=line.split()
            yield int(i),kind,float(ratio),float(value),int(count),list(map(int,rs))
    avoid=earlier(root)
    chosen=[]
    for parent,kind,ratio,value,n,rs in run([-1]*len(lines)):
        if parent<=len(chosen):continue
        b=project(rs)
        if min(distance(b,x) for x in avoid)<=10**6:continue
        assert parent==len(chosen)+1 and kind=='candidate'
        chosen.append(rs[PS.index(211)])
        avoid.add(b)
    assert len(chosen)==20
    output.mkdir(exist_ok=True,parents=True)
    with (output/'patterns.txt').open('w') as out,(output/'rows.tsv').open('w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('row parent arm origin new211 omit add ratio mass count max16 max32 max65 max196'.split())
        for i,(j,kind,ratio,mass,count,rs) in enumerate(run(chosen),1):
            print(count,*rs,file=out)
            removed=[q for q,v in zip(PS,rs,strict=True) if q<=439 and v<0]
            added=[q for q,v in zip(PS,rs,strict=True) if q>439 and v>=0]
            assert len(removed)==len(added)=={'base':0,'pair':2,'beam':4}[kind]
            assert rs[PS.index(211)]==chosen[j-1]
            sets=['+'.join(map(str,v)) or '-' for v in [removed,added]]
            write([i,j,kind,origins[j-1],chosen[j-1],*sets,f'{ratio:.10f}',f'{mass:.12g}',count,*caps(count,rs)])
def audit(root,folder,others):
    old=earlier(root)
    for extra in others:
        for path in (extra/'cover').glob('custom.*'):
            if int(path.suffix[1:])<359:continue
            for s in path.read_text().splitlines():old.add(project(list(map(int,s.split()[1:]))))
        if (extra/'patterns.txt').is_file():
            for s in (extra/'patterns.txt').read_text().splitlines():
                old.add(project(list(map(int,s.split()[3:]))))
    seen=[]
    parent={}
    a0=math.prod(q for q in PS if q<=439)
    data=table(folder/'rows.tsv')
    minima=M
    for r,line in zip(data,(folder/'patterns.txt').read_text().splitlines(),strict=True):
        count,*rs=map(int,line.split())
        a,b=crt(rs)
        assert count==int(r['count'])==sum(math.gcd(a,b+j)==1 for j in range(N))
        assert (a*(END+1)+b+N).bit_length()<=621
        assert math.isclose(a/a0,float(r['ratio']),rel_tol=1e-9)
        assert caps(count,rs)==[int(r[f'max{k}']) for k in [16,32,65,196]]
        lo,hi=a*FIRST+b,a*END+b+N-1
        for j,c,d in seen:
            if j==r['parent']:assert d<lo or hi<c
            else:assert distance(b,parent[j])>10**6
        parent.setdefault(r['parent'],b%M)
        assert parent[r['parent']]==b%M
        minima=min(minima,min(distance(b,t) for t in old))
        seen.append((r['parent'],lo,hi))
    assert len(seen)==60 and len(parent)==20 and minima>10**6
    print('parents rows windows first_m last_m',len(parent),len(seen),len(seen)*WINDOWS,FIRST,END)
    print('earlier_projections minimum_modular_distance',len(old),minima)
    print('arm minimum_ratio maximum_ratio')
    for k in ['base','pair','beam']:
        v=[float(r['ratio']) for r in data if r['arm']==k]
        print(k,min(v),max(v))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=HERE.parent)
    p.add_argument('--out',type=Path,default=HERE)
    p.add_argument('--exe',type=Path)
    p.add_argument('--other',nargs='*',type=Path,default=[])
    a=p.parse_args()
    if a.exe:design(a.root,a.out,a.exe.resolve())
    audit(a.root,a.out,a.other)
