"""Run beside r37_joint.json and r37_mark_radius.py. Model n=20, theta=1/2."""
from r37_mark_radius import setup, Q, Path, json, floor
V,w,M=setup(20)
sel=[(i,20-i) for i in range(6,10)]
mu={v:Q(10,v[0]) for v in V}
W={v:w[v]/mu[v]**2 for v in V}
P=sum(W[v] for v in sel)
K=Q(31,20)
def g(x,m):
    u=x*m
    return (int(u)*(2*u-int(u)-1)-(m==4)*u)/m**2
def q(x,v,drop=Q(0)):
    return x*x-(Q(3,2)+drop+Q(v[0],20))*x/4
def check(d,drop=Q(0)):
    y=list(map(Q,d['y']))
    assert len(y)==len(M)
    h=dict(zip(V,map(Q,d['h']),strict=True))
    assert min(h.values())>=0 and all(sum(h[v]*c for v,c in r.items())==1 for r in M)
    lam=Q(d['lam'])
    assert lam>=0
    m=4 if d['ind'] else 2
    t={v:mu[v]*h[v] for v in V}
    other=sum(W[v]*g(t[v],2) for v in V if v not in sel)
    cost=other+sum(W[v]*g(t[v],m) for v in sel)
    varcost=other+sum(W[v]*q(t[v],v) for v in sel)
    achieved=m*m*(K-cost)/P
    print('mode',m,'lambda',float(lam),'X',[float(4*t[v]) for v in sel],'variance slack',float(K-varcost))
    assert lam==0 or varcost<=K
    low=sum(y)-lam*K
    for v in V:
        s=sum(c*r.get(v,0) for c,r in zip(y,M))
        if W[v]==0:
            assert s<=0
            continue
        a=s/(mu[v]*W[v])
        if v not in sel:
            x=Q(max(0,1+floor(a/(1+lam))),2)
            low+=W[v]*((1+lam)*g(x,2)-a*x)
        else:
            for j in range(100):
                l=Q(j,m)
                slope=Q(2*j-(m==4),m)-a+lam*(2*l-(Q(3,2)+drop+Q(v[0],20))/4)
                if slope>=0:
                    x=l
                    break
                if slope+2*lam/m>=0:
                    x=l-slope/(2*lam)
                    break
            else:raise ValueError()
            low+=W[v]*(g(x,m)+lam*q(x,v,drop)-a*x)
    upper=m*m*(K-low)/P
    print('attained and upper',float(achieved),float(upper))
    assert 0<=achieved<=upper
    benchmark=Q(".1770533") if m==2 else Q("4.98")
    gap=P*(benchmark-upper)/m**2
    assert y[0]>0
    if lam>0:print("gap, T, eps",float(gap),float(20*gap/y[0]),float(gap/sum(map(abs,y))))
    else:
        print("Control without variance requirement")
        assert achieved>benchmark
    if drop:
        assert gap>0
        return
    # Stationary laws on the selected lists: X is 4/m times rounded mt.
    # The low and high mixtures below have S=0. Both have p=R.
    def stats(a,b,c,d):
        x=a+b+c+d
        u=(a+b-c-d)**2
        v=(b+c-d-a)**2
        z=(a-b+c-d)**2
        assert max(u,v)<=4
        return (x,(u+v)/Q(2),z,(int(u>=4)+int(v>=4))/Q(2))
    def law(x,high):
        j=x//2
        if x==7:return [(1,(2,2,2,1))]
        if x==9:return [(1,(3,2,2,2))]
        assert x in (6,8,10)
        a=(j+1)//2;b=j-a
        if not high:
            if j%2:return [(Q(2,3),(a,a,b,b)),(Q(1,3),(a,b,a,b))]
            return [(1,(a,b,a,b))]
        if j%2:return [(1,(a+1,b,a-1,b))]
        return [(Q(3,4),(a+1,b,a-1,b)),(Q(1,4),(a+2,b-1,a,b-1))]
    ends=[]
    for high in [False,True]:
        b=p=x2=Q(0)
        for v in sel:
            u=m*t[v]
            for n,r in [(int(u),1-u%1),(int(u)+1,u%1)]:
                if not r:continue
                x=4*n//m
                z=Q(0)
                for f,word in law(x,high):
                    X,B,Z,I=stats(*word)
                    assert x==X and min(word)>=0
                    z+=f*(B-Z)
                    b+=W[v]*r*f*B
                    p+=W[v]*r*f*I
                assert not z
                x2+=W[v]*r*x*x
        ends.append((b,p))
    j=int(m==2)
    mix=(P*achieved-ends[0][j])/(ends[1][j]-ends[0][j])
    assert 0<=mix<=1
    B,p=[((1-mix)*a+mix*b)/P for a,b in zip(*ends)]
    E=(x2-P*B)/16
    assert (B if m==4 else p)==achieved
    assert 0<=K-E<=other
    assert other+(x2+P*B-8*sum(W[v]*t[v] for v in sel))/16==K
    print('mix, B, p',float(mix),float(B),float(p))
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    for d in data:check(d)
    check(data[0],Q(".0023"))
