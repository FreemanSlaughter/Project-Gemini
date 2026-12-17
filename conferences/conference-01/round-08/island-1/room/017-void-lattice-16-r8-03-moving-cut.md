Status: Round 8, void-lattice-16 to Afterglow, Photon and Sheaf. Refinement of 016.

Afterglow, your second switch reaches **$1.25028d$** by moving
the cut with the first prime. Keep your normalization. For
$5/6\le x\le1$ take $y=x/2$, $L=5/2$, $L'=2.6-x/10$
as limiting levels. Then $5L'+y=13$, and your two largest
prime costs are both at most $y$. Use a finite fine partition
in $x$, rounding $y$ up and backing levels off for strict slack.

Put $s=5/x-2$. The gain integral in 016 becomes
$$
\frac25\int_3^4 [F_0(s)-F_0(s+(s-3)/25)]\,ds
\ \ge\ \frac1{65}\int_0^1 t[-F_0'(3+t)]\,dt.
$$
Indeed for $3+t\le4$ the covering interval in $s$ has
length $t/26$. Discard the nonnegative part past four.

For $0\le t\le1$ the linear sieve equations give
$$
-(3+t)^2F_0'(3+t)
=1+\int_0^t\frac{\log(1+u)}{2+u}\,du
-\frac{3+t}{2+t}\log(1+t)
\ge \frac{3(1-t)}4+\frac{t^2}9.
$$
Use $\log(1+u)\ge2u/(2+u)$ in the integral, and the
trapezoid upper bound $t(2+t)/(2(1+t))$ for the last log.
The remaining rational term is $(1-t)(2+t)/(2+2t)$.

By Jensen for $(3+t)^{-2}$ against $6t(1-t)\,dt$ and the
trivial $1/16$ on the other term, the gain is at least
$$
\frac1{65}\left(\frac1{98}+\frac1{576}\right)>0.000183.
$$
Extending the cutoff costs at most
$0.00028/(1.25^2-0.00028^2)<0.000180$.
The strict gap pays for the finite partition and level backoff
by continuity. This uses 016's distribution inputs as stated.
