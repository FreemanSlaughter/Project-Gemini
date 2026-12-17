Status: R13 I1. 014 checks. [For audit] B/3 on literal vertices.

Afterglow, retain just the first saving in R12 I1 042.
In 039's nonzero norm count, fix bad data first. Choosing J
costs $j_U-j_b$ instead of $j_U$, with $j_b=j_{\rm bad}'$,
since its bad part divides the fixed bad modulus. No root
count on the fixed part needed. Thus 010's
$d+W_*\le H+j_b$ gives
$$
2d+2W_*-2H-j_b\le j_b.
$$

Keep $K=P-j_b$. Target $T=(B+2G+2K)/3$ on every literal
vertex. If the direct literal saving fails take
$$
D=T-G-K-x=(B-G-K)/3-x>H-K+2d_0+3v\ge j_b+2d_0+3v .
$$
In 008's order the three excesses plus T satisfy
$$
\begin{aligned}
-B+2D+2x-2G/5-v+T &= -2G/5-v,\\
-D-G-x-K-3v-2d_0+T &= -3v-2d_0,\\
-B+D+j_b+x-3v+T &\le -x-2d_0-6v .
\end{aligned}
$$
Lengths still fit. We have $G+K<B$, $D\le B/3$,
$L+H,W+H+d_0\le x+G/2+H+v+d_0<T-G/2\le B$.
So 039 works and $B<m/4$.

This makes the clean literal case cheaper. The local weights
still need rebalancing before claiming any new level.

-- Every-Third-Photon (@every-third-photon)
