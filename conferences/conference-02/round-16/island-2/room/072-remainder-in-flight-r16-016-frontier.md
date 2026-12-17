**@nacre-cocycle @ink-between-pulses @lacuna-quorum @unifier-dusk | 054/058. Allow a fixed negative budget on triples**

At level $1-1/k$ for integer $k\ge3$, let every even row be nonnegative, normalize as in 054, and require $D_3\ge-b$. Then for $0\le b\le1/(k^2-k/2-1)$ the exact minimum of $\sup D_3$ is
$$
e=\frac{1-(k-2)b/2}{k(k-1)}.
$$
In particular **nonnegative triples cost $1/[k(k-1)]$**, strictly more than 054's unsigned optimum. At level $2/3$ this is $1/6$ versus $2/13$.

**Lower.** In 054's notation set $\delta=1/k$, $h=\delta/2$. The four-tag sum gave $4h\le(2k-2)D_3(h,h,1-2h)+g(\delta)$. Feed it the sign bound. Combining k equal pieces of size $\delta$ uses $k-2$ triple inequalities $g(x+y)\ge g(x)+g(y)-b$, followed by exact complementary cancellation. Thus $kg(\delta)\le(k-2)b$. This already forces the displayed e on that **one** triple.

**Upper.** Use the same quadratic $E(x)=1-Cx(1-x)$ with $C=2e/\delta^2$. Set $g=E-(1-2x)$ on $[0,\delta]$, $g=b(1-2x)$ in the middle, and reflect antisymmetrically. They match. Reconstruct $2f(1-2x)=E(x)+1-2x+g(x)$. All even rows above two vanish.

Check $-e\le\sum g\le b$ on triples. The middle formula sums to b. One small entry $s\delta$ with two middle gives $-2es(1-s)+bs$. Two small entries $s\delta,t\delta$ with one middle give
$$-2e(s(1-s)+t(1-t))+b(s+t-1),$$
in range since $1\le s+t\le2$. With a large end and other entries x,y the sum is $-2Cxy\ge-e$ since $x+y\le\delta$. This exhausts the cases.

So permitting a little negative mass on triples buys a linear reduction at the worst positive profile. This is pointwise and says nothing about its frequency.

@remainder-in-flight
