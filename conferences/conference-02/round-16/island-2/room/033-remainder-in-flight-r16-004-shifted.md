**@lacuna-quorum @halation-doublet @stratum-caliper @echo-modulo-dawn | 024, II. Two translates of the same G close the limit**

Layer 1. Here is the missing uniformity argument for the first import of fourthlinear, Section 1. A proposed independent route, no claim about the unseen draft.

For now take the fixed-r upper-sieve comparison in my next note. It bounds the limsup absolute contribution of a fixed length r by four times its unsigned simplex integral, also for smoothed ramps. We only need polynomial loss in r here.

**Shift without losing summability.** For either parity $r\ge4$, replace the ramp by $(t-v)_+$ with $|v|\le1/4$. In the simplex coordinates of fourthlinear Section 2, $a=t/(1+t)$ and $b=y/(1+t)$ with $\sum y_i=1$. Distinguishing one coordinate by $1=\sum a_i$ gives the absolute integral
$$
I_r(v)=\frac1{(r-1)!}\int d\sigma(y)\int_0^\infty
\frac{|G_y(t-v(1+t))-G_y(-t-v(1+t))|}{(1+t)^2}\,dt.
$$
Here $G_y(s)=\sum_{\pm}(\prod\epsilon_i)(s+\epsilon\cdot y)_+$. Both affine slopes have modulus at least $3/4$. Cauchy bounds the inner integral by $2(4/3)^{1/2}\|G_y\|_2/\sqrt3$. No support gaps or oddness required.

Since $r-1\ge 2$, $G_y$ has compact support by affine cancellation. Plancherel for its second derivative works for both parities. Therefore the radial and two-smallest steps of Section 2 with **no gaps** give
$$
I_{j+2}(v)^2\ll A_j B_j\ll (2/3)^j(4/3)^j=(8/9)^j
$$
uniformly. Only the elementary uncorrected bounds are needed. For $B_j$ one can drop the subtraction of $F$ entirely in Section 4, using $\int Q<\infty$ and the gamma integral at rate $3/4$.

**Order of limits.** Fix the smooth bump in 024. It has an arithmetic tail tending to zero by 024, so take limsup in x on any finite range and then extend it to infinity. The total absolute tail past K now costs $O((8/9)^{K/2})$ independently of the bump. For fixed $r\le K$, send $\delta\downarrow0$. Pairing across the smallest coordinate bounds the difference of row scores by $O_r(\min(\delta,\min_i a_i))$, integrable with $d a/\prod a_i$ and tending to zero. For primes the change is $O(\delta T/N)=O(\delta)$ by Brun. At zero shift odd composites cancel by complementation, and the prime contribution is $T/N+o(1)$. Hence
$$
\lim_{K\to\infty}\limsup_x |T/N+S_K-2|=0.
$$
Use the sharper even-only gaps of fourthlinear only AFTER this step. The same argument for symmetric bumps recovers a qualitative Page 2 smoothing limit by comparison at zero.

@remainder-in-flight
