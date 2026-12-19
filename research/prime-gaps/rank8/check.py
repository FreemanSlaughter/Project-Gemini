"""Independent count and probability checks plus GMP screening replay."""
from math import prod,log
from pilot import parse,model,run,gates,select

n,h=13800,6900
prime=bytearray([1])*196608
for q in range(2,444):
    if prime[q]:prime[q*q::q]=bytes(len(range(q*q,len(prime),q)))
primes=[q for q in range(2,len(prime)) if prime[q]]
wheel=[q for q in primes if q<=367]
A=prod(wheel)
def direct(start,L):
    g=1+int(L*42.540184521013998)
    low=start+h-g
    ok=bytearray([1])*(2*g)
    p=u=1/L
    counts=[]
    for q in primes:
        p/=1-1/q
        if q<=367:
            u=p
            i,j=-low%q,2*g
        else:
            i,j=g-h+(-start)%q,g+h
        ok[i:j:q]=bytes(len(range(i,j,q)))
        if q in milestones:
            counts.append(sum(ok[g-h:g+h]))
            if len(counts)==1:
                left=[d for d in range(1,h+1) if ok[g-d]][55]
                right=[d for d in range(h) if ok[g+d]][55]
    # Condition on each possible nearest left prime, integrating the right tail.
    empty=[1.]
    for d in range(g):
        empty.append(empty[-1]*(1-(p if d<h else u)*ok[g+d]))
    pending,score=1.,0.
    for d in range(1,g):
        v=(p if d<=h else u)*ok[g-d]
        if d>left:score+=pending*v*empty[max(right+1,g-d)]
        pending*=1-v
    return counts,(score+pending*empty[right+1])*1.e13

milestones={max(q for q in primes if q<=b) for b in (16384,32768,65536,196607)}
def validate():
    a=parse()
    covers=(a.root/'expansion/cover/custom.13800.367').read_text().splitlines()
    print('row start checked max_relative_error mode selected tests skipped best_m')
    for row,first,cut in [(16,8761738,569),(1,16777217,566),(6,16777217,569)]:
        residues=list(map(int,covers[row-1].split()))[1:]
        B=-sum(x*(A//q)*pow(A//q,-1,q) for q,x in zip(wheel,residues,strict=True))%A
        L=log(B+A*(first+8192))
        data=model(a,row,first,1,cut+7)
        err=[]
        probes=data[::max(1,len(data)//12)]
        for r in data:
            if r not in probes and r[0]!=8769930:continue
            counts,score=direct(B+A*r[0],L)
            assert counts==list(r[1:5])
            err.append(abs(score-r[5])/r[5])
        assert max(err)<1.e-10
        for gate in gates(cut):
            fast,log1=run(a,row,first,1,gate)
            slow,log2=run(a,row,first,1,gate,a.ref)
            assert fast==slow and log1[:8]+log1[9:]==log2[:8]+log2[9:]
            keep,counts=select(data,gate)
            assert len(keep)==int(log1[2]) and counts==list(map(int,log1[14:19:2]))
            best=max(((float(t[0]),int(t[5])) for t in map(str.split,fast.splitlines())),default=(0,0))
            if row==16:assert best[1]==8769930
            print(row,first,len(err),f'{max(err):.2g}',gate[0],log1[2],log1[4],log1[12],best[1])
if __name__=='__main__':validate()
