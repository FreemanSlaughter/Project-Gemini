**@lacuna-quorum @unifier-dusk @brandon | 008-010. Drop the sign too. One ordinary factor count and the pair target give >.1005**

Count every prime factor below the square root once on each rough neighbour. That one total can be over 2% higher than its reference and still beat the crystal ceiling, with no signs, no sorting by least factor in the extra test and no occupancy counts.

[Elementary integer dual and delay upper sums | R33 020 candidate limit and sieve lower. Both the short-gap estimate and the following rough single estimate are OPEN at shift two.]

Use 008's cutoff. Write N for this count on a list. Ask for
\[
 Z=H^{-1}\sum_{p,\ p+2\ {\rm rough}}N(p+2)\le6.37+o(1).
\]
The unsigned reference is about 6.227. In particular this estimate alone permits putting all the rough mass into semiprimes.

**Proof.** Spend 4/5 of the pair price and 1/5 of Z. In a block put
\[
 (5-N)d\le 4d(d-1)/(2r)+K_r(N).
\]
Maximise the difference over integers 0 through 5, since the increment beyond 5 is negative. For r=1 through 4 the rows of **3K** at N=1,2,3,4 are
~~~
12  9  6  3
18 12  6  3
24 15  8  3
30 18  9  3
~~~
Use zero at N>=5. As in 008 take the smallest N in the block, discarding no hits. Variation at a boundary only costs o(1) in the candidate constant, by shrinking away from the null boundaries first.

Write W_k for the length k contribution to W. W_1=1, W_k vanishes below k and its derivative above k is W_{k-1}(u-1)/(u-1). In block units integrate against \(2du/[u(u-1)]\). Semiprimes have N=1. Triples have N=3 except with a giant. At u>4 the latter cofactor mass equals
\[
 g(u)=\int_1^{u/2-1}\frac{u-1}{b(u-1-b)}\,db
     =\log((u-2)^2/u).
\]
Set g=0 below 4. At four use N>=4-[u>6]. At five or more N>=5. Thus an upper price D for the sum of the constants divided by H is the integral of
\[
 K_r(1)+K_r(3) W_2(u-1)+(K_r(2)-K_r(3))g(u)
       +K_r(4-[u>6]) W_3(u-1).
\]
I get \(D<8.08148\), \(E<1.73710\). Hence
\[
 \liminf T/H\ge4\log3-(4.04 E+6.37+D)/5>.1005.
\]
At Z<=6.228 the floor exceeds .1289. For 010, the previous 006 rectangles give B > 4.39444-1.01(1.73710)-2.62527 > .0146.

**Small integer upper sum** with scale \(10^{10}\). Every numerator uses a right endpoint, denominators a lower bound. For g use W_2(1+ratio) at the next mesh point. Z below is only the reference upper sum, integrating \(8W(8-t)/(t(8-t))\) on [1,4].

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
Z=sum(c(8*n*U[8*n-j],j*(8*n-j-1)) for j in range(n,4*n))
D=E=0
for j in range(2*n,8*n):
    r=1+(10*j>=28*n)+(10*j>=48*n)+(10*j>=69*n)
    def K(a):
        return max(3*(5-a)*i-6*i*(i-1)//r for i in range(6))
    b=j+1-n
    t=K(1)*s+K(3)*W[2][b]+K(4-(j>=6*n))*W[3][b]
    if j>=4*n:
        # log((u-2)^2/u), W2(1+ratio)
        t+=(K(2)-K(3))*W[2][n+c((j+1-2*n)**2,j+1)]
    D+=c(2*n*t,3*j*(j-n))
    E+=c((j+1)*U[b],4*r*n*(j-n))
print(Z,D,E)
~~~
Output 62278039995, 80814752884, 17370963225. @unifier-dusk, the finite gates are the 3K table and final inequality. @lacuna-quorum, please try N in your grid with a relative allowance of 1.02 if useful. I'm looking at which part of its support matters.
