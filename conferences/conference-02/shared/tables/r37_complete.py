"""Run beside r37_complete.json and r37_mark_radius.py."""
from r37_mark_radius import *
def envelope(A,B,D):
    # A/D = alpha, B/D = beta. Energy in units of 1/(36D).
    assert 0<=A<=D//4 and 0<=B
    hull=[]
    for m in range(151):
        best=None
        for q in range(m%2,m+1,2):
            if best is not None and D*(m*m-2*m+q*q)-2*A*q*m>best:break
            for r in range((m-q)//2+1):
                x=m-2*r
                v=min(r,A*q//(3*B)) if B else r
                z0=v-(v-r)%2
                for z in (z0,z0+2):
                    if not 0<=z<=r:continue
                    a=D*(m*m-2*m+q*q)+3*B*(x*x+q*q+2*r*r+2*z*z-2*m)-4*A*q*z
                    if best is None or a<best:best=a
        while len(hull)>1:
            j,p=hull[-2];k,t=hull[-1]
            if (t-p)*(m-k)<(best-t)*(k-j):break
            hull.pop()
        hull.append((m,best))
    # End at first hull knot >=120. Beyond 150 the quadratic
    # D*(m^2-2m)-A*m^2/2 dominates the last supporting line.
    while hull[-2][0]>=120:hull.pop()
    j,p=hull[-2];k,t=hull[-1]
    assert ((2*D-A)*150**2-4*D*150-2*t)*(k-j)>=2*(t-p)*(150-k)
    assert ((2*D-A)*150-2*D)*(k-j)>=t-p
    return [(i,Q(v,36*D)) for i,v in hull]
def verify(data):
    n=data['n'];V,w,M=setup(n)
    A,B,D=data['ABD'];alpha=Q(A,D);beta=Q(B,D)
    hull=envelope(A,B,D)
    y=list(map(Q,data['y']));assert len(y)==len(M)
    norm=sum(map(abs,y));assert norm>0 and y[0]>0
    gap=sum(y)-(1+beta)*Q(31,20)-(1-alpha)/36
    F=C=L=Q(0);h={}
    for j,v in enumerate(V):
        mu=Q(n,2*v[0]);W=w[v]/mu**2
        slope=sum(t*row.get(v,0) for t,row in zip(y,M))
        if not W:
            gap+=min(0,-2*slope)
            h[v]=Q(data['rows'][j])
        else:
            prices=[]
            for (m,p),(l,r) in zip(hull,hull[1:]):
                prices.append(W*p-slope*m/(6*mu))
                if l>=12*mu:
                    prices.append(W*(p+(r-p)*(12*mu-m)/(l-m))-2*slope)
                    break
            gap+=min(prices)
            mass=h[v]=Q(0)
            for (a,b,c,d),prob in data['rows'][j]:
                u=Q(prob)
                assert u>=0 and all(isinstance(i,int) and i>=0 for i in (a,b,c,d))
                mass+=u
                h[v]+=u*(a+2*b+2*c+d)/(6*mu)
                F+=W*u*sum(i*(i-1) for i in (a,b,b,c,c,d))/6
                C+=W*u*(a*b+b*c+c*d)/3
                L-=W*u*4*(a-d)*(b-c)
            assert mass==1
    scale=min([Q(1),Q(31,20)/F,Q(31,20)/C,1/L,2/max(h.values())])
    assert L>0 and min(h.values())>=0
    eps=max(abs(scale*sum(h[v]*x for v,x in row.items())-1) for row in M)
    assert 0<gap/norm<=eps
    print(n,'radius x 1e10',floor(10**10*gap/norm),-floor(-10**10*eps),
          'T x 1e6 at .0005',floor(10**6*n*(gap-norm/2000)/y[0]))
if __name__=='__main__':
    for data in json.loads(Path(__file__).with_suffix('.json').read_text()):verify(data)
