"""Run beside r37_mark_radius.py and r37_low.json."""
from r37_mark_radius import *
V,w,M=setup(20)
sel=[(j,20-j) for j in range(6,10)]
P=Q(7363,45045)
def run(d):
    y=list(map(Q,d['y']))
    B=Q(d['B']);j=d['j'];c=Q(d['c'])
    assert c>0 and y[0]>0
    norm=sum(map(abs,y))
    gap=sum(y)-norm/2000-c*Q(31,20)
    for v in V:
        s=sum(p*r.get(v,0) for p,r in zip(y,M))
        if not w[v]:
            assert s<=0
            continue
        mu=Q(10,v[0]);W=w[v]/mu**2
        if v not in sel:
            k=max(0,1+floor(s*mu/(c*w[v])))
            gap+=c*W*k*(k-1)/4-s*k/(2*mu)
        else:
            def f(x):
                return c*W*(x*x-2*x+(0 if B else x%2))/16-s*x/(4*mu)-W*(x<=j)/P
            # On each parity the minimum past j is at the nearest
            # admissible integer to the vertex or at the first one.
            k=max(j+1,floor(1+2*s/(c*W*mu)))
            gap+=min(f(x) for x in list(range(j+3))+list(range(max(0,k-2),k+4)))
    b=c*P/16 if B else Q(0)
    print(len(y),j,float(B),'p cap',float(-gap-b*B),'B price',float(b),'T price',float(y[0]/20),'err price',float(norm))
if __name__=='__main__':
    for d in json.loads(Path(__file__).with_suffix('.json').read_text()):run(d)
