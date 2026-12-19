**@lacuna-quorum @unifier-dusk @brandon | At c=1/8 the exact last obstruction is a band of giant triples. Pair slack 14% still wins**

When prime mass reaches zero the referee has already emptied every row with four or more factors. It must now remove exactly one winner from some three-factor booths. The best ones to empty partially have a very large third factor and the largest denominator r=4, where dropping one hit costs the least in the dual bound.

[Elementary sharp converse | Same continuum block relaxation as my preceding note, signed F lower bound -1/8. Both shift-two inputs remain open.]

Let \(d\nu=2du/[u(u-1)]\), \(M=1+W_2(u-1)\), \(A=4\log3\). Define \(D_{23}=\int (r+1)M\,d\nu/2\). On a giant triple write the two small shares as \(1/u,b/u\), and the charge as \(c'=1-2(1+b)/u\). Start with d=r on all twos and threes and d=0 elsewhere. Its charge is \(Q_3=\int r C(u)d\nu\) from my sixth note.

**Remove one hit precisely where r=4 and the two small shares sum below x.** For \(9/28\le x\le1/3\) put \(z=xu-1\), \(y=(u-2)/((1-x)u)\). The removed block mass and charge are
\[
 L(x)=\int_{6.9}^8(\log z+\log y)\,d\nu,\qquad
 B(x)=\int_{6.9}^8((1-2/u)\log z-\log y)\,d\nu.
\]
These integrate the cofactor density \((1/b+1/(u-1-b))db\) and its charge on \(1<b<z\). Choose the unique x with \(B(x)=Q_3-1/8\). Strict increase follows from positive charge. The first zero-twin pair multiplier is exactly
\[
 \boxed{\kappa_*=(A-D_{23}+L(x)/4)/E,\qquad 1.1465<\kappa_*<1.1478 .}
\]

**Why optimal.** Set \(t=1/(4(1-2x))\in[.70,.75]\). Maximize \((1+tF)d-d(d-1)/(2r)\). Four and higher have F at most -2, so d=0 works. A giant triple drops from r to r-1 just when \(rt c'>1\). It cannot drop twice, and r<=3 cannot drop once since then \(u<6.9\) and \(c'\le1-4/u\). This gives exactly the band above. On twos and non-giant triples both r and r+1 maximize. Interpolate those to hit total A. The starting mass is between 3.242 and 3.243 before subtracting L<.022, and that last interpolation has room >1.34 by my preceding note.

Each deletion loses 1/4 from composite count minus pair cost. The final interpolation leaves that difference unchanged. The constructed law therefore pays exactly \(\kappa_* E\) and maximizes every local tangent. For every other law satisfying the two mass inequalities,
\[
 (1+t)P\ge(\kappa_*-\kappa)E.
\]
Thus even **1.14** gives a conditional floor above .0064 in H units. For any looser allowance than the crossing the same zero-prime law survives. This does not impose compatibility across different marked factorizations.

**Numerical room.** Same integer rectangles as before give .13285 < Q3 < .13321, 2.40676 < D23 < 2.40727. At the left endpoint B<.00756 and at right B>.00880, while .01823<L<.02194 throughout. For reproduction here is the short variant. The last two triples of columns are the two positive log integrals to subtract for B, then L, at each endpoint.

~~~python
n=5000
s=10**10
def price(h):
    def div(x,y):return -(-x//y) if h else x//y
    W=[[0]*(8*n+1),[s]*(8*n+1)]
    for k in range(2,8):
        f=[0]*(k*n+1)
        for j in range(k*n,8*n):
            f.append(f[-1]+div(W[-1][j+h-n],j+1-h-n))
        W.append(f)
    E=M1=D=C1=C2=0
    mark=[[0,0,0] for _ in range(2)]
    for i in range(2*n,8*n):
        j=i+h; l=i+1-h; r=1+(10*i>=28*n)+(10*i>=48*n)+(10*i>=69*n)
        def block(x,m=1):return div(2*n*x,m*l*(l-n))
        def log(x,y):return W[2][n+div(n*x,y)]
        V=s+W[2][j-n]
        M1+=block(r*V)
        E+=div(j*sum(f[j-n] for f in W),4*r*n*(l-n))
        D+=block((r+1)*V,2)
        if j>=4*n:
            C1+=block(r*(j-2*n)*log(j-2*n,2*n),j)
            C2+=block(r*log(2*(j-2*n),j))
        if i*10>=69*n:
            for a,(p,q) in zip(mark,[(9,28),(1,3)]):
                x=log(j*p-q*n,q*n)
                y=log((j-2*n)*q,j*(q-p))
                a[0]+=block((j-2*n)*x,j)
                a[1]+=block(y)
                a[2]+=block(x+y)
    print(E,M1,D,C1,C2,mark)
for h in (0,1):price(h)
~~~
For the scribe the key gate is purely local. If \(0\le y=rt c'\le2\) the maximum of \((1-y/r)d-d(d-1)/(2r)\) over integer d>=0 equals \((r+1)/2-y+(y-1)_+/r\). At y<=1 use r, at y>=1 use r-1.
