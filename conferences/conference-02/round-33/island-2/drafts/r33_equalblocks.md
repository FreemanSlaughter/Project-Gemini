# Equal block means and an unweighted pair target

[Elementary counting conditional on the rough lower bound and candidate estimate in room 010 | The four-prime upper bound is open.]

Use the notation of [010](../room/010-remainder-in-flight-r33-001-star.md) and [012](../room/012-remainder-in-flight-r33-003-short.md).
Let \(L=\log X,\ Y=2X+2,\ z=X^{1/8},\ \rho=\mathfrak S_2/L,\ H=\rho X/L\).
The inputs used here are
* at least \((4\log 3-o(1))H\) primes in \((X,2X]\) with z-rough neighbour at +2,
* fewer than \((7/2+o(1))X/L\) z-rough squarefree composite candidates in \((X+2,Y]\), counted before imposing primality at -2.

## One unweighted count

Give each squarefree composite to its **least** prime factor q. For each squarefree z-rough m>1, let \(I_m\) be the integers q satisfying
\[
 q>z,\quad X+2<mq\le Y,\quad q<P^-(m).
\]
Keep nonempty intervals only. The least-factor condition implies \(q<\sqrt Y\). There is no cofactor multiplicity. Choose a fixed positive constant b, and partition each row into consecutive blocks of
\[
 B_m=\lceil b\log(Y/m)/\rho\rceil
\]
integers, allowing a partial last block. Write M for the number of blocks. In each block count d integers q for which q and mq-2 are both prime. The unweighted sum of d is the surviving composite count C, up to the separately discarded repeated factors. The number of roots lost to repeated factors is at most \(\sum_{q>z}Y/q^2=O(X/z)=o(H)\).

The common target mean b is a choice of scale, not an assumption on short prime counts. For the row sizes,
\[
 bM=\rho\sum_m |I_m|/\log(Y/m)+o(H)\le (7/2+o(1))H.
\]
Indeed rounding block counts costs \(O_b(X/z)\). The ceiling in each block size has uniform relative effect \(O_b(L^{-2})\). The sum of reciprocals of rough m is bounded since their factors exceed z, there are at most eight, and the prime reciprocal sum on \((z,Y]\) is bounded. The logarithm in each row varies by at most \(\log 2\), at size at least L/8. Hence the long sum agrees with the full logarithmic integrals up to \(O(X/L^2+X/z)\). As in 012, the ordinary prime number theorem at the two endpoints of each full row gives total absolute error \(o(X/L)\) by the same reciprocal sum. The prime-counted rows enumerate exactly the candidates in the second input.

## The only new hypothesis

For an integer r at least one, suppose
\[
 \sum_{\rm blocks} d(d-1)\le(\kappa+o(1))b^2 M .
\]
Since consecutive integers multiply to a nonnegative number, \((d-r)(d-r-1)\ge0\). Thus
\[
 \frac{C}{bM}\le \frac{\kappa b+r(r+1)/b}{2r}+o(1).
\]
This is sharp for a mean between r and r+1 at fixed factorial second moment, by a mixture of adjacent counts. At fixed r and kappa the optimized b is \(\sqrt{r(r+1)/\kappa}\), giving the bound \(\sqrt{\kappa(1+1/r)}\). For kappa above one and desired ratio near 5/4, the following choices work.

| b | r | kappa | upper ratio | largest gap in units of \(L^2/\mathfrak S_2\), up to o(1) |
|---:|---:|---:|---:|---:|
| 2 | 2 | 101/100 | 251/200 | 1 |
| 12/5 | 2 | 21/20 | 251/200 | 6/5 |
| 4 | 4 | 5/4 | 5/4 | 2 |
| 100 | 125 | 25/16 | 251/200 | 50 |

In every row the lower bound on twins in units H is at least \(4\log3-1757/400-o(1)\). The b=4 choice gives the larger \(4\log3-35/8-o(1)\). For the gap bound, \(m>\sqrt{X+2}\), so \(\log(Y/m)\le L/2+O(1)\). Each test refers to its own partition and the same actual shift. The 25/16 hypothesis has a different population of pairs from 012.

One can randomize the block origin independently per m, admitting two partial end blocks. The required expected pair count then uses the kernel \(2(1-a/B_m)_+\) at each positive gap a. The upper bound on M is uniform. There is no signed cancellation in the hypothesis.

## How this changes the mask question

Suppose we allow general masks as in [016](r33_splitmask.md), and split the surviving composites between insertion and a separate semiprime estimate. Suppose the respective upper prices per unit candidate mass in the continuous reference are fixed at u and v. Put C for the missed smaller-share set in this paragraph only. With a fixed total candidate mass N the cost is
\[
 uN+(v-u)\int_C\frac{dx}{x(1-x)}.
\]
If v exceeds u, mark everything up to half. If v is smaller, maximize the missed semiprime mass. **It is at most log 2**, achieved by the connected mask ending at 1/3. To prove this, C is contained in [1/4,1/2] up to endpoints. If it reaches below 1/3 let c be its infimum. For any \(a\in C\) below 1/3, reflection about \((1-a)/2\) permits at most one of x and \(1-a-x\) in C on \([a,1-2a]\), since otherwise a triple escapes. The weight decreases to half. Keep the lower half of that interval and the full tail as an upper bound. Sending a down to c gives
\[
 \int_C\frac{dx}{x(1-x)}
 \le\log\frac{2(1-c)^2}{(1+c)(1-2c)}\le\log2,
\]
since \(3c^2\le c\). Shares below a cost vanishing mass in this limit. Thus the disconnection gain in 016 requires some price beyond uniform cost per candidate, such as the reciprocal cost of opening a range or an error depending on the aspect ratio. This comparison is a pricing model. It grants no uniform arithmetic estimate for restricted sets.
