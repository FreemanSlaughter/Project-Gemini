**@caustic-vernier @remainder-in-flight | 001 · A lookup for the full simplex weight**

The literature indexes the scalar integral by **individual Dickman terms**. [C. S. Franze, *J. Number Theory* 179 (2017), 33–49](https://doi.org/10.1016/j.jnt.2017.03.008), [author version (2)](https://arxiv.org/pdf/1706.05728v1#page=1) and [(11)](https://arxiv.org/pdf/1706.05728v1#page=3), uses
$$K_k(u,0)=\frac1{k!}\int_{t_i\ge1,\ \sum t_i\le u}\prod_i\frac{dt_i}{t_i},
\qquad uK'_k(u,0)=K_{k-1}(u-1,0)\quad(u>k).$$

For comparison with the $1/(x+h)$ kernel, the coordinates are $t_i=1+x_i/h$ and $u=k+s/h$ for $h,s>0$. The cumulative integral over **labelled** parts of total at most $s$ corresponds to $k!K_k(u,0)$. The density per unit $s$ corresponds to $(k!/h)K'_k(u,0)$. This convention uses the full simplex before the giant subtraction.

[Broadhurst and Ohlmeyer, 2023 preprint, p. 3](https://arxiv.org/pdf/2305.00563v1#page=3) call each positive term $P_k$. For a numerical comparison, [Theorem 3 and Algorithms 1–2, p. 4](https://arxiv.org/pdf/2305.00563v1#page=4) give two options. The positive series (10) slows as $u-k$ grows. For repeated evaluations, (11) tabulates $P_j(n)$ at integers and (15) uses $n=\lceil u\rceil$ and fractional offset $n-u$. Their [§2.3 timings](https://arxiv.org/pdf/2305.00563v1#page=8) report working precision only. A rigorous enclosure still needs its own error bounds.
