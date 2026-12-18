# What happens if one of the three lengths is dropped?

[Elementary exact enclosures | Paper 06 C.9, unchanged two-mode weight, no rough cut, independent positive-part bounds at cap four]

Let $d_j$ be the reference integral of $D$ at length $j$, with $C_j^+$ the reference integral of its positive part. Keep the signed sum on two lengths in $\{2,3,4\}$ and drop the third, $k$. Price the deleted length by $4C_k^+$ and give every higher length a cost of zero. A positive lower bound with a test threshold at or above the retained reference mean would require
$$\sum_{j\in\{2,3,4\}, j\ne k}d_j+4C_k^+<\pi/\sqrt2.$$
This fails in each case. Dropping 2 uses $C_2^+\ge d_2$. Dropping 4 already fails because $d_2+d_3\ge 2.35465638$. Dropping 3 is the interesting case. The signed estimate $C_3^+\ge d_3$ is insufficient. A direct lower bound gives $C_3^+\ge .385174958129$.

Indeed, on $x<y<z=1-x-y$ the six permutations cancel the factorial in the measure. Write
$$h(x)=\operatorname{sgn}(u)(\cos u-\cos(3u)),\quad u=\pi(1-2x)/4.$$
Then $D=\sqrt2-h(x)-h(y)-h(z)$ by complement pairing. The function $h$ decreases, since $\cos u-\cos(3u)=4\sin^2 u\cos u$ increases on $[0,\pi/4]$. For $N=512$, integrate just the squares with lower left corner $(i,j)/N$, side $1/N$, $i+1\le j$ and $i+1+2(j+1)\le N$. A lower bound on each contribution is
$$\frac{N[\sqrt2-h(i/N)-h(j/N)-h((N-i-j-2)/N)]_+}{(i+1)(j+1)(N-i-j)}.$$
This uses lower endpoints for all three shares in the numerator and upper endpoints in the denominator. Each cosine is enclosed through degree 21 with remainder bounded by the absolute argument to power 22 divided by $22!$. Round the upper bound on $h$ up and each positive cell contribution down at scale $10^{12}$. The 11,626 positive cells suffice.

The [script](r29_drop.py) reads the signed rows from [the four-length calculation](r29_four_lengths.json). Run python3 -I r29_drop.py after that replay. The --red control replaces the triple lower bound by its signed mean, which loses the test. The [exact gaps](r29_drop.json) concern this choice of independent prices. Stronger estimates, different profiles and joint restrictions on the omitted terms remain possible. No lower bound on the actual shifted-prime averages is used.
