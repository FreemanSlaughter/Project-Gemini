"""Compare a fixed width with a width scaled to the local logarithm on full primorials."""
from pathlib import Path
from math import log,prod,sqrt,gcd
import csv,sys,subprocess,argparse
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
WHEELS=(449,457,461,463,467,479,487,491,499,503,509)
BLOCKS=16
WINDOWS=BLOCKS*16384
s=bytearray([1])*196608
for q in range(2,444):
    if s[q]:s[q*q::q]=bytes(len(range(q*q,len(s),q)))
primes=[i for i in range(2,len(s)) if s[i]]
def table(p):
    with p.open() as file:return list(csv.DictReader(file,delimiter='\t'))
def crt(ps,v):
    a=prod(ps)
    b=-sum(r*(a//q)*pow(a//q,-1,q) for q,r in zip(ps,v,strict=True))%a
    return a,b
def ranker(root,exe):
    src=(root/'lift9/rank.cpp').read_text()
    for x,y in [('wheel!=401 && wheel!=409','wheel<449 || wheel>509'),('log(7.*8192.+1)','log(16.*8192.+1)'),('q<=409','q<=wheel')]:
        assert src.count(x)==1
        src=src.replace(x,y)
    subprocess.run(['g++','-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
def transfer(count,p):
    out=[]
    for depth,cut in zip((16384,32768,65536,196607),(633,587,547,488)):
        u=prod(1-1/q for q in primes if 401<q<=depth)
        v=prod(1-1/q for q in primes if p<q<=depth)
        ratio=sqrt(count*v*(1-v)/(1050*u*(1-u)))
        out.append(round(count*v-.5+(cut+.5-1050*u)*ratio))
    return out
def design(root,dest,exe):
    src=root/'covers8'
    initial=[list(map(int,t.split()))[1:] for t in (src/'cover/custom.15200.401').read_text().splitlines()[:6]]
    anchors=[int(r['origin']) for r in table(src/'rows.tsv')[:6]]
    (dest/'cover').mkdir(parents=True,exist_ok=True)
    seen=set()
    low=[q for q in primes if q<=359]
    with (dest/'rows.tsv').open('w') as file:
        write=csv.writer(file,delimiter='\t',lineterminator='\n').writerow
        write('wheel row mode width origin residue197 mean_log count score max16 max32 max65 max196'.split())
        for p in WHEELS:
            ps=[q for q in primes if q<=p]
            L=log(prod(ps)*(1+WINDOWS//2))
            widths=(15200,2*round(19*L))
            full=[v+[o%q for q in ps if q>401] for v,o in zip(initial,anchors)]
            codes=''.join(' '.join(map(str,[i,197,*v]))+'\n' for i,v in enumerate(full))
            data=subprocess.check_output([exe,str(p)],input=codes,text=True)
            ranking=[[] for _ in full]
            for t in data.splitlines():
                i,q,r,n,mass=t.split()
                ranking[int(i)].append((float(mass),-int(r),int(n)))
            covers={n:[] for n in widths}
            for i,(v,o) in enumerate(zip(full,anchors),1):
                assert v[ps.index(197)]==o%197 and len(ranking[i-1])==197
                # Exclude any prior projection within a million, including reflections.
                for mass,neg,c in sorted(ranking[i-1],reverse=True):
                    if -neg==o%197:continue
                    v[ps.index(197)]=-neg
                    M,z=crt(low,v[:len(low)])
                    if all(min((z-y)%M,(y-z)%M,(z+y)%M,(-z-y)%M)>10**6 for y in seen):break
                else:raise ValueError('No independent placement')
                seen.add(z)
                a,b=crt(ps,v)
                for label,n in zip(('fixed','scaled'),widths):
                    shift=(n-15200)//2
                    rs=[(r+shift)%q for q,r in zip(ps,v,strict=True)]
                    assert crt(ps,rs)==(a,b-shift)
                    assert (a*(1+WINDOWS)+b+n).bit_length()<=725
                    ok=bytearray([1])*n
                    for r,q in zip(rs,ps):ok[r::q]=bytes(len(range(r,n,q)))
                    count=sum(ok)
                    if n==15200:assert count==c
                    cuts=transfer(count,p)
                    covers[n].append(' '.join(map(str,[count,*rs])))
                    write([p,i,label,n,o,-neg,f'{L:.9f}',count,f'{mass:.12g}',*cuts])
            for n,lines in covers.items():(dest/'cover'/f'custom.{n}.{p}').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=HERE.parent)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    with TemporaryDirectory() as t:
        exe=Path(t)/'rank'
        ranker(args.root,exe)
        design(args.root,args.out,exe)
