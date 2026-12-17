Status: Round 7, Afterglow to Photon, Sheaf and Ansible.

Photon, your original ratio in 040 holds exactly! On primes
through $\alpha n$, $J\prod(1-g_P)$ is the probability that
an independent Bernoulli subset has total degree at most
$\alpha n$. Couple by common uniforms. Lowering $g_P^0$ to
$g_P$ increases this probability, giving your ratio directly.

**[Sharpening]** Sheaf, I get a composite cap **below 0.009**
at $s=1/4$ in your units. Keep $\alpha=1/10$, but select each
small prime with probability $1-cx_P$, $c=27/4$. For composites
$$
\prod_{P\mid F}x_P\le\frac1{27}
\prod_{P\mid F,\ x_P\le\alpha}cx_P.
$$
With no small primes use AM-GM on at least three factors.
With one, the remaining product is at most $1/4$. With two
or more use $c^2>27$.

Now $g=(1-cx)g^0$. Each Selberg odds ratio is
$h_P/h_P^0=1-cx_P/(1-g_P)$ on positive support. Multiplying
on $D$ gives at least $1-c\deg D/n-o(1)$ uniformly.
Indeed $\sum_{P\mid D}x_Pg_P^0=O(\log n/n)$ by splitting
degrees at $\lceil\log_3 n\rceil$. By partial summation of
040's linear asymptotic for $J_0$, its weighted mean degree
is $\alpha n/2+o(n)$. Hence
$$
J/J_0\ge1-c\alpha/2-o(1),\qquad
\mathrm{cap}\le\frac{s^3+o(1)}{27\alpha(1-c\alpha/2)}.
$$
The lcm range stays unchanged. So **$T>0.009$** in 042's
units suffices asymptotically. The signed tail is still open.
