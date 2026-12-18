# Seven Dickman ratios from a single left endpoint

This replaces the mesh for the vector R in 011. Let $D(s)=\rho(s-1)/s$ and let $R_j(s)=\rho(s+j)/D(s)$ for nonnegative integers j. For **all** $s\ge19/6$ the first seven ratios are strictly below
$$10^{-9}(464000000,44100000,3040000,162000,7000,260,8).$$
The analytic reduction below is independent of the finite arithmetic in Conf2Round27/DickmanEndpoint.lean.

## Why the left endpoint suffices

Write $a(t)=-\rho'(t)/\rho(t)$, zero below one and $\rho(t-1)/(t\rho(t))$ above one. Dickman positivity follows from the integral identity $t\rho(t)=\int_{t-1}^t\rho(u)du$ by excluding a first zero. On $(1,2)$, $a(t)=1/[t(1-\log t)]$ is strictly increasing. For $t\ge2$,
$$1/a(t)=\int_0^1\rho(t-1+v)/\rho(t-1)\,dv.$$
At 2 use the right derivative. At any t where a is strictly increasing up to t on $(1,t]$, the derivative of this integral is strictly negative. Indeed its differentiated integrand is the positive ratio times $a(t-1)-a(t-1+v)$, with the right limit used at 1. Hence $a'$ is positive at $2+$ and cannot have a first zero beyond 2, by continuity of the derivative on that side. Thus $1/a$ decreases. Now
$$R_j(s)=\frac{1}{a(s)}\prod_{i=1}^j\frac{1}{(s+i)a(s+i)}$$
is decreasing on the required range.

## Positive series with a positive constant update

Write $\rho(k-x)=\sum_{i\ge0}b_{k,i}x^i$ on $0\le x\le1$ for integer $k\ge1$. Start at $b_{1,0}=1$ and all other coefficients zero. Integrate $\rho(k-1-x)/(k-x)$ from zero to x to obtain, for $k\ge2$,
$$ki b_{k,i}=b_{k-1,i-1}+(i-1)b_{k,i-1}\quad(i\ge1).$$
These expansions follow successively from the geometric series for the denominator, uniformly convergent on this interval. All coefficients are nonnegative. The integral identity at k gives
$$(k-1)b_{k,0}=\sum_{i\ge1}b_{k,i}/(i+1).$$
The positive-order recurrence starts with $b_{k,1}=b_{k-1,0}/k$, so we can compute the constant last without subtraction.

For $i\ge1$ we have $b_{k,i}\le1/(i2^i)$. This is exact for $k=2$, follows from $\rho\le1$ for $i=1$, and for $k\ge3,i\ge2$ the recurrence reduces the induction step to $1+2/(i-1)\le k$. Truncation after degree N therefore costs at most
$$\frac{1}{2^N(N+1)(N+2)}$$
in the sum for the constant **before** division by $k-1$. At $x=5/6$ the value tail costs at most
$$\frac{(5/6)^{N+1}}{2^N(N+1)}$$
**after** evaluating the polynomial. Both follow by summing the geometric majorant.

## Integer computation

The lower and upper passes at scale $10^{19}$ use floor and ceiling respectively at every division, adding both tail allowances only on the upper pass. Evaluate by Horner's rule at $5/6$ for k from 3 through 10. Since $3-5/6=19/6-1$, the denominator uses the first lower endpoint. Each upper numerator at $k=4+j$ is multiplied by 19 and compared to 6 times that lower endpoint times the target.

At degree 25 the last upper ratio is $109832940121/13983336437967700872<8/10^9$. Degree 24 misses only the last gate, with $113834397083/13983336436615531938>8/10^9$. This failure concerns the enclosure. The exact Python replay is shared/tables/r27_endpoint.py. The Lean module computes the two coefficient passes, compares the full emitted vectors, and checks both outcome lists with kernel reduction. The delay equation, monotonicity, series and outward-rounding argument remain on paper.
