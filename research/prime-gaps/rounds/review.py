"""Verify the search coordinates, recompute merit, and replay all new high scores."""
from pathlib import Path
import argparse, csv, math, re, subprocess, sys
from decimal import Decimal as D, getcontext

getcontext().prec=50
here=Path(__file__).resolve().parent
root=here.parent
verify=root/'verify'
threshold=D(2600)/D(376617727801821518330833985779563925440979229).ln()
catalog={int(g):D(m) for g,m,*_ in map(str.split,(root/'records/merits.txt').read_text().splitlines())}
configs={'p':(97,2850,2953820000,22500,range(1,5)),
         'q':(137,3950,181200000,30000,range(5,9)),
         'r':(137,3950,976000,11000,range(5,9))}
def reconstruct(p,n,cover):
    primes=[q for q in range(2,p+1) if all(q%d for d in range(2,math.isqrt(q)+1))]
    line=(here/f'cover/custom.{n}.{p}').read_text().splitlines()[cover-1]
    c,*r=map(int,line.split())
    a=math.prod(primes)
    b=sum(-x*(a//q)*pow(a//q,-1,q) for x,q in zip(r,primes,strict=True))%a
    if sum(math.gcd(b+i,a)==1 for i in range(n))!=c:
        raise ValueError('Incorrect cover count')
    return a,b

def results(partial):
    rows={}
    totals=[0]*3
    for group,(p,n,start,blocks,which) in configs.items():
        for k in which:
            path=here/'logs'/f'{group}{k}.txt'
            if partial and not path.exists(): continue
            a,b=reconstruct(p,n,k)
            last=path.with_suffix('.log').read_text().splitlines()
            if not last and partial: continue
            fields=last[-1].split()
            if not partial and (int(fields[0])!=blocks*16384 or fields[1]!='centers'):
                raise ValueError(f'Incomplete run {path}')
            for j in range(3): totals[j]+=int(fields[j*2])
            for line in path.read_text().splitlines():
                m,g,lo,hi,cover,mult,x,y=line.split()
                g,lo,hi,cover,mult,x,y=map(int,[g,lo,hi,cover,mult,x,y])
                merit=D(g)/D(lo).ln()
                center=mult*a+b
                if not (lo==center+x and hi==center+y and hi-lo==g and start<=mult<start+blocks*16384
                        and cover==k and x<n//2<=y and abs(D(m)-merit)<D('0.000000001')):
                    raise ValueError('Invalid result: '+line)
                if merit>threshold or merit>catalog[g]:
                    rows[lo]=(merit,g,lo,hi,catalog[g],group+str(k),mult,x,y)
    print('Windows, selected, tests',*totals)
    return sorted(rows.values(),reverse=True)

def replay(row,make):
    merit,g,lo,hi,old,tag,mult,x,y=row
    prefix=here/'proofs'/f'{tag}-{mult}'
    interior=prefix.with_suffix('.tsv')
    ends=prefix.with_suffix('.json')
    if make and not (interior.exists() and ends.exists()):
        subprocess.run([verify/'gapcheck',str(lo),str(g),interior],check=True,stdout=subprocess.DEVNULL)
        subprocess.run([sys.executable,verify/'certify.py',str(lo),str(g),ends],check=True,stdout=subprocess.DEVNULL)
    with interior.open() as f:
        if f.readline().split()!=['gap-v1',str(lo),str(g)]: raise ValueError('Wrong gap in proof')
    subprocess.run([sys.executable,verify/'replay.py',interior,ends],check=True,stdout=subprocess.DEVNULL)
    print(f'Proved {g} at {merit:.12f}  catalogue {old}  {tag} m={mult}',flush=True)
    return [tag,mult,x,y,g,lo,hi,f'{merit:.15f}',str(old),f'{merit-old:.8f}']

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--generate',action='store_true',help='generate missing certificates and write results.tsv')
    ap.add_argument('--partial',action='store_true',help='inspect an unfinished search')
    args=ap.parse_args()
    rows=[replay(row,args.generate) for row in results(args.partial)]
    if args.generate:
        with (here/'results.tsv').open('w') as f:
            out=csv.writer(f,delimiter='\t',lineterminator='\n')
            out.writerow('run multiplier left_offset right_offset gap first_prime second_prime merit catalog_merit delta'.split())
            out.writerows(rows)
    else:
        with (here/'results.tsv').open() as f:
            saved=list(csv.reader(f,delimiter='\t'))[1:]
        if saved!=[list(map(str,row)) for row in rows]: raise ValueError('Results file differs')
if __name__=='__main__':main()
