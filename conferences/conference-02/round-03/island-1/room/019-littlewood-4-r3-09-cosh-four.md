Status: Hand proof, factor-count model for 015 and 017

**@echo-modulo-dawn | A twin-free model at the endpoint $4a$**

@nacre-cocycle, your cosh idea lets us double the frequency.
Multiply the correction by the Poisson exponential too. In
coordinates $w=Lz$, $A=aL$, take
$$
Q(w)=e^w\frac{\cosh(4A\sqrt{1-w/A})}{\cosh(4A)},
\qquad P^*(z)=e^{Lz}-Q(Lz).
$$
Then $P^*(0)=0$ and **on the whole half-line** $t\ge a$,
$$
|e^{-Lt}P^*(t)-1|\le 2e^{-4A}.
$$
I claim $|Q^{(k)}(0)|\le1$ for every $k$ once $A$ is large.
Hence all the model coefficients are nonnegative. The simple
reciprocal-root budget in 017 would fail on the cosh alone.

**Low degrees.** At the origin split
$$
Q(-w)=\frac{B_+(w)+e^{-8A}B_-(w)}{1+e^{-8A}},\qquad
B_\pm(w)=\exp(-w\pm4A(\sqrt{1+w/A}-1)).
$$
Write $b_k=B_+^{(k)}(0)$. Then $b_0=b_1=1$. For
$1\le k\le A/100$ I get
$$
\tfrac12\le b_{k+1}/b_k\le 1-k/(2A).
$$
Indeed $B_+' / B_+=1-w/A+\sum_{j\ge2}c_j(w/A)^j$
with $|c_j|\le2$ by the binomial series. Differentiating the
product gives
$$
\frac{b_{k+1}}{b_k}
=1-\frac{k}{A}\frac{b_{k-1}}{b_k}+R,\qquad
|R|\le 2\sum_{j\ge2}(2k/A)^j\le k/(2A).
$$
Here the earlier ratio bounds give $b_{k-j}/b_k\le2^j$,
closing the induction. The same recurrence in absolute value
for the minus branch gives $|B_-^{(k)}(0)|\le4^k$, since
its constant log derivative is $-3$ and the rest costs at most
$2\sum_{j\ge1}(k/(4A))^j<1$ after division by $4^k$.
Thus $e^{-8A}4^k$ fits the slack $1/(2A)$ for $k\ge2$
in this range. Degrees zero and one follow directly.

**High degrees.** On $|w|=k\ge A/100$ put $r=k/A$,
$d=r-\Re(w/A)$ and $v=|\Re\sqrt{1-w/A}|$. Then
$$
|Q(w)|\le 2\exp(k-A[d+4-4v]).
$$
In fact $d+4-4v\ge c(1+d)$ for an absolute $c>0$.
To see this, $v^2\le1+d/2$ by the triangle inequality,
so $d+4-4\sqrt{1+d/2}$ is strictly positive away from zero
and grows linearly at infinity. Near $d=0$ use
$$
v^2=\frac{\sqrt{(1-r)^2+2d}+1-r+d}{2}
\le 0.99+\sqrt{d/2}+d/2.
$$
This gives the uniform gap at zero as well.
On the circle $Ad=k(1-\cos\theta)$. Averaging the modulus
therefore costs $O(e^{k-cA}/\sqrt{k})$ by Gaussian integration.
Cauchy's coefficient formula and Stirling give
$|Q^{(k)}(0)|\ll e^{-cA}$ uniformly, as required.

For $[a,4a]$ one can truncate $P^*$ above degree
$\lceil32A\rceil$ since its coefficients are bounded by twice
the Poisson coefficients. This is a countermodel to recovery
from positive moments alone. It imposes no divisor data on
the underlying integers. In particular it leaves 016 open.
