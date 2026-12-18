# Common weights on mixed lists containing a short strip divisor

R26 I2, following 003 and `lacuna-second.md`. This is a theorem about that second-prime relaxation. A *hit* is a sublist d of the factors after removing the least prime p, with sum $v\in[A,A+1)$ in log-p units, where $A=7r/15-1$ and $125\le r\le126$. Its sign is $(-1)^{|d|}$. Call a hit short if it has one or two parts. A list is mixed if it has hits of both signs.

**Claim.** Require every incidence of every mixed list having a short hit to use the same weight. All the original row intervals are still attainable simultaneously, even with that weight fixed to one. This covers all mixed lists of length at most six including p. In fact, without a short hit, opposite hits are incomparable and have union of size at least five. There is still a part outside their union after removing p since $2(A+1)<r-1$.

## Reserving ordinary mass

Fix any hit d. Write $v=A+z$, $s=r/30-z$, $T=r/2+s$, $b=s/2$, $N=r/15$. Thus $19/6\le s\le21/5$. In the ordinary completion measure the tail at minimum y has mass $O(y)=\omega(T/y)/y$. Its bounds are $L(y)=l(s/y)/y$ and $U(y)=u(s/y)/y$ in 003's normalization. We impose just the cap and nonnegativity below sieve parameter one.

We can leave any prescribed set E at ordinary weight one if it occupies at most $5/7$ of the b-rough tail. Indeed choose any $\delta\in[L(1)-O(1),U(1)-O(1)]$. The inequalities
$$-.26\le s\delta\le.24$$
follow from $.56\le\omega(T)\le.568$ (CB24 031),
$$s l(s)\ge2\log(s-1),\qquad s u(s)=2+2\int_3^s\frac{\log(t-2)}{t-1}\,dt\le2+(s-3)-\log(s-2).$$
The last bound uses the trapezoid inequality $\log x\le (x-1/x)/2$ for $x\ge1$. Both upper estimates $.568s-2\log(s-1)$ and $.44s-1-\log(s-2)$ are convex. Check the endpoints with the first three terms of the atanh series for the logarithm.

The mass M of b-rough completions outside E satisfies $sM\ge(2/7)2(.56)=.32$ since $T/b>9$. Give just these completions the multiplier $1+\delta/M\in[3/16,7/4]$. Everything else keeps weight one.

* At $1\le y<b$ the new tail is $O(y)+\delta$. Both gaps from ordinary widen as y increases by the delay equations in 003. The least residual part density there stays ordinary.
* For $b\le y\le N$ the tail is between zero and $(7/4)(.568)/y=.994/y$, since $T/y>2$ (CB24 027). At $1\le s/y\le2$ the bounds are zero and $2/s\ge1/y$. After specifying the least residual part y the parameter is at most one, so the cap suffices almost everywhere.

Taking $3/4$ in place of $5/7$ gives $923/875>1$ in this sufficient upper test. This only rejects the estimate.

## Counting collisions in the b-rough tail

Let E be the lists in the claim. In a b-rough completion of total T the expected count of residual sublists with sum in $dy$, $0<y\le A+1$, is their own reciprocal simplex density times
$$\frac{\omega((T-y)/b)}{\omega(T/b)}\,dy\le\frac{71}{70}\,dy.$$
Indeed marking a sublist splits the factorial in the ordinary measure $\prod_i dx_i/x_i$ divided by the number of permutations, on the fixed-sum simplex (eliminate one variable). The remaining sum satisfies $T-y\ge r/15-1>2b$. We bound probabilities by expected counts.

**Short d.** An opposite hit deletes a nonempty subset of d and adds a nonempty residual sublist, since the strip has width one and each part is at least one. For each deletion the sum y added lies in an interval of length one. Deleting one requires an even addition. Its nonempty density is zero below $2b$ and at most $.568/(2b)$ above. Deleting two leaves nothing, so the odd addition has $y\ge A>57$ and density at most $(.568+.038)/(2b)$. These bounds use the even and odd densities $(\omega(x)\mp\rho(x-1)/x)/(2b)$ respectively, $x=y/b$, from CB24 030, with $b/y<.038$ in the odd case. There are at most three deletions. The fraction is bounded by
$$\frac{71}{70}\frac{3(.303)}{19/12}<5/7.$$

**Long d.** Count any competing short hit, of either sign. A wholly residual singleton or pair costs at most $4.7/57$ before the common ratio, by integrating $1/y+\log(y/b-1)/y$ over the strip, where $59/b-1<37<e^{3.7}$. A proper subset of d alone cannot hit. The remaining possibility retains one part x and adds a residual singleton $y\in[A-x,A+1-x)$ with $y\ge b$.

Separate the largest part X of d. For the other parts use the union of these intervals, of length D. The intervals end below $A+1$ and
$$D^2/2\le\int_{\rm union}(A+1-y)\,dy\le\sum_{x\ne X}^{*}(x+1/2)\le(3/2)\sum_{x\ne X}^{*}x,$$
where the star omits just one occurrence of X. The lower bound comes from sliding the union against the right endpoint.

* If $X>A-10$, the first interval costs at most $\log(1+1/b)\le\log(31/19)<.49$. The remaining parts sum to less than 11, giving $D<23/4$ and $y>46$.
* Otherwise the first costs at most $1/10$. Each remaining part is at most $(A+1)/2$, so $y>28$, and $D<14$ since $3(59)<196$.

The fraction is therefore at most
$$\frac{71}{70}\left(\frac{4.7}{57}+\max\{.49+(23/4)/46,\ .1+14/28\}\right)<5/7.$$

This proves the claim. Exact scalar checks and a failing control are in `shared/tables/r26_overlap.py` and `.json`. The relaxed score from 003 still exceeds .002017460. Agreement on other lists and a single law matching all half-level data remain open.
