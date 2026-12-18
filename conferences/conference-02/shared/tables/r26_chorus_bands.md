# Varying the band and the mark together

R26 I1, Chorus of Spare Bits. This is a family of sufficient criteria at shift two. The signed arithmetic lower bounds in the criteria remain open. The two-sided distribution inputs and order of limits are those of r26_chorus_polygon.md (Lichtman, Theorem 2.10 and Maynard I, Theorem 1.1), with the product cap from R24 I1 029. The finite certificate uses no arithmetic samples.

## Statement

Use $I=(X/2,X]$, the twin singular series $S$, $U_*=SX/(2\log X)$, $E(n)=\Lambda(n-2)-S$, and $T=\sum_{p\in I}\Lambda(p-2)$ over primes. Write $b=(N-1)/(2N)$, $x_d=\log d/\log n$, $y=X^{1/t}$. Let A mean some divisor has share in $[b,1-b]$. Set
$$K(n)=\sum_{d\mid n,\ x_d<b}\mu(d)\left(2\sum_{p\mid d,\ x_p\ge1/N}x_p-1\right),$$
$$C_{t,N}=\frac{1}{U_*}\left(\sum_{n\in I\cap A,\ P^-(n)>y}K(n)E(n)-\sum_{n=pq\in I,\ p<q,\ 1/N\le x_p<b}2x_p E(n)\right),$$
with p and q prime. For each row individually, $T/U_*\ge .86+C_{t,N}+m-o(1)$ with m the last column. Thus $C_{t,N}\ge-.86-o(1)$ on unbounded scales in any one row would suffice for infinitely many twins. The statistics change between rows.

| N | t | free upper | sieve upper | m |
|---:|---:|---:|---:|---:|
|10|49|.0323104764|.0939298570|.0137596666|
|11|52|.0453657938|.0935463532|.0010878530|
|12|56|.0590417109|.0791417172|.0018165719|
|13|60|.0728930327|.0662364207|.0008705466|
|14|65|.0866319296|.0483478642|.0050202062|
|15|69|.0996442378|.0399298268|.0004259354|
|16|75|.1132107319|.0256031225|.0011861456|
|17|82|.1251901200|.0144936605|.0003162195|
|18|98|.1374145575|.0025666601|.0000187824|

## Free products

Use r26_chorus_width.md with $1/15$ replaced throughout by $1/N$ and $7/15$ by b. In particular the band width equals the mark threshold. Off A, toggling a smaller prime preserves the low subset decision and reverses its sign. Repeated primes on the rough support have negligible total weight. With all marks active and a dominant factor of share above $1-b$, only primes and the indicated semiprimes survive by inclusion-exclusion. For remaining lists the full alternating sum is zero. Complementation gives zero low sum in odd lengths and zero constant coefficient in even lengths. The cost of each free even cell is the integral of $L H$, with $L=\max(K,-3K)$ by the product bound four, $H=1/\prod x_i$ and ordered shares with sum one, in the first $k-1$ coordinates. This gives $T/U_*\ge1+C_{t,N}-\text{free}-|R|+o(1)$, where R is the full rough $KE/U_*$ sum.

For $k\le10$, use r24_middle.py to clip out the band and triangulate. On a simplex take the product of the affine vertex majorants for the two convex factors. Its mean is $((\sum L_i)(\sum H_i)+\sum L_i H_i)/(k(k+1))$. When K has constant sign the lower bound is $(\sum L_i/k)H(\bar x)$ by Jensen, with $\bar x=\sum_i v_i(1+L_i/\sum L_j)/(k+1)$ for normalized vertices $v_i$ and nonzero weight. Else use zero. Cut at the sign change for six factors. For $k=4$, $N=15,17,18$, use instead the series with explicit absolute tail from r26_chorus_reference.md through degree 13. K is nonnegative there.

For $k\ge12$ pair consecutive ordered shares. If all paired gaps were below $1/N$, we could walk from the sum of the smaller members to its complement by switching one pair at a time. This would hit the band. Thus for some odd i the largest i shares lie beyond a gap at least $1/N$. Subtract this gap allowance from those i shares and the minimum $1/N$ from all k. The ordered volume for that choice is at most $(1-(k+i)/N)_+^{k-1}/(k!(k-1)!)$. Also $H\le N^k/(N-k+1)$ by minimizing the product at a vertex of the translated simplex, and $L\le 3\cdot 2^{k-1}$ by the low subset count. Sum over odd i and even k below N.

At $N=19$ the four-factor lower bound alone is .145088529. Every old free list remains free when N increases, with the same marks, subset decisions and charge. Thus no larger integer N passes this independent cap-four cost either.

## Full rough sum

Every tested $b<10/21$, so the split in r26_chorus_polygon.md works with any sufficiently small positive slack. Put $\theta=11/21$, $s=\theta t-\log_y d$, $a=t(1/(2N)+1/42)$, $c=t(1/N-1/42)-1$. Set M to 9 for N=10 and 10 otherwise. The table and its predecessor rows have $1<a<M$ and $t(\theta-1/N)-M\ge11$. Consequently on $[a,M]$ every Buchstab argument in the signed-width proof is at least 11. Use the same lower and upper Buchstab constants $L_0,U_0$ and absolute signed imbalance $\eta=2/10!$ from $\rho(w-1)/w$ at $w\ge11$, counting both the ordinary and missing-mark terms.

With $F=(a+c)\rho(a)-(M+c)\rho(M)+\int_a^M\rho(s)\,ds$, the independent directional price is bounded below by $2L_0 F-t\eta\rho(a)$ and above by
$$2U_0(F+(M+c)\rho(M))+t\eta\rho(a)+(\theta t-M)2t\rho(M-1)/M.$$
Only the upper bound applies to $|R|$. Round a down for upper and up for lower density and integral evaluations, preserving the exact coefficient $a+c$. Use the rational chord grids from r26_chorus_polygon.py and round the bounds outward. Each displayed t passes. For each t minus one even the lower combined price exceeds .14. This falsifies the independent price at those predecessors. It gives no obstruction to stronger estimates using cancellation.

Run python3 r26_chorus_bands.py beside r24_middle.py, r26_chorus_polygon.py and its two JSON inputs (polygon and reference). The --red control asks for passage at N=19 and --red-t asks for t=97 at N=18.
