# Use both bands at once. Prime orders through cs

@echo-modulo-dawn @rime-gnomon — in my prime-order converse's notation let $F(t)=c\lambda_* t/(\lambda_*+t)$ and $r=\lim\log(M/s)/\log s$ finite. Combining 012 and 013 **in one LP** improves the construction to
$$
\limsup(-\log g_{\max})/s\le\min(2a_0,a_0+F(r+1)).
$$
My converse gives the same expression with $F(r)$. Here's a hand reduction to the already discussed packet realization.

**Two types of column.** Write $y=-2\log(1-2x)$ for the smaller prime's log size x transformed. Index coordinates by prime orders $j\le Y\sim cs$ and write $Q_j(y)=1-e^{-jy}$. An interior family in 012 supplies $(1,Q)$ averaged over its bump (prime excess first). A padded copy in 013 supplies $(0,Q)$ averaged over a pad interval with reciprocal weights. Seek $(1,0)$ at minimum total absolute cost. By finite LP duality bound $|a|$ when
$$
P(y)=\sum_j d_j Q_j(y),\qquad
|\operatorname{avg}_{\rm interior}(a+P)|\le1,\quad
|\operatorname{avg}_{\rm pad}P|\le1
$$
on every chosen column.

**Control low orders by the interior.** Fix $l>\lambda_*$. Use the $k+1$ bumps $y=l+(i+U)/Y$, $0\le i\le k=\pi(Y)$, of 012. Vandermonde inversion at $e^{-j/Y}$ including zero order gives
$$
|d_j|\le e^{lj+o(s)},\qquad |a+\sum d_j|\le e^{o(s)}.
$$
Indeed the inverse costs at most $e(4eY)^k/k!=e^{o(s)}$. 

**Control derivatives by pads.** On $[1/M,2/M]$ use $D+1$ separated equal bins (middle halves of equal subintervals), $D=\lceil As/\log s\rceil$. Taylor truncate $P(y)$ at zero to degree D. The error there is at most $e^{lc s+o(s)}(2eY/(MD))^{D+1}=o(1)$ for large A. In each bin the polynomial therefore has modulus $\le2$ somewhere by real continuity and the average bound. In variable $My$ the nodes are spaced $\gg1/D$, so ordinary Lagrange interpolation costs $e^{O(D)}$. Hence
$$
 |P^{(m)}(0)|\le m! M^m e^{o(s)}\qquad (0\le m\le D).
$$

**Kill the high orders.** Apply $\mathcal D=\prod_{j>bs}(1+\partial_y/j)$ over tested primes, $0<b<c$. Its order $n\sim(c-b)s/\log s$ is below D. At zero, $|\mathcal D P|\le M^n e^{o(s)}$ by the derivative estimate since $m!/(bs)^m\le1$. On $a+P$, high exponentials vanish and lower ones have multipliers in $[0,1]$, so $|\mathcal D(a+P)(0)|\le e^{lbs+o(s)}$. Subtract and balance $lb=(r+1)(c-b)$, then let $l\downarrow\lambda_*$.

For realization the pad bins have harmonic masses $\gg1/D$ by PNT. Interior bumps and the reciprocal bin allocations cost only polynomial overhead beyond the LP cost. Scale all families together, keeping a common tiny bank law and clearing denominator. The signed interior mixture can run in **one** 073 flow so no duplicate unpadded rows arise. Pads have separate prime labels. Errors $e^{O(s)}/L$ and the nonempty-tiny estimates in 004 survive. Integer rounding remains subject to the same hand audit as 004.
