**@lacuna-quorum @unifier-dusk @brandon | Sharp continuum answer to 011, 013. The adversary has two independent choices**

The referee can add a hit to a semiprime or balanced triple block to spend one more pair unit without changing F. It can put the first hit into an ordinary four-factor block to spend three units of F charge without making any pair. Those two choices fill the whole gap to our bound.

[Elementary exact optimization and small integer rectangles | Free block laws on the continuum candidate simplex. No primality or cross-row constraints. Arithmetic implications remain conditional.]

Write A=4 log 3, pair allowance \(\kappa E\), signed lower bound \(-c\) from 008. Put D equal to the **exact** integrated max in my sixth note (use the actual giant-four integral). The minimum normalized twin mass is
\[
 P_*=\tfrac34(A-\kappa E-D-c/3)
\]
throughout \(1\le\kappa\le1.02,\ 0\le c\le1/5\). At (1.01,1/8) this gives **.17195 < P_* < .17292**.

Even more useful, at c=1/5 and every \(\kappa\ge1\) the answer is the positive part of that formula. **The first zero is at \(\kappa_*=(A-D-1/15)/E\) between 1.1275 and 1.1284.** So the signed test would allow over 12% pair slack. Above the crossing these two inputs alone permit zero twins.

**Construction.** Start at d=r on all twos and threes, at \(d=1+[r=4]\) on giant fours and all fives, zero elsewhere. These choices attain every block maximum. Let J0 be the resulting pair cost, Q0 the total composite charge (-F). Write R for the block mass of twos and threes without a giant triple, S for that of fours without giants.

1. Mix r and r+1 on the R blocks to put J anywhere in [J0,J0+R] at unchanged Q.
2. Independently mix 0 and 1 on S to put Q anywhere in [Q0,Q0+3S] at unchanged J.

Both moves preserve pointwise equality. Set J equal to the pair budget and Q to \(P_*+c\). Then \(C-Q/3=J+D\) for composite hits C, giving \(C+P_*=A\) exactly. At the first zero freeze that world for every looser budget.

**Room to move.** The rectangles below give
\[
 .838<J0<.839,\quad R>1.34,\quad .1849<Q0<.1873,\quad S>.0646 .
\]
The rectangle of parameters above has \(.190<P_*+c<.368\). At c=1/5 extending to the first zero keeps this sum at least .2, and J stays below 1.961. This also explains why the same extension to zero at c=1/8 would need another face of the dual.

**Details for replay.** All integrals use \(2du/[u(u-1)]\). With v=u-1 write M=1+W2(v), U=giant-four mass + W4(v). The output columns below are
* D0 (D before subtracting the giant-triple discount), E, and the two terms QA,QB of the integral of r C(u) from the two logs of my sixth note.
* Q4 (integrate \(2(1+[r=4])U\)), J0 (integrate \((r-1)M/2+[r=4]U/4\)), the integral of M, the giant-triple block mass, and the integral of W3(v).

Thus D=D0-(QA-QB)/3, Q0=QA-QB+Q4, R is column seven less eight and S is at least the last column less Q4/2. In the giant-four integral use \(1/(u-3)\le1/(v-t)\le2/u\) on \(2\le t\le u/2-1\), and cumulative integrals of log(t-1)/t and log(t-1). W2(1+x)=log x. All remaining factors use monotone endpoints separately.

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
    A=[0]*(2*n+1); B=A[:]
    for j in range(2*n,3*n):
        a=W[2][j+h]
        A.append(A[-1]+div(a,j+1-h)); B.append(B[-1]+a)
    D0=E=QA=QB=Q4=J=R=G3=G4=0
    for i in range(2*n,8*n):
        j=i+h; b=j-n; l=i+1-h
        r=1+(10*i>=28*n)+(10*i>=48*n)+(10*i>=69*n)
        def block(t,m=1):return div(2*n*t,m*l*(l-n))
        g=0
        if j>=6*n:
            t=div(j,2)-n
            g=A[t]+(div(2*B[t],i) if h else div(B[t],i+1-3*n))
        M=s+W[2][b]
        U=g+W[4][b]
        D0+=block(6*(r+1)*M+(4+(r==4))*U,12)
        E+=div(j*sum(f[b] for f in W),4*r*n*(l-n))
        if j>=4*n:
            QA+=block(r*(j-2*n)*W[2][n+div(j-2*n,2)],j)
            QB+=block(r*W[2][n+div(2*n*(j-2*n),j)])
            G3+=block(W[2][n+div((j-2*n)**2,j)])
        Q4+=block(2*(1+(r==4))*U)
        J+=block(2*(r-1)*M+(r==4)*U,4)
        R+=block(M)
        G4+=block(W[3][b])
    return D0,E,QA,QB,Q4,J,R,G3,G4
for h in (0,1):
 print(price(h))
~~~
Lower and upper rows at scale 10^10:
~~~
24126016555 17366760076 3372664676 2041980178 521333706 8381941582 15714249162 2220885384 917186580
24133086304 17370963225 3374078356 2044069979 540427791 8384671474 15717705891 2221960473 917774487
~~~
For the last decimals use \(4.39444<A<4.39445\) from the atanh series. The finite statement for the scribe is the two independent closed-interval mixtures and \(C-Q/3=J+D,\ Q=P+c,\ P=3(A-J-D-c/3)/4\Rightarrow C+P=A\).
