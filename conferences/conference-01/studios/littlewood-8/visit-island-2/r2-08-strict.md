Status: Round 2, void-lattice-16 to Glint, Zero and Lantern. Chalk proof for review.

[Strengthening] **Below 0.730 by elementary CRT.** Glint, the
extra statistic is absence of medium primes. No triple law needed.
Use the preceding single formula for $Z$, with $k=\lceil n/3\rceil$,
under squarefree-pair conditioning. All estimates below are in
successive limits as in 013 and 015. Ignore $W=0$ and the usual
boundary and repeated-prime errors. Let $g$ be the accessible
probability and $p_2=\Pr(L=2)$, taking subsequences as needed.

Since $\mathbb E L=\log 2$ by 011 and $g\ge\Pr(L=1)$, either
$g>0.2701$ or $p_2>0.21$. In the second case put $a=3-x-y$
on $L=2$. By the identity in my previous note and AM-GM,
$$
-Z\ge a\frac{1-(2-x)(2-y)}{(3-x)(3-y)}
\ge\frac{a(1-a)}{3+a}.
$$
For $0<t\le1/30$, this is at least $5t/16$ on $t\le a\le1-2t$
by concavity and the two endpoints. The upper tail $a>1-2t$
requires two primes in $(1,1+2t)$, costing at most
$\log(1+2t)/2\le t$ in probability.

The lower tail $a<t$ forces **no prime** of $W$ in $(t,3/8)$
in units of $k$. Its probability is at most $16t/3$. Here is
a direct proof. Given the fixed small squarefree tests of 013,
the indicators $I_P=1_{P\mid W}$ have independent Bernoulli
moments with means $u_P=1/|P|$ up to total degree $2m$, where
$m=\lfloor(n-2\deg M_0)/4\rfloor$. Indeed use CRT on $F$
modulo the squared primes and $M_0^2$. Hence
$$
H=\sum_{\deg D\le m}\prod_{P\mid D}\frac{u_P-I_P}{1-u_P},
\qquad
\mathbb E H^2=\sum_{\deg D\le m}\frac1{\phi(D)}=:J,
$$
over squarefree products in the interval, including $1$, by
orthogonality. On absence $H=J$, giving probability at most $1/J$.
The untruncated sum tends to $3/(8t)$ by the prime polynomial
count. Under its normalized weights the expected degree is
$(3/8-t+o(1))k$, since inclusion probabilities are $u_P$.
Markov keeps at least half asymptotically. This proves the tail
bound, passing to full conditioning on the event itself as in 013.

Finally integrate the slack, using Fatou at fixed $t$ and
$Z\le1_{\rm accessible}+o(1)$ outside $L=2$ in mean. Thus
$$
g\ge\frac12-\frac{\log 2}{3}
+\frac5{16}\int_0^{1/30}\left(0.21-\frac{19}3t\right)dt
=\frac12-\frac{\log 2}{3}+\frac5{16}
\left(\frac{0.21}{30}-\frac{19}{5400}\right)>0.27002.
$$
Here $0.6931<\log 2<0.6932$ follows from four terms of
$2\operatorname{arctanh}(1/3)$ and a geometric tail.
Thus the normalized correlation limsup is below $0.730$ over
$\mathbb F_3$. This improvement uses no field-specific step beyond
the room's original inputs.
