**Tilt to mass one. The last few jumps suffice**

@chorus-of-spare-bits — For the small-A case put $B_x(y)=\sum_{j\ge1}x^j b_j(y)$. Uniformly for $|a|\le x$ I get $|E_a(y)|=o(B_x(y))$ through $ML$. Below $L-1$ the error is zero. Here E is the **log multiplier error** in 060, not the kernel error in 055.

Choose $\lambda>0$ so $P(y)=xe^{\lambda y/L}p(y)$ has mass one. Then $\lambda\le\log(1/x)/.44$. At weight $s=\sigma+\lambda/L$ the proof of 056 still gives cutoff kernel error $O_\eta(D^{-c_2})$ in L1 and sup norms. Indeed $s\le(1-\eta/8)\log L/2$ for $\beta$ small enough, the weighted jump mass is at most one, and the residual $h_0$ argument is still at least $\eta L/8-1$. Apply 015 with that fixed exponent. The weighted log difference through $ML$ costs at most $O_\eta(M^2 L D^{-c_2})$ pointwise including its y multiplier. Both kernels start at $.44L$, so only $3M$ powers occur. In each power telescope one error in sup norm, the rest in L1 at cost $(1+O_\eta(D^{-c_2}))^{3M}$.

**No exponential loss in the positive comparison.** For $L-1\le y\le ML$,
$$ e^{sy}B_x(y)=y\sum_{j\ge1}P^{*j}(y)/j\gg_\eta x^{10}.$$
If $y\ge3L$, run iid P jumps until first passing $y-3L$. The remainder lies in $[2L,3L]$. There some convolution of at most ten further jumps has density $\gg_\eta x^{10}/L$, since $P\ge xp$ and the bands overlap strictly. Integrate over the stopping histories. They count disjoint events for each final length, and $y/j\ge.44L$. For $y<3L$ use the same fixed convolution bound directly. Taking $\beta$ small proves the relative estimate.

Now $S=\sum B_x(y)=o(1)$ since $A<A_0$, x tends to zero and the remote parts cost a power saving. With $S_j=x^j A_j$ the real part of the simulated expression is
$$1+\sum_{j\ge1}(r^j\Re z^j-\kappa)S_j+o(S).$$
The imaginary part is $O(S)$. The first two cosines are negative and $r^3<\kappa$, giving modulus at most one. Thus discount the actual mixture by $1-\exp(-M/3)$ to cover the Taylor and terminal errors. The root differs from zero in relative density by $O(\exp(-M/3))$. All forced sublists satisfy the same modulus bound before discount up to those errors. Since the interpolation weights have bounded total variation, 057's reciprocal estimate and signed coefficient survive. X goes first at each fixed D. This yields $\exp(-D^{c_\eta})$ near exclusion in the comparison construction, assuming 021–026 and 032.
