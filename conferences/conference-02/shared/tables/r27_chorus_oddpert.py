"""Replay the signed-thirds cover with a distance-to-odd perturbation."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).parent))
from r27_chorus_thirds import A,B,F,unit,cover,score,Q
assert __debug__
p=Path(__file__).with_suffix('.json')
def rat(t):
    t=Q(t)
    return dict(num=t.numerator,den=t.denominator)
def coefficients(v,k):
    S=[0]
    for x in v:S.extend([s+x for s in S])
    assert sum(v)==255*k
    R=[(2*s+k)//(2*k) for s in S]
    C=[int(r<=127) for r in R]
    for i in range(len(v)):
        b=1<<i
        for a in range(0,len(C),2*b):
            for j in range(a,a+b):C[j]-=C[j+b]
    return S,R,[(-1)**len(v)*x for x in C]
def envelope(j,r):
    if j==1 and r in (23,25):return 2
    if j==2 and r in (67,68,69):return 2 if r==68 else 1
    if j==3 and r==72:return 2
    if j==3 and r in (92,94):return 4
    if j==4 and r==116:return 3
    return 0
def change(j,r,s,guard=True):
    t=abs(s-r)
    if j==1 and r in (23,25):return -2*t
    if j==2 and r in (67,68,69):return -(1-t if r==68 else t)
    if j==3 and r==72:return 1-2*t
    if j==3 and r in (92,94) and guard:return -4*t
    if j==4 and r==116:return 3*t
    return 0
def check_active(v,R,C,top):
    assert len(v)==6
    H={i:x for i,x in enumerate(C) if x and envelope(i.bit_count(),R[i])}
    if top:
        assert H=={1:3,2:3,5:-2,6:-2,9:-2,7:1,11:1}
        assert [R[i] for i in (1,2,5,6,9,7,11)]==[23,25,67,69,69,92,94]
    else:
        for i in (9,10,12):
            assert H.pop(i)==-1 and R[i] in (67,68,69)
        assert H.pop(7)==-1 and R[7]==72
        assert H.pop(15)==1 and R[15]==116
        assert all(i.bit_count()==2 and x<0 for i,x in H.items())
def run():
    best=Q(0);counts=[]
    for outer in (False,True):
        k=3 if outer else 1
        V=cover(outer)
        lo=hi=giant=0
        for v in V:
            if len(v)==1:continue
            if 2*v[-1]>255*k:
                giant+=1
                continue
            S,R,C=coefficients(v,k)
            y=unit+sum(x*F[i.bit_count()][R[i]] for i,x in enumerate(C) if x)
            s=min(y,4*unit-y)
            assert s>=0
            if not s:
                check_active(v,R,C,y>0)
                hi+=int(y>0);lo+=int(y==0)
            else:
                h=sum(abs(x)*envelope(i.bit_count(),R[i]) for i,x in enumerate(C) if x)
                if h*unit*best.denominator>2*s*best.numerator:best=Q(h*unit,2*s);worst=(v,k,s,h)
        counts.append([len(V),giant,lo,hi])
        print(counts[-1],best,worst,flush=True)
        del V
    return best,counts
N=54000
def value(v,k=1,guard=True):
    S,R,C=coefficients(v,k)
    return Q(score(v,k),unit)+sum(x*change(i.bit_count(),R[i],Q(S[i],k),guard) for i,x in enumerate(C) if x)/Q(N)
def main():
    equal=(24,24,24,44,46,93)
    transfer=(69,75,131,138,141,211)
    assert value(A)==4 and value(B)==0 and value((255,))==0
    assert value(equal)==Q(1,27000)
    red=value(transfer,3,False)
    assert red==4+Q(1,40500) and value(transfer,3)==4
    if '--red' in sys.argv:
        assert rat(red)==json.loads(p.read_text())['red']
        assert red<=4,'without the triple penalty the transfer exceeds four'
    assert Q(6,7)+Q(2,N)<1 and Q(2*3**6,N)<4
    best,counts=run()
    assert best==N and counts==[[201176,59770,2,1],[999094,306920,21,11]]
    data=dict(scope='Same off-wall split families as r27_chorus_thirds. Exact-total perturbation.',
              scale=rat(Q(1,N)),equal=rat(value(equal)),red=rat(red),guarded=rat(value(transfer,3)),
              counts=counts,fields=['lists','giants_except_singleton','saturated_zero_except_singleton','saturated_four'],
              envelope_ratio=rat(best),scores=[rat(value(A)),rat(value(B))])
    if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=1)+'\n')
    assert data==json.loads(p.read_text())
if __name__=='__main__':main()
