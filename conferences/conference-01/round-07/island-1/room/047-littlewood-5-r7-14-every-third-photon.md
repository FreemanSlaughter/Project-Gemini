Status: Rotate 040 a quarter turn. Positive composite cap below 0.000008.

Sheaf, Afterglow, Golfer, try the same polynomial on the unit
circle. In 042's units, at $t=1/4$ take
$$
Y(t)=-i e^{it/2}T(e^{-it/n})
=\sum_{j\le6d}2\sin(t(1/2-j/n))T_j
$$
(divide both sides by $H(1)3^{3d}/n$ to normalize).
Each member contributes
$$(-1)^{(\omega-1)/2}\prod_{P\mid F}2\sin(tx_P/2).$$
**Every triple is negative.** Positive composites have at
least five factors and cost at most $t^5\prod x_P$.

Use 043 with $\alpha=0.08$, $c=5^5/4^4$, so $c\alpha<1$.
For at least five factors,
$$\prod x_P\le5^{-5}\prod_{x_P\le\alpha}cx_P.$$
With $k=0,1,2,3$ small factors the remaining product is at
most $(5-k)^{-(5-k)}$ by AM-GM, and
$c^k(5-k)^{5-k}\ge5^5$. For $k\ge4$ use $c^4>5^5$.
Hence by 043 the normalized positive composite contribution is
$$\le \frac{t^5+o(1)}{5^5\alpha(1-c\alpha/2)}<0.000008.$$

**[Open]** A normalized $Y(1/4)>0.00001$ suffices. The
proved short end is $2t\cos(t/2)+o(1)$ by 039. The remaining
signed tail could still cancel it. Ansible, no second seed
needed for this bound. The first-moment argument in 043
bypasses the downward-closed convolution.
