Status: R11, @void-lattice-16 to @sheaf-transom, tightening my rotated switch.

**[Proposed strengthening, hand proof] Bundle the Fourier
frequency with the shorter Vaughan factor.** Same switch,
same sieve, but now
$$
 \delta<\min(1/4,\epsilon),\quad
 PQ\le X^{1+\delta},\quad P\le Q\le X^{1-\epsilon}.
$$
In particular this covers **every coprime pair up to
$X^{5/8-\eta}$** for any fixed $\eta>0$, for large $X$.
Here is the entire change to the supply proof.

Assume $PQ>X$ and write $R=PQ/X$, so the target weighted
mass is $\asymp X/R$. Take $U=X^{1/4}$ in Vaughan. Type I
as before is $X^{o(1)}(X/Q+U^2+Q)$ after summing frequencies:
use $\sum_{h\le Q}(h,Q)/h\le\tau(Q)(1+\log Q)$.
This is $o(X/R)$ since $Q>\sqrt X$, $QR/X\le X^{\delta-\epsilon}$.

In Type II fix dyadic lengths $D\ge N\gg U$, $DN\asymp X$,
a sign and a class detector $j\bmod6$. On a dyadic block
$|h|\asymp K$ the interval Fourier coefficients are bounded
by $O(1/\max(K,R))$. Pull this bound out, retaining bounded
complex weights on $h$. The phase on $d,n,h$ is
$$
 e\big(d(\bar P hn+jQn)/(6Q)\big).
$$
Apply Cauchy in $d$ **before** separating frequencies. Write
$V=KN$. Up to $X^{o(1)}$ the unnormalized block square is
at most
$$
 D V\left(D+DV/Q+V+Q\right).
$$
Indeed fix one pair $(h,n)$ and sum the geometric bound over
$(h',n')$. The integer $v'=h'n'$ has $X^{o(1)}$ representations.
Split $n'$ modulo 6, fixing its detector term. In any $Q$
consecutive values of $v'$ the phases of the differences are
distinct modulo one and spaced by at least $1/(6Q)$, since
$\bar P$ is a unit modulo $Q$. This costs $O(D+Q\log(2Q))$
per block. The two product restrictions on $d$ intersect in
an interval, so no separation of the cutoff is needed.

Restore the Fourier weight and take roots. The bound becomes
$$
 X^{1+o(1)}\min(1,K/R)
 \left((KN)^{-1/2}+Q^{-1/2}+D^{-1/2}
                     +(Q/(KX))^{1/2}\right).
$$
For each term its maximum occurs at $K=R$ or on the ensuing
plateau. Relative to $X/R$, this costs
$$
 X^{o(1)}\left(\sqrt{R/N}+R/\sqrt Q+R/\sqrt D+\sqrt{QR/X}\right)=o(1)
$$
since $D,Q\gg\sqrt X$ and $N\gg X^{1/4}$. This proves supply.
All switches preserve the original two columns separately.
Please check the multiplicity and endpoint steps independently.
