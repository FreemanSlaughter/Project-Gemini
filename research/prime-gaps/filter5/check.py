"""Cross-check early rejection using a scalar Python sieve and modular powers."""
import argparse
from pathlib import Path
import math
from bench import HERE,trial

BLOCK=16384

def block(root,wheel,n,row,start,cut,k):
    primes=[q for q in range(2,16385 if wheel>=331 else 7001)
            if all(q%i for i in range(2,math.isqrt(q)+1))]
    short=[q for q in primes if q<=wheel]
    name=root/'pursuit/cover'/f'custom.{n}.{wheel}'
    size,*r=map(int,name.read_text().splitlines()[row-1].split())
    a=math.prod(short)
    b=sum(-v*(a//q)*pow(a//q,-1,q) for q,v in zip(short,r,strict=True))%a
    offsets=[x for x in range(n) if math.gcd(x+b,a)==1]
    assert len(offsets)==size
    cols=[bytearray([1])*BLOCK for x in offsets]
    for q in primes[len(short):]:
        inv=pow(a,-1,q)
        first=(-start-(b%q)*inv)%q
        for x,col in zip(offsets,cols):
            j=(first-x*inv)%q
            col[j::q]=bytes(len(range(j,BLOCK,q)))
    selected=tests=rejected=0
    pairs={}
    for i,bits in enumerate(zip(*cols)):
        if sum(bits)>cut:continue
        selected+=1
        edge=b+(start+i)*a
        avail=[x for x,v in zip(offsets,bits) if v]
        sides=[iter(x for x in reversed(avail) if x<n//2),iter(x for x in avail if x>=n//2)]
        hit=[None,None]
        count=side=0
        while None in hit:
            if hit[side] is not None:side^=1
            x=next(sides[side],None)
            if x is None:
                # Fallback searches from the midpoint again. No Fermat screens
                # are charged here, matching the production accounting.
                for j in (0,1):
                    if hit[j] is not None:continue
                    y=edge+n//2-1+j
                    while pow(2,y-1,y)!=1:y+=2*j-1
                    hit[j]=y
                break
            count+=1
            t=edge+x
            if pow(2,t-1,t)==1:
                if count<=2*k:
                    rejected+=1
                    break
                hit[side]=t
            side^=1
        tests+=count
        if None not in hit:pairs[start+i]=tuple(hit)
    output,s,_,rej=trial([HERE/f'early{wheel}',n,row,start,1,cut,k],root/'pursuit')
    assert (int(s[0]),int(s[2]),int(s[4]),rej)==(BLOCK,selected,tests,rejected)
    printed=set()
    for line in output.splitlines():
        merit,g,lo,hi,_,m,x,y=line.split()
        lo,hi,m=map(int,(lo,hi,m))
        assert pairs[m]==(lo,hi) and hi-lo==int(g)
        assert abs((hi-lo)/math.log(lo)-float(merit))<1e-9
        printed.add(m)
    def score(m):
        lo,hi=pairs[m]
        return (hi-lo)/math.log(lo)
    assert {m for m in pairs if score(m)>24}<=printed
    if pairs:
        assert max(pairs,key=score) in printed
    print(wheel,n,row,start,cut,k,selected,tests,rejected,len(pairs),len(printed),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=HERE.parent)
    args=parser.parse_args()
    print('wheel width row start cut prefix selected tests rejected completed printed')
    for case in [(137,4450,4,419226048,209,0),(137,4450,4,419226048,209,9),
                 (331,13900,1,2694052096,582,0),(331,13900,1,2694052096,582,30)]:
        block(args.root,*case)
