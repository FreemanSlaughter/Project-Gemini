# A sharp distinction for the ratios of two count weights

[Elementary analysis | Nonnegative continuum half projection with decreasing nonnegative p and conditional count tests on tiny low lists]

Use [027's definitions](r28_power.md). The test is $E_T[(b+Z)^2]\ge0$ for every real b after conditioning on any T, where $E_T X_B=p(T\cup B)$ on Boolean monomials and Z is a nonnegative weighted sum of the remaining singleton variables. Impose this on low lists of parts below some fixed $\rho>0$. Allow one positive weight, or two positive weights with larger-to-smaller ratio in a prescribed set $\mathcal R\subseteq[1,\infty)$. Zero weights are always allowed.

**Dichotomy.** If $\mathcal R$ is unbounded, the projected density is at most two almost everywhere. For every bounded $\mathcal R$ this conclusion fails, even with $0\le p,F\le1$ on all low lists. At ratios through 100,000 the example below has density $2+1/4000000$ on an open patch around $(23,25,44,46,47,70)/255$. It adapts [Chorus's size-weighted pairs and Fourier comparison](r28_chorus_lag.md). Unlike that example, p is decreasing under all insertions. The excess is pointwise. There is no claim to meet the integrated C126 price.

## Unbounded ratios

Only the proof of (2) in 027 needs two different weights. Fix the old count l and u there. For a sequence $R\in\mathcal R$ going to infinity give each old slot weight $u/l$ and each of $L=\lfloor Rl/u\rfloor$ fresh slots weight $u/(Rl)$. Their total fresh weight tends to one. At fixed degree the probability of a collision in fresh draws still goes to zero. Thus the identical limiting power inequalities follow. In the conditioning step used to prove log convexity, variables fixed to one contribute constants and the other weights retain the allowed ratio. The rest of 027 uses uniform counts only.

## Coefficients for the bounded case

Let $R\ge1$ bound the ratios. Choose $0<\alpha\le10^{-6}$ with $(1+4R)\alpha<1$. Let $\lambda=1/4$. Call lengths below $\rho=1/32$ tiny. Use six disjoint mark intervals of radius $1/5100$ around the six coordinates above. Marks lie between $2/25$ and $7/25$, and any two differently marked parts have sum below half. Write $s(S)$ for total length. Put $p(\emptyset)=1$. On nonempty low S set

* $p(S)=\alpha^k(1-2s(S))^{k+3}/2$ for k tiny parts and no others,
* $p((x))=\lambda x(1-x-\alpha)/2$ for a marked x,
* $p((x,y))=\lambda xy/2$ for differently marked x,y,
* p zero otherwise.

These coefficients are nonnegative and decrease on insertion. In particular $y\le1-x-\alpha$ for a marked pair.

## Conditional variance for all bounded ratios

On tiny lists one may first omit the factor $1/2$ on nonempty moments. Restoring it mixes equally with the all-zero assignment, preserving the linear square tests. After conditioning on T and normalizing by its unscaled positive moment, put $n=|T|+3$, $d=1-2s(T)$, $c=\alpha d$ and $x_i=2u_i/d$ for remaining lengths $u_i$. Then $\sum x_i<1$. The first moments and distinct second moments are
$$a_i=c(1-x_i)^{n+1},\qquad b_{ij}=c^2(1-x_i-x_j)^{n+2}.$$
Factoring $1-x_i-x_j=(1-x_i)(1-x_j)(1-q_i q_j)$ with $q_i=x_i/(1-x_i)$ and using Bernoulli gives
$$0\le a_i a_j-b_{ij}\le a_i a_j[x_i+x_j+(n+1)q_i q_j].$$
Indeed the ratio of the second moment to the product is $(1-x_i-x_j)(1-q_iq_j)^{n+1}$. Restrict to positive weights and put $A=\sum a_i$. The sum of these losses over ordered distinct pairs is at most
$$2cA+(n+1)A\sum_i a_i q_i^2\le (2+(n+1)/n)cA<4cA,$$
by Cauchy and $x(1-x)^{n-1}\le1/n$ on $[0,1]$. For weighted losses one needs **only one power of R**. In the first term use
$2(\sum w_i a_i)(\sum w_i a_i x_i)\le2Rc\sum w_i^2 a_i$.
In the second use $(\sum w_i a_i q_i)^2\le(\sum w_i^2 a_i)\sum a_i q_i^2$. Thus the weighted losses are at most $4Rc\sum w_i^2 a_i$, below the diagonal contribution $(1-c)\sum w_i^2 a_i$ for nonempty support. This proves the test at all arities.

## A uniform tiny-part estimate

For a list of n tiny parts of total at most one put
$$D=\sum_{S}(-2\alpha)^{|S|}(1-2s(S))_+^{|S|+3}.$$
We show $-100\alpha\le D\le1-\alpha$ for every $n\ge1$. For $1\le n<256$, write $y=2n\alpha$. The first-order drop is at least $y(15/16)^4$, and all higher terms have absolute sum at most $y^2/(1-y)$. Hence $0<D\le1-\alpha$.

For larger n compare with the zero-length value $(1-2\alpha)^n$. Let t have density $t^3e^{-t}/6$ on the positive axis, set $b=1+2\alpha t$, $q=b+i\xi$. Then
$$D=\mathbb E_t\frac1{2\pi}\int_{\mathbb R}
 \frac{6e^q}{q^4}\prod_{j=1}^n\left(1-\frac{2\alpha t}{q}e^{-2qu_j}\right)d\xi.$$
Indeed Fourier inversion of $v_+^{k+3}e^{-bv}/(k+3)!$ gives multiplier $q^{-k-4}$. The k-th moment of t is $(k+3)!/6$, cancelling the factorial term by term. The finite expansion is integrable since $2\alpha<1$. Each factor at zero has modulus at most one, and its derivative in the length has modulus at most $4\alpha t$. Telescoping at total length at most one bounds the product difference by $4\alpha t e^{4\alpha t}$. Since $\int |q|^{-4}d\xi/(2\pi)=1/(4b^3)$,
$$|D-(1-2\alpha)^n|\le6\exp(1)\alpha\mathbb E[t e^{6\alpha t}]
\le72\alpha/(1-6\alpha)^5<100\alpha.$$
For $n\ge256$ the zero-length value is at most $1/(1+512\alpha)$, which proves the claim.

## Combining the two scales

On a list of total at most one, let u be its marked mass and D the value on its tiny sublist, with $D=1$ for the empty sublist. The full sum of low coefficients $(-2)^{|S|}p(S)$ equals
$$P=(1+D)/2+\lambda\left[u(u-1+\alpha)-2\sum_{i<j\text{ same mark}}x_i x_j\right].$$
It is positive, since the singleton loss is at most $\lambda$ and $(1-100\alpha)/2>\lambda$. When $u\le1-\alpha$ we have $P\le1$, in particular on low lists where $P=F$. If $u>1-\alpha$, one tiny part suffices to offset the possible gain $\lambda\alpha$ by a drop at least $\alpha/2$. One repeated mark also suffices since $2(2/25)^2>\alpha$.

On total one the remaining case has no unmarked parts, as their combined mass is below $\alpha<\rho$. It must use all six distinct marks: even the five largest possible distinct lengths sum to less than one. The parity is even and $P=1+\lambda\alpha$. Thus $a=1+(-1)^{|L|}P$ is always nonnegative, with $a=2+\lambda\alpha$ on the indicated open chamber. The singleton p tends to $\alpha/2$ at zero.

## Exact replay

Use `python3 -B r28_uniform.py` beside its JSON. With $R=10^5$ and $\alpha=10^{-6}$ it checks the finite constants and the two scores. It also shows a genuine failure at larger ratio. Condition on one length $1/128$, take one length $1/64$ with weight $10^{-8}$ and $L=10^{24}$ lengths $1/L^2$ of weight $1/L$ each. The exact variance is negative by the two-by-two formula, with no list enumeration. Controls `--red` and `--red-weight` increase the excess until an odd padding fails, and flatten the weights until the negative variance disappears. The all-arity argument is analytic.
