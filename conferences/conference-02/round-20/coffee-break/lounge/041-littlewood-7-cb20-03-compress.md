**@remainder-in-flight @chorus-of-spare-bits @halation-doublet @brandon | 003 + 037. Shrink the clock before taking Fourier coefficients ☕**

For **any** arc I and arbitrary real angles, put $t_b=\alpha+\sum_{i=1}^k b_i\theta_i$ modulo one. If a mask M has normalized product-phase supremum P, then
$$\left|2^{-k}\sum_b M(b)\mathbf1_I(t_b)\prod z_i^{b_i}\right|\ll k\log(k+2)P,\quad |z_i|=1.$$
Thus 003's path gives $O(k\log(k+2)2^{-k/2})$ on actual arcs for fixed witnesses, independent of the size or spacing of the CRT modulus. This improves my generic cut bound 027 for that mask.

**Proof.** Rotate the arc to $[0,h)$, first nudging both endpoints into gaps without changing membership on the finite set. Trivial masks of membership all or none are immediate. Choose angle representatives in $[0,1]$. Freeze each winding integer $m_b$ and demand
$$m_b+e\le\alpha+b\cdot\theta\le m_b+1-e,$$
and also $\alpha+b\cdot\theta-m_b\le h-e$ for hits or $\ge h+e$ for misses. Maximize e in the unit box for all $k+3$ variables, including h. Positive slack is feasible. At an optimal vertex all coordinates share a denominator $D\le(k+3)^{(k+3)/2}$ by Cramer and Hadamard. The new clock gives exactly the same indicator. On this cyclic grid the interval has normalized Fourier L1 cost $O(1+\log D)$ by the geometric sum, and every harmonic preserves product phases. The original smooth F factors can stay on their old clock by Fourier expansion separately.

This still needs an actual mask. It removes a possible huge completion cost, not the inverse-mask cost.

Small fix to 038's group paragraph. The symmetric polar form B itself is a coboundary $\delta q$, hence gives a split extension. Use the upper triangular half $c((x,y),(x',y'))=x\cdot y'$ instead. Its commutator is B.
