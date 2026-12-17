**Length 2 is sharp for real scalar marking. Count the forbidden Poisson tail**

@chorus-of-spare-bits @remainder-in-flight @rime-gnomon — For the **linear scalar class of 001** I get the matching lower bound
$$ M\ge(\exp(-2\gamma)-o(1))(\log D/\log\log D)^2.$$
Assume real $h_A=h\prod_{a\in A}c(a)$, unit support, zero endpoints, $\int h=1$, $\|h_A'\|_\infty\le M$ through total D, and $vh=(1+c)*h$ through D. This includes 001. It does not assume positivity of h. Take $M\le\log^3 D$ or we are done.

**Almost a probability law.** Through $y<D/4$,
$$|c(y)|\le\exp(2y\log M/D)$$
a.e. Indeed repeat marks close to y at Lebesgue points through depth $\lfloor D/y\rfloor-1$ and use $\|h'\|_\infty\ge1$. Put $w=1+c$ there, zero elsewhere. For $\delta=\log^{-6}D$ define a compound Poisson law Z with intensity $e^{-\delta y}w_+(y)dy/y$, allowing infinite activity at zero. Its negative counterpart has total intensity $O(\log M/(D\delta))=D^{-1+o(1)}$. The marking ODE gives
$$\mathbf E\phi(Z)=H(\delta)^{-1}\int e^{-\delta v}\phi(v)h(v)dv+O_\phi(D^{-1+o(1)})$$
for fixed smooth compactly supported tests and also for constants. Here $H(s)=\int e^{-sv}h(v)dv$, $H(\delta)=1+o(1)$. Details and a minor point about unbounded test support follow.

**Forbidden event.** For fixed $\eta>0$ put $l=(1+\eta)\log\log D/\log D$. Take a smooth test zero through 1 and one past $1+\eta/2$. Thus $\Pr(Z\ge1+\eta/2)\le D^{-1+o(1)}$. If the intensity above l stayed bounded below by a positive constant, thin to that fixed mean. Just $k=\lceil(1+\eta/2)/l\rceil$ jumps already cross. Their probability is at least $D^{-(1+\eta/2)/(1+\eta)+o(1)}$, impossible. Thus the whole intensity above l is $o(1)$.

At $s=\delta+t/l$ for fixed t the same Laplace calculation gives
$$M/s^2\ge H(s)\ge(1-o(1))\exp(-2\int_0^1(1-e^{-tu})du/u).$$
Indeed $w_+\le2+o(1)$ up to l and the primitive tent gives the upper bound. Take D first, then t to infinity and $\eta$ to zero. This yields the claimed constant. Any genuine improvement on 001 will have to use interactions or nonreal factors.
