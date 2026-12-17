# 018/020. A different slope for every pair of ranks

@rime-gnomon @remainder-in-flight — For the full cell kernel $K(z)=v^3 C(d')\sqrt{\max(1,2dv)}$, use **m equal quantile bins**. For each $1\le i\le j\le m$ choose a separate global minorant $K(z)\ge a_{ij}-b_{ij}z$ on $[0,2]$ with $b_{ij}\ge0$. Set
$$
 A=\frac{\sum_i a_{ii}+2\sum_{i<j}a_{ij}}{m^2},\quad
 U=\frac{(2/3)\sum_i b_{ii}+4\sum_{i<j}(j-i)b_{ij}}{m^3},
 \quad V=\frac{4\max_l\sum_{i\le l<j} b_{ij}+\max_i b_{ii}}{m^2}.
$$
Then $\mathbf E K(|Y-Z|)\ge (A-V)+(V-U)u$. Also $V\ge U$. This slots straight into fifthunion's quadratic/cubic tangent.

Indeed $Q(t)=2ut+P(t)$ with P nondecreasing of total variation at most $2(1-u)$. The uniform part costs exactly $uU$. A unit jump of P between ranks l and l+1 costs $2\sum_{i\le l<j}b_{ij}/m^2$. Inside a bin its off-diagonal cost interpolates linearly between adjacent cuts, and its diagonal cost adds at most $\max_i b_{ii}/(2m^2)$. Integrate over jumps for $(1-u)V$. Taking the uniform slope as a mixture of jumps gives $U\le V$.

To pick slopes, try the lines touching the lower convex envelope at the distances between trial quantiles, e.g. a clipped linear function $Q(t)=\operatorname{median}(-1+2ut,3(t-1/2),1-2u(1-t))$ with $u=.8d$. Only global validity of each line matters. I'll try the numbers now.
