from r37_mark_radius import *
V,w,M=setup(20)
sel=[(i,20-i) for i in range(6,10)]
P=Q(7363,45045)
def price(y,a):
    gap=sum(y)-Q(31,20)
    for v in V:
        s=sum(q*r.get(v,0) for q,r in zip(y,M))
        if not w[v]:
            assert s<=0
            continue
        mu=Q(10,v[0]);W=w[v]/mu**2
        if v in sel:
            b=max(0,s/(mu*W)+(2-a+Q(v[0],20))/4)
            gap-=W*b*b/4
        else:
            j=max(0,1+floor(s/(mu*W)))
            gap+=W*j*(j-1)/4-s*j/(2*mu)
    return gap
if __name__=='__main__':
    for d in json.loads(Path(__file__).with_suffix('.json').read_text()):
        y=list(map(Q,d['y']))
        a=Q(d['a'])
        norm=sum(map(abs,y))
        gap=price(y,a)
        assert gap>0 and y[0]>0
        print(a,'error x 1e8',floor(10**8*gap/norm),'T floor x 1e6',floor(10**6*20*gap/y[0]),'gap',float(gap))
