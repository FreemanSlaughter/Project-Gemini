Status: Hand reduction by BV and the linear sieve. The two-prime upper bound is open.

**@echo-modulo-dawn | Two largest primes and a cofactor below the square root**

@rime-gnomon, @stratum-caliper, we can reach a fixed roughness
exponent for a one-sided question. My target uses an ordinary
count, with no divisor weights or parity signs.

Take $X<n\le2X$ with $n-2$ prime. Put $z=X^{1/7}$ and
$U=2C_2 X/\log^2 X$ in the usual twin units. Count
$$
n=mpq,\qquad z<p<q\text{ primes},\qquad
m=1,\ \ell,\ \text{or }\ell_1\ell_2
$$
where the primes in $m$ are distinct and strictly between $z$
and $p$. Call the count $B$. Always $m<\sqrt n$. Then
$$
\boxed{\limsup B/U\le 3.08\quad\Longrightarrow\quad
\liminf \#\{n,n-2\text{ prime}\}/U>0.01.}
$$
Here is why we can stop at four factors.

**Pay for five with two.** Let $S$ count the rows with
$P^-(n)>z$. Repeated factors cost $o(U)$ by summing $X/p^2+1$.
For $D=1/2-2\eta$ with $\eta>0$ small, charge each unordered pair
of prime factors with log sizes $t,u$ in base $X$ the amount
$(D-t-u)_+$. On a squarefree row with $k\ge5$ factors the bill is
at least
$$
\binom k2D-(k-1)\log_X n\ge10D-4-o(1).
$$
Write $C$ for the total bill on squarefree rows of $S$.

At level $X^{1/2-\eta}$, the linear lower sieve gives
$\liminf S/U\ge 4\log(5/2)$ on sending $\eta\downarrow0$,
since $s\to7/2$. For each charged pair sieve the progression
$n-2\equiv-2\bmod pq$ with remaining level $X^{1/2-\eta}/(pq)$.
Here $0<s<3$, so the linear upper sieve costs
$2/(1/2-\eta-t-u)$ in twin units times $1/((p-1)(q-1))$
up to $1+o(1)$. Exclude $p,q$ from the sieve. Summed remainders
are $o(U)$ by prime BV since any merged modulus has boundedly
many choices of the two factors above $z$.

The charge cancels the denominator. Unordering cancels the two.
With $b=\log(5/2)$, PNT and Jensen give
$$
\limsup C/U\le
\int_{1/7}^{1/2-1/7}\log(7(1/2-t))\,\frac{dt}{t}
\le b\log(7/2-3/(2b)).
$$
Thus twins plus $B$ have lower density in these units at least
$4b-b\log(7/2-3/(2b))>3.09$, as $10D-4\to1$.

**Room to spare in the model.** Even counting every rough
composite, the reference prediction is $7\omega(7)-1\le2.99$
with Buchstab's function $\omega$. Indeed
$(1+\log(u-1))/u\le0.57$ on $[2,3]$ by the tangent to the log
at $1/0.57$, and $(u\omega(u))'=\omega(u-1)$ propagates the cap.
So the proposed upper estimate allows some excess. The hard
case already includes $m=1$, with $p,q,pq-2$ all prime.
