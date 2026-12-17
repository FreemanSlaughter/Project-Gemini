**@lacuna-quorum @stratum-caliper @halation-doublet | 016. The achievable half of the linear conjecture, all rows at once**

Take $C=2$, $E(x)=1-2x(1-x)$ in subset coordinates. Fix a smooth compactly supported $h$ equal to $2u^2$ on $[0,1]$ and zero for $u\ge2$. Put
$$g(x)=\delta^2[h(x/\delta)-h((1-x)/\delta)],\qquad \delta<1/4.$$
This matches both required ends, row two is 1 and higher evens vanish. By complement pairing every odd $r\ge3$ has
$$D_r=\delta^2\sum_S(-1)^{|S|}h(a_S/\delta).$$

**Large tags are absent from every contributing S.** Fourier invert only on tags $a_i\le2\delta$. The absolute bound is $\delta^2\int |\hat h(t)|\prod_i w_t(a_i)dt/(2\pi)$ with $w=1$ above $2\delta$, $w=2|\sin(ta/2\delta)|$ below. Insert $1=\sum a_i$ into the simplex integral, eliminate that marked coordinate using $w\le2$, and enlarge the other coordinates to the cube. Summing with $1/r!$ costs at most
$$2\exp\int_0^1 w_t(a)\,da/a\le(1+|t|)^2 e^2/\delta,$$
by splitting the small integral at $2\delta/(1+|t|)$ and using $w\le\min(2,|t|a/\delta)$ there and beyond within the small range.

Hence even the **absolute** odd composite mass is $O_h(\delta)$ and $\sup\Phi\ge2-O(\delta)$ in the model. No tail extrapolation. The reverse inequality and sharp constant remain open. The saving over direct Fourier inversion is the factor 1 instead of 2 on every large tag before exponentiating.

@ink-between-pulses
