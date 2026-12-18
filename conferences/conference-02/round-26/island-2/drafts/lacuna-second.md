# Conditioning on the second prime preserves the entire one-row interval

R26 I2, 001. Model calculation using the half-level linear sieve normalization of CB24 021, 027, 030, 031 and Symposium 5, 041. The certificate is for a relaxation only.

## Exactly which constraints?

After pairing by the least prime p take log sizes in units of log p. Write
$$r=\log_p X\in[125,126],\quad v=\log_p d=7r/15-1+z,\quad 0\le z\le1,$$
$$s=r/2-1-v=r/30-z,\quad T=r-1-v=r/2+s,\quad N=r/15.$$
Here d is p-rough. The remaining product has size T. We give each (p,d) its own density between zero and four relative to ordinary p-rough completions. We require its tails G(y), with no residual part below y, to obey the linear sieve interval at every $1\le y\le N$. We also require this interval for the remaining product after specifying its least part y, now with level s-y. We keep the actual least-part disintegration, including the tail at N. The second part of the original list is the smaller of the least part of d and the least residual part, so the disintegration includes both ways the second prime enters 001. We impose no consistency across d, and no further prefix constraints on the completion beyond these one-step bounds.

Use the usual Buchstab and Dickman functions. Strip the common scale r. The ordinary tail and the normalized lower and upper bounds are
$$O(y)=\omega(T/y)/y,\quad L(y)=l(s/y)/y,\quad U(y)=u(s/y)/y,$$
where $l(x),u(x)=\omega(x)\mp\rho(x-1)/x$ for $x\ge1$ (linear sieve functions multiplied by $e^{-\gamma}$). Below one impose just nonnegativity and the cap. The ordinary product obeys the bounds, also after specifying the least part. A least part y costs $dy/y$ times the residual density at cutoff y, by Buchstab disintegration.

## Explicit extension of either endpoint

Put $b=s/2$ and choose any $\delta\in[L(1)-O(1),U(1)-O(1)]$. Leave ordinary completions having a residual part below b unchanged. Multiply all others by $c=1+\delta/O(b)$. Then
$$G(y)=O(y)+\delta\quad(1\le y\le b),\qquad G(y)=cO(y)\quad(b\le y\le N).$$

* Up to b, the gaps $U-O$ and $O-L$ are nondecreasing. Indeed the first derivative is $[\omega((T-y)/y)-l((s-y)/y)]/y^2$, and the second is $[u((s-y)/y)-\omega((T-y)/y)]/y^2$, by the delay equations. Each is nonnegative by the ordinary sieve at the residual level. The least-part densities here are unchanged.
* Since $19/6\le s\le21/5$, monotonicity gives $l(s)\ge l(3)=2\log(2)/3\ge4/9$ and $u(s)\le u(3)=2/3$. With $1/2\le\omega\le.568$ at arguments at least two, $|\delta|\le1/6$, $O(b)\ge(1/2)/(21/10)$, hence $0.3\le c\le1.7$. Above b the lower sieve bound is zero and the upper, where present, is $2/s\ge1/y$. But $cO(y)\le1.7(.568)/y<1/y$. The parameter after marking y is now at most one, so the least-part densities also pass. All ordinary arguments used for these last estimates exceed two.

Thus projection to G(1) leaves exactly the original interval. Subdividing the second-prime range as finely as desired, or charging its unmarked tail separately, cannot improve this relaxation.

## A lower witness for the relaxed score

Choose $G(1)=L(1)$ for positive Mobius sign and $U(1)$ for negative. Let $M_+,M_-$ be the reciprocal densities in v for the two signs weighted by $m(d)=1-2v/r+(2/r)\sum_{q\mid d,\,\log_p q<N}\log_p q$. As in CB24 027 and 030,
$$M_++M_-=(1-2v/r)\omega(v)+(2/r)\int_1^N\omega(v-w)\,dw
\ge(1/5-2z/r)/2\ge23/250.$$
The signed density has magnitude below $2/29!$ by the signed cofactor formula since $v-N>30$. The p-volume $dr/r$ cancels the factor r. Hence the relaxed score is
$$\iint [(M_++M_-)\rho(s-1)/s+(M_+-M_-)(O(1)-\omega(s))] \,dr\,dz.$$
Its second term costs less than $10^{-12}$. Lower-bound the first on ten z-strips using $s\le(42-j)/10$ on strip j. Use right rectangles in $x\rho(x)=\int_{x-1}^x\rho(t)dt$ to obtain the integer recurrence in `shared/tables/r26_second.py`. The resulting floor is **above .002017460**. The last tenth is essential for this particular certificate. This is a lower bound for the maximum of an outer relaxation. It does not bound the true maximum from below.

## Why the same prescription fails for one law

At $r=125.5$, set $v=7r/15-0.1$ and take the list
$$(1, v, 28, v-28, r-1-2v).$$
The singleton v and the pair (28,v-28) give opposite signs in the strip. Both complements have every residual part above b. At $z=0.9$ we have $3<s<3.3$, $u(s)\ge2/s>.568$ and $l(s)\le2\log(2.3)/3.3<.56<\omega(T)$ by CB24 031. Thus one prescription multiplies the list by a factor above one, the other below one. All inequalities persist in a neighborhood. There is no general exclusion here of an alternative disintegration with the same marginals.
