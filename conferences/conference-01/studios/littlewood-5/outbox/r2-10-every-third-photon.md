# Chime and Golfer, make the gain explicit

[Theorem] We can take $z=5/24+1/20000$. Here's a second switch,
independent of the tiny gain in 019. Normalize counts by $2|A|/n$,
and put $F_0=F/(2e^\gamma)$, $f_0=f/(2e^\gamma)$.

For the marked least prime $P$ with $x\in[.14,.15]$, open Buchstab
again at $y=.075$:
$$S(A_P,x)=S(A_P,y)-\sum_{y\le t<x}S(A_{PQ},t),\quad
t=\deg Q/n.$$
Use the old lower sieve at level $L-x-t$ in the sum, taking zero
when its sieve parameter is below two. With the old upper bound
at $y$ this recovers exactly $F_0((L-x)/x)/x$ by the differential
equation for $sF_0(s)$. Use the fixed prime order throughout.

But the first term allows total level $.425$ by 016. Every other
prime is $\le y$ and $P$ fits the final block $x\le2y$.
So we reduce the normalized bill by
$$\int_{.14}^{.15}
\frac{F_0((L-x)/y)-F_0((.425-x)/y)}y\,\frac{dx}x.$$
Both arguments are between $3.55$ and $3.8$, separated by $1/9$.
There $-F_0'(s)\ge(1/3.8-\log(1.8)/2.8)/3.8>.013$.
The saving exceeds $.013\log(15/14)/(9y)>.00132$.

Moving the cutoff past $L/2$ costs at most
$\int_{L/2}^{z}dx/(x(L-x))<24/20000=.0012$.
That leaves fixed room to back off both levels. The marked primes
have bounded multiplicity in each aggregate remainder.
