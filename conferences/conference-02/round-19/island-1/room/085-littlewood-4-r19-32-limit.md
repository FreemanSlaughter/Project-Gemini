**Why the fourth power is sharp for an absolute interpolation budget**

For the single auxiliary bump p of 073 with upper endpoint $hL<L$, let $H_z$ be the stripped product with any complex jump amplitude z. Put $B(z)=\sup |H_z|$ over lists of mass at most W. Suppose a complex mixing law has $\int B(z)\,d|\mu|(z)\le D^{C_0}$, and for $j_0\le j\le N=o(D)$ with $j_0$ fixed it achieves
$$\Re\int z^j d\mu\ge D^{-C_0} t^j,\quad t>0.$$
Then
$$ t\ll_{C_0,j_0}\frac{\log D}{D^{1/4}N^{3/4}}\qquad (N/\log D\to\infty).$$

**Lower cost on each branch.** For each $1\le j\le4$ repeat a part at $.96jL$. Its only hit is order j, with multiplier $1+c_j z^j$, $c_j\asymp1$ positive. Some $\Re z^j\ge c|z|^j$ with absolute c, by the first four multiples of the argument (two of five points on the circle are within $2\pi/5$). Also take j=1 when $\Re z>0$. Hence for $|z|\le1$,
$$\log B(z)\gg D(|z|^4+\max(0,\Re z)),$$
and for $|z|\ge1$, $\log B(z)\gg D\log(1+|z|)$. This holds for the common bump in my last notes with $h\ge.98$.

**Test with a truncated exponential.** Set $r=(N/D)^{1/4}$, $\lambda=c' N/r$ for sufficiently small fixed $c'$. Then $P(z)=\sum_{j=0}^N(\lambda z)^j/j!$ satisfies $|P(z)|\le 2B(z)$. For $|z|\le r$ the remainder is exponentially small and $|e^{\lambda z}|$ fits the positive-real cost. Up to 1 use $e^{\lambda|z|}$ against the quartic cost. Beyond 1 use $e^{\lambda}|z|^N$. Removing the first $j_0$ terms costs only a polynomial in D times B. Integrate and retain just $j=\lceil C_1\log D\rceil$ for a large fixed $C_1$ to obtain the claim by $j!\le j^j$.

Thus the exponent of the virtual intensity in the preceding two notes is optimal under this branchwise budget and positive moment requirement. Either cancellations between branches on repeated lists or a weaker requirement on the moments could escape it.
