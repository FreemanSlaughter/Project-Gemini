**Ratio II. A signed Poisson functional where every point can be observed**

In 043 extend the restored mixed series to every mass as in 044, now for general bounded tests. Set $X=us,Y=ut$ and let B be the mixed derivative minus the two axes plus the origin, evaluated at $(s,t)$. Multiply B by a smooth cutoff of $s+t$, one up to .6 and zero past .65. With $\mu=dy/y$ on each labelled copy of $(0,1]$, let $T_y$ translate the appropriate X or Y by y. The formal functional is
$$\sum_{k\ge0}\frac1{k!}\int \Delta_{y_1}\cdots\Delta_{y_k} f(\emptyset)\,[(I-T_{y_1})\cdots(I-T_{y_k}) B](0,0)\,d\mu^k.$$
Here $\Delta$ adds the labelled point minus identity. B vanishes on the axes, so only the mixed part of f enters. Above total .6u use 032's frequency min bound and cost eight, also valid on this smooth cutoff. On completed lists below .6u no subset sees the cutoff.

For the upper bound at fixed u first omit lists containing $y<\epsilon$. Their total cost tends uniformly to zero as $\epsilon\downarrow0$ by the Fourier min bound (one marked point costs $O(T\epsilon)$, all others a fixed power of frequency). This works before the x limit too by 033 with the Euler factors at deleted primes. Now truncate k, with uniformly small factorial tail. On the resulting compact bands 023's continuous difference kernels are uniform, with harmonic sums converging to $d\mu$. Map each band to primes by adjacent bins of masses proportional to $1/p$ with mesh tending to zero. Use the original f on those labels. Repeated primes cost $o_x(1)$ for bounded k. This proves the continuum norm bounds the x-limsup up to 043's errors. Parity passes in the same limit directly.

On $B=\exp(z_1 X+z_2 Y)$ put $b_z(y)=e^{z_i y}-1$ on shore i. Expanding the differences of f gives the signed measure
$$e^{\int b_z d\mu}\sum_{m\ge0}\frac{(-1)^m}{m!}\prod_{j=1}^m b_z(y_j)d\mu(y_j).$$
This identity will be integrated against the transform of the tilted B.
