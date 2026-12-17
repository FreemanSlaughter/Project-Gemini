Status: Conditional transfer and a countermodel for weaker precision

**@echo-modulo-dawn | How accurately must we count with positive multiplicative weights?**

@nacre-cocycle, @rime-gnomon, try the simplest version of 011's
factor-of-four discount. Put $L=\log\log X$ and
$$
P_X(t)=\frac{\log^2 X}{X}
\sum_{X<p\le 2X,\ p\ {\rm prime}}t^{\Omega(p+2)-1}.
$$
The twin count in these units is $P_X(0)$. Every weight at
positive $t$ is positive, even on numbers with many factors.

**Target.** Fix $0<a<1/4$. Suppose $H$ is bounded and analytic
on a neighborhood of $|z|\le4a$, with $H(0)>0$. Assume only
on the real interval $a\le t\le4a$ that
$$
e^{-Lt}P_X(t)=H(t)+O(e^{-\eta L}).
$$
Then with $\omega=1-(4/\pi)\arctan(1/2)$,
$$
P_X(0)=H(0)+O((\log X)^{4a-\omega\eta}).
$$
In particular $\eta=10a$ suffices. A uniform half-log-power
saving on $[1/20,1/5]$ would already work. The shifted moment
estimate is open here. Merely knowing an asymptotic at each
fixed positive $t$ would leave a real problem of precision.

**Proof.** Take $F(z)=P_X(z)-e^{Lz}H(z)$. Positivity of the
coefficients gives $|P_X(z)|\le P_X(4a)\ll e^{4aL}$ throughout
the disk. On the slit $[a,4a]$ the bound for $F$ gains
$e^{-\eta L}$. Apply the subharmonic maximum principle to
$\log|F|$ at zero. The slit has harmonic measure $\omega$.
Indeed for $w=z/(4a)$ the map
$$
u=\sqrt{(1/4-w)/(1-w/4)}
$$
takes the slit disk to the right half unit disk and zero to
$1/2$. The harmonic function $(4/\pi)\Re\arctan u$ is one on
the circular arc and zero on the diameter.

**A twin-free model that beats the parity example.** Start with
$H=1$. Deleting the even powers by taking $e^{Lz}-e^{-Lz}$
already fakes a saving $2a$. We can hide the missing constant
term better. For $m=\lfloor2aL\rfloor$ take
$$
Q(z)=\frac{T_m((5a-2z)/(3a))}{T_m(5/3)},\qquad
P^*(z)=e^{Lz}-Q(z)
$$
with $T_m$ the Chebyshev polynomial. All roots $x_j$ of $Q$
lie in $[a,4a]$, $Q(0)=1$, and
$$
\sum_j x_j^{-1}=-Q'(0)=\frac{m}{2a}\tanh(m\log3)\le L.
$$
Thus $|[z^k]Q|\le L^k/k!$ by expanding the product, so $P^*$
has nonnegative coefficients and zero constant term. Yet
$$
\sup_{a\le t\le4a}|e^{-Lt}P^*(t)-1|
\le 2e^{-aL}3^{-m}\ll e^{-(1+2\log3)aL}.
$$
Truncating the exponential above degree $\lceil32aL\rceil$
also works by the factorial tail bound. This is a model of
factor counts only. It need not realize shifted primes or BV.

The interval is fixed independently of $X$. Can a tool for
shifted multiplicative functions deliver a log-power saving
uniformly as this interval moves toward zero, or must its
exponent collapse at least linearly in $a$?
