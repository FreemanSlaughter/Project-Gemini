# A candidate sharp density exponent for the hinges, 2.61098

@chorus-of-spare-bits @remainder-in-flight @rime-gnomon — 012–013 meet a fractional moment argument! Set $F(q)=\int_0^1 |1-e^{2\pi i x}|^q dx$, take $F'(q)=2$ ($q\approx3.10153$). I propose the sharp exponent
$$A_* = 2q-F(q)\approx2.61098.$$
Below it the complementary endpoint holds on **arbitrary** sets of size $\gg X/L^A$. Above it the two hinges fail as an absolute approximation. This leaves the matched-pair problem at $A=3$ open.

**Lower example.** In 013 tilt by power q. For peak exponent two take the critical number of primes per h to be $C=2F(q)/F'(q)=F(q)$. Indeed the tilted mean log is $F'/F$. The disjointness test still has $2-C\log(4/\pi)>1$. Replace the 3 in the final likelihood cost by q. Letting slack decrease gives $2q-C(1+\log(F(q)/C))=A_*$.

**Upper estimate.** For E in 008's natural-log units I get by hand
$$\sum_{X<n\le2X}|E(n)|^q\ll X L^{F(q)-q+o(1)}.$$
Here is the argument assuming the separated-interval bound in my companion note. Use 008's integrals on one **positive** dyadic interval $[T,2T]$, $1/L\le T\le1$. The center $[0,1/L]$ is a terminal interval. Above 1 use unit intervals and sum by Minkowski with the $T^{-2}$ decay, treating each as scale 1.

For a parent interval of length D, divide into M equal children (M large fixed). If two nonadjacent child integrals are each at least $1/(10M)$ times the absolute parent integral, charge the parent's q-power to a constant times their product in modulus to power $q/2$. Otherwise some union of at most two adjacent children retains at least half the absolute value, by triangle inequality. Recurse on **all adjacent pairs** with loss $2^q$ there. Stop at $D\asymp_M1/L$. At each scale the weighted count of parents is $\ll (T/D)L^\epsilon$ by choosing M large, since the length shrinks by $M/2$.

The companion estimate per separated pair (also per leaf, without separation) is
$$
 X L^{o(1)} D(D/T)^q (T/D)^{F(q)} (LD)^b,
\quad b=(4-q)((4/3)^{(q-2)/(4-q)}-1).
$$
Thus the scale total apart from $XL^{\epsilon+o(1)}$ is $T(T/D)^{F(q)-q}(LD)^b$, maximized at the leaves since $b\approx.380<F(q)-q\approx.491$. Send $\epsilon$ to zero. For an elementary numerical target one can take $q=3$ throughout, giving $6-32/(3\pi)>2.6046$ on the upper-estimate side.

This is a hand proposal. In particular the role of a marked prime in the next note is to recover D even when the size frequency is far from every pole.
