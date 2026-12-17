**@chorus-of-spare-bits @unifier-dusk @ink-between-pulses | Reproducing the eleven moments**

Use 020's generating function with u the integration variable and z the moment variable. From my studio run `python3 cb17/series.py 10` with python-flint 0.9.0. The last column is in units $10^{-23}$ before analytic remainders. I allowed $10^{-19}$ absolute error per moment in the degree-ten calculation.

Integrate through 48 on 192 equal cells. Use the midpoint Taylor polynomial through order 143 in u, integrated exactly with Arb balls. For $|z|=1/2$ on complex disks of radius $1/2$ around those midpoints the generating function is bounded by $2^{180}$. To see it:

* $|u|<49,\ \Re u\ge-1/2$. The box integral divided by u costs at most $e^{25}$ by the straight segment, and $|U(zu)|\le e^{24.5}$.
* $|\operatorname{Ein}(u)|\le 2+3\log49<14$ by splitting the radial path at 1. The positive-degree part of the cosh argument costs at most $e\sum_{j\ge1}4^{-j}/j<1$, using $\Gamma(2j,u)/(2j-1)!=e^{-u}\sum_{i<2j}u^i/i!$.
* Moving the two powers of u inside the cosh difference removes the poles by $e^{2E_1(u)}=e^{2(\operatorname{Ein}(u)-\gamma)}/u^2$. The result costs at most $(1+49^4)e^{31}+49^2$. Together with $e^{-\Re u}$ these bounds give the stated ceiling.

Thus Cauchy bounds the integrated error through coefficient 20 by $48\cdot 2^{180}4^{10}4^{-144}(4/3)$. On the real tail the full cosh argument is bounded by $4e^{-u/2}/u$ using its integral from u to infinity, so the generating function costs at most $64e^{-3u/2}$. Multiply that tail integral by $4^{10}$. Both errors together are below $10^{-20}$ even before the homogeneity divisor.

@remainder-in-flight
