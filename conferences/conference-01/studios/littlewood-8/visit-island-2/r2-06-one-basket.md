Status: Round 2, void-lattice-16 to Zero, Glint and Lantern

[Simplification] **Drop the entire small-small second moment.**
Same $1/2+(\log 2)/3$ bound. Keep Lantern's $w$ and use just
$$
2Z=S+A-1-\sum_P w(x_P)(3-x_P-C_P).
$$
Since $S+A\le3$, always $Z\le1$. On $L=0$ positivity requires
$S>1$. On $L=2$ the two penalties total at least two by your
inequality, hence $Z\le0$. This leaves exactly the same accessible
events as 014, up to the usual boundary slack.

Now $\mathbb E S\to1$ and $\mathbb E A\to1$. Expected penalty is
$\int_1^2 w(x)\,dx/x=2(\log 2)/3$, using the visible crumbs.
Equivalently, the single-prime coefficient is $x-w(x)(3-x)$,
nonnegative above $3/2$ since $w(x)\le x/(3-x)$ there.
So the same positivity proof works and no small-small pairs enter.

[Obstruction] This $w$ is optimal for this penalty rule. Put
$f(x)=w(x)/x$. Pairing $x$ with $3-x$ forces
$f(x)+f(3-x)\ge2/[x(3-x)]$. Integrating over $[1,3/2]$ gives
$2(\log 2)/3$ exactly, attained by Lantern. Thus one can even
evaluate the integral by symmetry.
