"""Local Fourier transforms, switching constant and integer slices."""
from fractions import Fraction as F
from binary import div, mul, inv, sq, deg, formula

def walsh(a):
    h = 1
    while h < len(a):
        for j in range(0,len(a),2*h):
            for i in range(j,j+h):
                a[i],a[i+h] = a[i]+a[i+h],a[i]-a[i+h]
        h *= 2

def check(p):
    d = deg(p)
    q = 1 << d
    def red(x):
        return div(x,p)[1]
    def tr(x):
        t = 0
        for _ in range(d):
            t ^= x
            x = red(sq(x))
        assert t in (0,1)
        return t
    tables = []
    for e in (1,2):
        a = []
        for x in range(q):
            for v in range(q):
                if x<e:
                    a.append(0)
                    continue
                y = x if e==1 else sq(x)^x
                a.append((-1)**tr(red(mul(mul(v,sq(v)),inv(y,p)))))
        walsh(a)
        tables.append(max(map(abs,a))//q)
        assert all(t%q==0 for t in a)
        assert max(map(abs,a))<=2*e*q
        if e==2:
            assert not any(t for i,t in enumerate(a) if i&q)
            assert 2*sum(map(abs,a))**2<=q**6
    print(q,*tables)

def integer():
    def mu(n):
        s = 1
        i = 2
        while i*i<=n:
            if n%i==0:
                n //= i
                if n%i==0:
                    return 0
                s = -s
            i += 1
        return -s if n>1 else s
    def data(g):
        a = g**3+6
        return g,a,(a**3-a)//3%27,mu(a)*mu(a+2)
    pts = [data(g) for g in range(5,600,54)]
    print("g N delta_mod27 pair")
    for s in (-1,1):
        print(*next(p for p in pts if p[-1]==s))

def chen():
    h = F(5,24*32)
    s = sum(h*(y-y*y/2+y**3/3)/(2*x*(1-x)) for i in range(32)
            for x in [F(1,8)+i*h] for y in [1-3*x])
    z = (8*F(499,1000)-1)*(3*F(499,1000)-1)
    print("switch < 194/1000",s<F(194,1000),"sieve > 195/1000",(z-1)/(z+1)>F(195,1000))

if __name__=="__main__":
    print("q max_single/q max_pair/q")
    for p in [3,7,11,19,37,67,131]:
        check(p)
    print("B=1 signs",*(formula(a,1)[0] for a in (5,6)))
    integer()
    chen()
