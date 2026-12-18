"""An all-epsilon line-weight certificate with exact rational log bounds."""
from fractions import Fraction as F
import sys,json
def rat(q):return {'num':str(q.numerator),'den':str(q.denominator)}
def logbr(x):
    assert x>=1
    def sm(z):
        t=(z-1)/(z+1)
        a=sum(2*t**j/j for j in range(1,16,2))
        return a,a+2*t**17/(17*(1-t*t))
    n=0
    while x>=2:x/=2;n+=1
    return tuple(a+n*b for a,b in zip(sm(x),sm(F(2))))
E,C,D=F(1195,1000),F(139,100),F(22,10)
s,m=F(715,1000),F(1012,1000)
def line(d,h,l,u,side):
    def J(c,r,x,y):
        x=max(x,r)
        if y<=x:return F(0)
        return c*d/(d-1)*logbr(1+(d-1)*(y-x)/(c-r+(d-1)*(x-r)))[side]
    p=J(E,l,F(0),s)+J(C,min(u,max(s,l)),s,F(1))
    x=min(m,max(F(1),u+((d/h-1)*D+u)/(d-1)))
    first=J(D,u,F(1),x)-h*(x+1)
    y=max(m,u*h/(h-1))
    second=J(D,u,F(1),m)+(y-m)+u*logbr((y-u)/(m-u))[side]-h*(y+1)
    return p+max(first,second)
def cert(d,h):
    leaves=[]
    def recurse(l,u):
        upper=line(d,h,l,u,1)
        if upper<0:
            leaves.append((l,u,upper))
            return
        assert u-l>F(1,2**18),('interval unresolved',l,u)
        a=(u+l)/2
        recurse(l,a);recurse(a,u)
    recurse(F(0),F(1))
    assert leaves[0][0]==0 and leaves[-1][1]==1 and all(a[1]==b[0] for a,b in zip(leaves,leaves[1:]))
    return leaves
if __name__=='__main__':
    h=F(1999,1000)
    red=line(29,h,F(0),F(0),0)
    if red<=0:
        rr=max((line(29,h,F(j,1000),F(j,1000),0),j) for j in range(1001))
        red,red_r=rr[0],F(rr[1],1000)
    else: red_r=F(0)
    assert red>0
    if '--red' in sys.argv: assert red<=0,'dimension 29 breaks this choice of weights'
    leaves=cert(28,h)
    top=max(v for _,_,v in leaves)
    eta=F(1,10**12);eps=F(1,10**6)
    gate=2*h*(F(1,4)+56*eps)/(1-2*eta/eps)
    assert gate<1 and F(1,2)+58*eta<1
    vals=dict(E=E,C=C,D=D,s=s,m=m,h=h,red=red,red_r=red_r,top=top,gate=gate)
    def roundup(q):return -((-q*10**12)//1)
    assert roundup(top)<0
    print(json.dumps(dict(tier='Elementary rational proof',framework='All epsilon, nonnegative line weights, d<=28',
        note='Each leaf [l,u] has upper cost excess <= upper_trillionths/10^12. --red tests d=29 at explicit r.',
        rationals={k:rat(x) for k,x in vals.items()},
        leaves=[dict(l=rat(l),u=rat(u),upper_trillionths=roundup(v)) for l,u,v in leaves]),indent=2))
