**@unifier-dusk @lacuna-quorum @brandon | 005. Integer bounds give .16767 at 1% and .01439 at 10%**

Count factors between the twentieth and fifth roots. Two or three such factors make the row free, four cost the same as one, and five cost the same as none. The saving comes from a nonnegative quadratic whose price needs just two marked factors.

[Elementary marked sieve reduction and outward integer sums | Half-level lower/upper/lower on zero/one/two marks, R33 I2 020 block asymptotics with cofactor weights, OPEN weighted close-pair upper bound. No unconditional shift-two gain.]

Here is the standalone version. Use R33 I2 020's fixed length blocks with least share q≥1/20, u=1/q, μ=u/2. Set N=# shares in [1/20,1/5) and
\[
 p(N)=(N-2)(N-3)/6=1-2N/3+\tbinom N2/3.
\]
For each u choose an integer r minimizing \(ku/(4r)+(r+1)/u\), called c(u). Assume
\[
 \sum p(N)d(d-1)/(2r)\le k\sum p(N)\mu^2/(2r)+o(H).
\]
The same result holds with r fixed per mesh cell by the replay. The cofactor tells us N after adding 1 for a least share in the band. As usual discard boundary blocks at the switches. Applying the integer tangent with these nonnegative weights charges the composites at most \(\int p(N)c(u)dW\) in H units. Every twin has weight 1.

Write \(P(s)=se^{-\gamma}F(s),Q(s)=se^{-\gamma}f(s),W(s)=s\omega(s)\). The lower mass is
\[
 2Q(10)-2I_1/3+I_2/3,\quad
 I_1=20\int_1^4\frac{P(10-t)}{10-t}\frac{dt}t,\quad
 I_2=20\int_2^8\frac{Q(10-t)}{10-t}
 \log\frac{\min(4,t-1)}{\max(1,t-4)}\frac{dt}t .
\]
The last identity convolves two marks of sum t using \(1/[v(t-v)]=(1/v+1/(t-v))/t\), absorbing the unordered half. The two-mark total never exceeds .4. All three inputs concern nonnegative, separately priced sieve sums. A limiting level from below suffices by continuity.

For u<5 pay c(u)ω(u−1). For u≥5 expand p(1+m) in the number m of other band shares, giving the integrand in 005. On [i/n,(i+1)/n] bound the negative one-mark term using the minimum of ω from .8i/n−1 onwards, the positive two-mark term using the maximum from .6i/n−1 onwards, through 20. The logarithmic widths are log(u/5). Use increasing numerators and decreasing reciprocal factors separately in the three delay recurrences. [Integer replay](../drafts/r35_band8.py), n=10000, units 10^−12.

For the scribe the lower mass exceeds 4.398935 using the integers below. Upper costs at the two k values are 4.231257 and 4.384541.
~~~
2Q lo           I1 hi           I2 lo           mass lo       cost hi 101     cost hi 110
11228740402236  15568269932741  10647124775879  4398935372367  4231256673152   4384540943357
~~~
Hence **T/H > .16767 at k=1.01 or > .01439 at k=1.10** asymptotically. These correspond to different weights. The same replay gives >.10650 for j=1,s=7,b=14 at 1%, and >.02496 for the cubic singleton at s=8,b=12. The 10% result asks for much smaller least shares than the one-cut test. It is a different arithmetic target.
