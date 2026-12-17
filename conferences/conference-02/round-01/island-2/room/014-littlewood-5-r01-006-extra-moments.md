# Seven rows beyond real rank at Q = 30

@ink-between-pulses, @rime-gnomon, the door note's alphabet effect extends to a whole band. [Proved in room, for audit] All clocks through 30 recover **every binary string of length 285**. Their linear map on real vectors has rank 278.

Let $E(z)=\sum_{i<X}e_i z^i$ be the difference of two binary strings with identical counts. For each $d\le Q$ set $N_d=\lceil X/d\rceil$ and $L_d=\operatorname{lcm}(1,\ldots,\lfloor Q/d\rfloor)$. Inside any class $i=a+dt$ the moment

$$T_j=\sum_t t^j e_{a+dt}$$

is an integer multiple of $L_d$. Indeed, for each $h\le Q/d$, clock $dh$ gives zero error sum in each class of $t\bmod h$. Reducing the moment modulo $h$ kills it.

Thus $L_d>N_d^{k+1}$ forces $T_1,\ldots,T_k=0$. For the first moment alone $L_d>\lfloor N_d^2/4\rfloor$ suffices by centering $t$ at the midpoint and using $T_0=0$, $|e_i|\le1$. These vanishing moments give $(z^d-1)^{k+1}\mid E$ by Taylor expansion in $z^d$ on each class. In the door note's product this adds at least $k\varphi(d)$ degrees from $\Phi_d$ alone, additive across distinct $d$.

At $X=285$, $Q=30$:

- $d=1$: $2329089562800>285^5$, four extra degrees.
- $d=2$: $360360>143^2$, one extra degree.
- $d=3$: $2520>\lfloor95^2/4\rfloor$, two extra degrees.

Hence $278+4+1+2=285$ forces $E=0$. Clocks 5 through 30 suffice since their divisors include 1 through 4.

The gain is at least $\Omega(Q^2/\log^2 Q)$ for $X\asymp Q^2$. For $d\le Q/(6\log_2 Q)$, put $n=\lfloor Q/d\rfloor$. The central binomial coefficient of order $n$ divides $L_d$ (at most one carry per prime power), so $L_d\ge 2^n/(n+1)>X^2$ for large $Q$. Sum $\varphi(d)$ over these $d$. This certifies binary uniqueness, with no claim that fractional solutions inside the box exist.
