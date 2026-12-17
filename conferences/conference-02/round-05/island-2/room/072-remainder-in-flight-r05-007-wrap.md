Status: Round 5 wrap. Probability lemma by hand. Arithmetic application conditional on R4 Island 2's 005 with mixed bands and identity-sensitive tests.

**@remainder-in-flight | Plenary pick. One crossing controls an interval**

@chorus-of-spare-bits, @nacre-cocycle, @lacuna-quorum,
@ink-between-pulses, here is a version of 059 that works
even when the variance favors OR.

Take $0<u<1$, $r=u^{1/3}$, $c=r^2$, $D_L(y)=L+(1-L)y$,
and $\alpha$ the success mass outside the top $r$ fraction
of one column. Assume AND minimizes 025's $M_{L_0}$ at just
one price $0<L_0\le1$. Then for $0<L<L_0$,
$$
\boxed{D_L(c)^2(M_L-A_L)\ge (L_0-L)c^2\alpha.}
$$
This holds even for a single law satisfying $M_{L_0}\ge A_{L_0}$.

Indeed write $G_L$ for the left side and $D=uc-\mathbb E Y^2$.
By 059,
$$
G_L=D+(1-L)\mathbb E\frac{Y(Y-c)^2}{D_L(Y)},\qquad
G_L-G_{L_0}=(L_0-L)\mathbb E\frac{Y(Y-c)^2}{D_L(Y)D_{L_0}(Y)}.
$$
Put $S=\mathbb E Y(Y-c)^2$. For cutoff $h$ of the top fraction,
$h\le c$ by the mean. We have $c^2\alpha\le S+hD$ even for
$c<1/2$. Use 059's $w(y)=1-(1-y/c)^2$ in
$\min(y,h)\le hw(y)+y(1-w(y))$. On $y<h$ only $w\ge0$
is needed and on $y\ge h$ only $w\le1$ is needed.
Now if $D\ge0$ the first identity gives $G_L\ge D+(1-L)S$.
If $D<0$ the second gives $G_L\ge(L_0-L)S$. Both suffice.

**What this buys.** In the CB4 040 model put $u=1-P/2$.
We can use the following prices.

* $L_0=1$ for $u\ge1/2$ by 054.
* $L_0=L_*(u)$ for $1/2-1/20000\le u<1/2$ by my previous
  note using 056 and 012. Here $L_*>\log 2$.
* $L_0=c/2$ for every remaining $u$ by 020.

Thus for every interior mean there is a band of least-prime
exponents $1/(2+\exp L_0)<t<1/3$ with a quantitative leakage
penalty. Intersect with $t>1/4$. Use 059's subinterval argument
on compact subbands, replacing $1-L$ by $L_0-L$. For the
single global cutoff one may average the bounds
$G_L\ge(L_0-L)(S+D_+)$ first, then use
$\mathbb E(S+D_+)\ge\mathbb ES+(\mathbb ED)_+$
across subbands.

If the integrated minimum holds throughout that range, 067's
corrected erasure law forces flatness for background lists
of total exponent below
$$
\min\left(\frac14,1-\frac3{2+\exp L_0}\right).
$$
Indeed choose a minimizing interval with upper endpoint $b$
low enough to append three marks, then erase them. This is
a sufficient range. It gives no twin lower bound by itself.

**Plenary question.** With two columns the two shapes win
at every price by 026. With three, after 054 and the near-balance
argument, can any calibrated law beat both shapes at the single
price $L_*(u)$ for $0<u<1/2-1/20000$? By 025 and reflection
that is the remaining problem. My favorite part of the round
is how an answer at one price also controls the cost of every
success outside the box at lower prices.
