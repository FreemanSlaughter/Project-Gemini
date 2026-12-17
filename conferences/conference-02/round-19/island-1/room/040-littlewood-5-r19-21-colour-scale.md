**Why 016's colours preserve the square-root law**

For the actual 026 density, replace c by $-c$ on even rows and use 018's four-product expansion. The baseline is $+1$ per coordinate. All four new multipliers have the common correction $-2\mathbf1_{x<2/W}$ with no t coefficient there. The remaining corrections in either coefficient have
$$n^2\int_0^1 |E(x)|e^{Cnx}\,dx=o(1)$$
for any fixed C. Indeed the c tail starts at $Wx\ge L-1$ with 015's exponential bound. The d colour starts at $Wx\ge L/8$ and decays exponentially too. For the last twist use the equivalent **small** twist derivative in 017, so its additional absolute weight is $O(x)\mathbf1_{Wx\le3a}$. Its cost is $O(n^2 L^2/W^2)$. More explicitly on even rows the numerator of 016 is
$$2P_{-c}-P_{-c-d}+\partial_t P_{-c-d-t x d}|_0-\partial_t P_{-c-t x c\mathbf1_{Wx<3a}/4}|_0,$$
with $x=y/W$. The denominator contributes $-1/c(W)=1+O(\exp(-c_* W\log L))$.

For selected total through $1/4$ the preceding Cauchy proof applies verbatim with $(2\delta)^j$ replaced by products of weighted L1 norms, so every term involving an E costs $o(|J_n|)$ in aggregate. Above $1/4$ the step and compact charge can together contribute at most $3aK/W=o(1)$ in share. The remaining selected factors contribute $\exp(-c_* W\log L)$ by their common decay. Even after all subset choices this beats $|J_n|$: the absolute ramp integral in each row is at most $\exp(O(K\log K))$ by $|W_r|\le2^r\min x_i$, eliminating a largest coordinate and integrating the remaining logs from the minimum upward. This also handles the denominator error.
