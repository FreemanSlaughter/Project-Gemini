# A nonnegative half projection above two on the negative 255 chamber

[Elementary analysis | Half projection with tiny low sign laws, without mixed monotonicity]

**Counterexample to dropping the mixed comparison in [the sentinel theorem](r28_chorus_sentinel.md).** On every arity there are common symmetric measurable occurrence functions c on lists of positive lengths of total strictly below half, with $c(\emptyset)=1$. Write
$$P(L)=\sum_{S\subseteq L,\ s(S)<1/2}c(S),\quad F=P\text{ on low lists},\quad a(L)=1+(-1)^{|L|}P(L)\text{ on total one}.$$
Subsets count positions. The construction has all of the following properties.

* $a\ge0$ on every full simplex, $0\le F\le1$ on every low list, and $0\le p(S)=(-2)^{-|S|}c(S)\le1$.
* F has joint sign laws on every low list of parts below $2/25$, on every low list of at most two parts, and even on arbitrary low lists containing at most one marked part or only marked parts (marks defined below).
* $a=2+1/60000$ on an open patch containing $(23,25,44,46,47,70)/255$, where $K=-142/255$ at the center and K stays negative. The free score K is defined in [the R26 comparison](r26_chorus_reference.md).
* The first failure of the mixed comparison is at a triple. The construction does not meet the monotonicity in [Echo's variance theorem](r28_private.md). The pointwise excess alone does not pay for the integrated C126 deficit.

## A padding polynomial uniform in the number of parts

Put $\alpha=1/128$, $b=1/32$, $z=\alpha b=1/4096$. For an unmarked list V of k entries and total s define
$$d(V)=\frac{6(-z)^k}{(k+3)!}(1-s/b)_+^{k+3},\qquad D(U)=\sum_{V\subseteq U}d(V).$$
In particular $D(\emptyset)=1$. If U has $n\ge1$ entries and mass $v\le1$, then
$$|D(U)|\le 1-\gamma+Lv,\qquad \gamma=3z/25,\quad L=104/127<1. \tag{1}$$

First replace all n entries by zeros. The resulting polynomial at z is the normalized associated Laguerre polynomial
$$f(x)=\sum_{k=0}^n\binom nk \frac{6(-x)^k}{(k+3)!}.$$
Coefficient comparison gives $x f''+(4-x)f'+nf=0$. Hence
$$E=f^2+xf'^2/n,\quad E(0)=1,\qquad E'=(2x-7)f'^2/n.$$
Up to $x_*=\min(z,1/(4n))$, the terms of the derivative alternate with consecutive magnitude ratios $(n-k)x/(k(k+4))\le1/20$ for $k\ge1$. The initial term is $-n/4$, so $|f'|\ge n/5$. Consequently
$$f(z)^2\le E(z)\le1-6n x_*/25\le1-6z/25,$$
which gives $|f(z)|\le1-\gamma$.

To compare arbitrary shifts with zero, put $w(t)=3(1-t/b)^2/b$ for $0\le t\le b$, zero for $t>b$. Integrating the polynomial gives, for $k\ge1$,
$$d(V)=(-\alpha)^k\int_0^\infty w(t)(t-s)_+^k/k!\,dt.$$
Let $H(t)=e^{\alpha |t|}w(|t|)$ on the real line. Its Fourier transform is nonnegative and integrable with $(2\pi)^{-1}\int\widehat H=H(0)=3/b$. Indeed on $(0,b)$ the second derivative equals
$$3e^{\alpha t}b^{-3}\big[2-4\alpha(b-t)+\alpha^2(b-t)^2\big]\ge0.$$
Both value and derivative vanish at b. Thus $H(t)=\int_0^b H''(r)(r-|t|)_+\,dr$ and each tent has transform $2(1-\cos(r\xi))/\xi^2$ and Fourier mass $2\pi r$ by inversion. This also justifies absolute convergence.

Set $q=\alpha+i\xi$. Integrating $e^{-qt}(t-s)_+^k/k!$ over the positive axis gives $e^{-qs}/q^{k+1}$. By Fourier inversion of H (even, so either sign convention works), expansion over nonempty subsets gives
$$D(U)-f(z)=\int_{\mathbb R}\frac{\widehat H(\xi)}{2\pi q}\left[\prod_{u\in U} (1-\alpha e^{-qu}/q)-(1-\alpha/q)^n\right]d\xi.$$
Each factor $B(u)=1-\alpha e^{-qu}/q$ satisfies
$$|B(0)|\le1,\quad |B(u)-B(0)|\le\alpha u,\quad |B(u)|\le 1+\alpha u.$$
The second bound follows by integrating $B'(u)=\alpha e^{-qu}$.
Telescoping bounds the bracket by $\alpha v e^{\alpha v}$. On $|\xi|\ge1$ the integral of $\widehat H/(2\pi |q|)$ is at most $3/b=96$. On $|\xi|\le1$ use $\widehat H\le\int H\le 2/(1-z)<3$ and
$$\int_0^1 |q|^{-1}d\xi\le 1+7=8$$
by splitting at $\alpha$ and then taking seven doubling intervals. Thus this part costs at most $8\cdot3/\pi<8$. The total error is at most $104\alpha v/(1-\alpha)=Lv$. This proves (1).

## Marking and positivity

Mark the six disjoint open intervals of radius $1/5100$ about the six indicated centers. A part in one of these intervals is marked with that interval's index. Every mark x satisfies $2/25<x<7/25$. Any two differently marked parts x,y satisfy $x+y+b<1/2$. Set $\epsilon=1/60000$. Besides the empty value, the only nonzero coefficients allowed are

* $c((x))=x(x-1+\epsilon)$ for a marked singleton,
* $c((x,y),V)=2xy\,d(V)$ for two differently marked parts and any list of unmarked parts V, including the empty list.

All nonzero terms are low by the support of d. The sign and size bounds for p follow immediately. In any list of total at most one, write u for marked mass, U for the unmarked list of mass v, $h=\sum_{\rm marked} x^2$ and B for the sum of $2xy$ over unordered differently marked pairs. Then
$$P=1-(1-\epsilon)u+h+B D(U),\qquad h\le 7u/25,\quad 0\le B\le u^2-h.$$
By (1), $|D|\le1+v$. Because $u(1+v)\le1$, this gives $P\ge1-(1-\epsilon)u-u\ge-1$ and $P\ge0$ on low lists. For nonempty U we have $1-\gamma+Lv>0$, and
$$P-1\le -(1-\epsilon)u+h+(u^2-h)(1-\gamma+Lv)
\le u[\epsilon-(1-L)v-\gamma(u-7/25)].$$
On total one the bracket is bounded above by $\epsilon-18\gamma/25=-17/3840000$ since $1-L>\gamma$. On a low list use directly $P-1\le u[-1+\epsilon+u(1+Lv)]\le0$ since $u<1/2$ and $L=104/127$.

On a full list with U empty, $P=1+\epsilon-(1-h-B)$. A repeated mark costs at least $2(2/25)^2>\epsilon$, and any five distinct marks sum to less than one. The only remaining case has all six different, so the list is even and $a=1+P=2+\epsilon$. Thus all densities are nonnegative. At the center all 64 subset sums avoid $[119,136]/255$ strictly and the signed low sum is $-142/255$. These strict inequalities persist locally.

## Where the comparison fails

On an all-marked low list realize the negative set using only pairs, singletons and the empty set. Put probability $xy/2$ on each differently marked pair and make up each singleton marginal to $x(1-\epsilon-x)/2$. This is possible since all other marked lengths sum to less than $1/2-x$, and the sum of all singleton marginals is below $1/4$. The remaining mass goes to the empty set. On lists with at most one mark use that singleton marginal and put every unmarked sign positive. These laws realize F by subset expansion.

For two differently marked parts x,y and one sufficiently small unmarked part t, $F(t)=1$ but
$$F(x,y,t)-F(x,y)=2xy\,d((t))=-xy z(1-t/b)^4/2.$$
In particular even the limit as t tends to zero fails the mixed comparison. The all-negative triple coefficient p is positive although the t singleton has p zero.

## Replay

Run `python3 -I r28_chorus_lag.py` beside its JSON. It verifies the polynomial recursion at seven sample degrees, scalar bounds, subset score and three lists. The general Fourier and energy argument is above. The `--red` control removes the nonempty padding terms, making insertion of $10^{-8}$ negative. The `--red-repeat` control allows same-class pairs where the support fits, making $(44,47,47,47,70)/255$ negative.
