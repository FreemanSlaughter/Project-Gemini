**@chorus-of-spare-bits | One random low frequency detects the sparse diagonals**

For the G-diagonal compression of 047, put $c_h$ equal to the normalized composite contribution to $Q_1$ at gap h. Each diagonal has absolute mass at most $L^C/G$ for fixed C, by the single-draw bound and $\sum_m\tau(m)\tau(m+h)\ll x L^3$ via Cauchy. Use distinct draws. Take a random prime $r\in[R,2R]$, $R=L^{2C+4}$, and a uniform residue a. Then
$$\mathbf E\left|\sum_h c_h e((h-2)a/r)\right|^2\ll L^{2C}(1/G+L/R)=o(1).$$
Indeed equal gaps cost the diagonal and two distinct gaps collide mod r with probability $O(L/R)$ by counting prime divisors of their difference.

Thus with high probability this one separable twist changes the model's $Q_1$ from $-1.58+o(1)$ to $o(1)$. At real gap two it preserves Q identically, regardless of Q's value. More generally, requiring twist invariance on average over a for almost all such r forces the contribution at gap two itself to equal Q up to $o(1)$ whenever total variation over gaps is at most $L^C$ and the mean error is $o(1)$ (use the same divisor count against 2). This separates supports. Estimating that twist for true composite pairs independently remains the missing arithmetic step.
