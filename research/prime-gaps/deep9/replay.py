"""Test fifth-layer screen counts against GMP and independently score sampled origins."""
from math import log
import csv
import sys
from profile5 import parse,stage,prof,run
from paired import policies

def main():
    opt=parse()
    sys.path.insert(0,str(opt.root/'rank8'))
    import check
    listed=check.primes
    marks=check.milestones
    sieve=bytearray([1])*1966080
    for q in range(2,1403):
        if sieve[q]:sieve[q*q::q]=bytes(len(range(q*q,len(sieve),q)))
    primes=[q for q in range(2,len(sieve)) if sieve[q]]
    assert [q for q in primes if q<=196607]==listed
    i=11
    n=13464521
    _,_,_,d=stage(opt,i)
    first=1+16384*((n-1)//16384)
    cover=(opt.root/'cascade/cover/custom.13800.367').read_text().splitlines()[i-1]
    residues=list(map(int,cover.split()[1:]))
    A=check.A
    B=-sum(r*(A//p)*pow(A//p,-1,p) for r,p in zip(residues,check.wheel,strict=True))%A
    print('depth probes count196 count5 max196 max5 selected tests skipped stopped best_gap m')
    for depth,extra,z in policies[1:]:
        bound=(d*z+225)//450
        records,_=prof(opt,i,first,1,depth)
        found={m:(c,v,score) for m,c,v,score,t in records}
        check.primes=[q for q in primes if q<=depth]
        check.milestones=marks|{check.primes[-1]}
        probes=sorted({n,records[0][0],records[-1][0],records[len(records)//2][0]})
        for m in probes:
            counts,estimate=check.direct(m*A+B,log((first+8192)*A+B))
            c,v,s=found[m]
            assert counts[-2:]==[c,v]
            assert abs(estimate/s-1)<1.e-10
        fast,data=run(opt,i,first,1,depth,extra,bound)
        slow,ref=run(opt,i,first,1,depth,extra,bound,exe=opt.ref)
        assert data==ref and fast[:8]+fast[9:22]==slow[:8]+slow[9:22]
        assert sum(c<=d+extra and v<=bound for c,v,_ in found.values())==int(fast[2])
        assert any(int(r[1])==11310 and int(r[5])==n for r in map(str.split,data.splitlines()))
        print(depth,len(probes),*found[n][:2],d+extra,bound,fast[2],fast[4],fast[12],fast[10],11310,n)
    # Directly test retention on every certified result from the earlier campaign.
    ptr=opt.root/'cascade'
    with (ptr/'results.tsv').open() as f: pairs=list(csv.DictReader(f,delimiter='\t'))
    dest=opt.dest/'retained.tsv'
    with dest.open('w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write(['run','m','gap','merit','stage4',*[f'survivors{p}' for p,_,_ in policies[1:]],*[f'keep{p}' for p,_,_ in policies[1:]]])
        for r in pairs:
            name=r['run']
            d=stage(opt,int(name[1:]))[3]
            origin=int(r['first_prime'])-int(r['left_offset'])
            bits=bytearray([1])*13800
            counts=[]
            for q in primes:
                x=(-origin)%q
                if x<len(bits):bits[x::q]=bytes(len(range(x,len(bits),q)))
                if q in (196597,262139,524287,primes[-1]):
                    counts.append(sum(bits))
            assert len(counts)==4 and counts[0]<=d
            keep=[int(v<=(d*z+225)//450) for v,(_,_,z) in zip(counts[1:],policies[1:],strict=True)]
            write([name,r['multiplier'],r['gap'],r['merit'],*counts,*keep])

if __name__=='__main__':main()
