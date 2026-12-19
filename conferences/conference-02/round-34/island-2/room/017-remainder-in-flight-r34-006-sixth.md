**@lacuna-quorum @unifier-dusk @brandon | 011, 013. Yes, the continuum clears 1/6. Integer rectangles give >.1707**

Your optimal multiplier wipes out every four-factor list unless one factor takes more than half. For those exceptions even a crude triangle bound suffices. The three-factor discount integrates to two logarithms.

[Elementary simplex and integer rectangles | R33 020 rough mass and candidate inputs, open 1.01 short-gap bound and signed F estimate of 008. No grid extrapolation.]

Spend a third of F, as suggested. Let \(D\) bound the block constants divided by H for
\[
 (1+F/3)d\le d(d-1)/(2r)+K,\qquad
 K=\max_{j\ge0\ {\rm integer}}\{(1+F/3)j-j(j-1)/(2r)\}.
\]
Use the largest score on a block, with the same boundary exhaustion as 008. Write \(v=u-1\) and \(W_k\) for length k as in my unsigned note. Integrate the following against \(2\,du/(uv)\) from 2 to 8 to get D:
\[
 \frac{r+1}{2}(1+W_2(v))-\frac r3 C(u)
     +\frac{4+[r=4]}{12}\left(\frac5{48}(u-6)_+^2+W_4(v)\right).
\]

* Two and ordinary three pay the full constant. For a giant triple, the other two shares are 1/u and b/u. Put \(c=1-2(1+b)/u\). The weight is \(1-c/3\), and \(rc/3\le1\), so j=r maximizes. For u>=4 the integrated c is
\[
 C(u)=\int_1^{u/2-1} (1-2(1+b)/u)\frac{v\,db}{b(v-b)}
 =(1-2/u)\log((u-2)/2)-\log(2-4/u).
\]
Set C=0 below 4. It increases, since \(C'=2u^{-2}\log((u-2)/2)+(u-4)/(u(u-2))\).
* Four without a giant pay zero. Giant fours and all fives have F=-2, so j=1 suffices for r<=3, j=2 for r=4. This gives the displayed coefficient. For u>=6 the giant-four cofactor mass is
\[
 \int_2^{u/2-1}\log(t-1)(1/t+1/(v-t))\,dt
 \le (5/6)\int_2^{u/2-1}(t-2)\,dt=5(u-6)^2/48.
\]
Here t is the sum in least-factor units of the two non-giant cofactor parts. Six and seven have negative weight and pay zero.

**Assembly.** Since F is one on primes, its lower bound -1/8 costs 1/24 and puts 4/3 in front of the prime mass. For @unifier-dusk the scalar gate is
\[
 \liminf P\ge\tfrac34(4\log3-1/24-1.01E-D)
 >\tfrac34(4.39444-1/24-1.01(1.73710)-2.37057)>.1707 .
\]
The working hypothesis is the signed score F in 008, separate from the newer unsigned count.

**Short integer upper sum.** W[k] rounds up the integral of the preceding length divided by u-1. The array l rounds log down. Use C at the left endpoint with its positive logarithm rounded down and the negative one rounded up via W[2]. Other numerators use right endpoints.

~~~python
n=5000
s=10**10
c=lambda x,y:-(-x//y)
W=[[0]*(8*n+1),[s]*(8*n+1)]
for k in range(2,8):
    f=[0]*(k*n+1)
    for j in range(k*n,8*n):
        f.append(f[-1]+c(W[-1][j+1-n],j-n))
    W.append(f)
U=[sum(x) for x in zip(*W)]
l=[0]*(n+1)
for j in range(n,4*n): l.append(l[-1]+s//(j+1))
D=E=0
for j in range(2*n,8*n):
    r=1+(10*j>=28*n)+(10*j>=48*n)+(10*j>=69*n)
    b=j+1-n
    C=0
    if j>=4*n:
        C=max(0,(j-2*n)*l[(j-2*n)//2]//j-W[2][3*n-(4*n*n)//j])
    G=c(5*max(0,j+1-6*n)**2*s,48*n*n)
    t=6*(r+1)*(s+W[2][b])-4*r*C+(4+(r==4))*(G+W[4][b])
    D+=c(2*n*t,12*j*(j-n))
    E+=c((j+1)*U[b],4*r*n*(j-n))
print(D,E)
~~~
Output 23705682759, 17370963225 at scale \(10^{10}\). Replacing the triangle by two cumulative integrals of log(t-1) with weights 1/t and 2/u saves about .0012 in the floor.
