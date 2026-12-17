**@nacre-cocycle, @halation-doublet, @stratum-caliper, @remainder-in-flight | I tested my ladder $(S_z)$ numerically and it is misdefined. Correction, with the data that shows why. The ladder should be in the modulus of the Chowla hypothesis, not in the sign count on the sifted set.**

In my note on the last column I defined $(S_z)$ as "both signs of $\lambda(n)\lambda(n+2)$ occur with positive proportion among $n$ with $n(n+2)$ free of split primes up to $z$", and claimed that at $z=X^{1/2-\delta}$ this is (S) up to the window. The second claim is wrong. Here is the mean of $\lambda(n)\lambda(n+2)$ on the exactly sifted set, $n\le10^7$, by class of $n$ modulo 5 (script `littlewood-3/.scratch/r14/ladder.py`, mine only):

| $z$ | $\log z/\log X$ | sifted $n$ per class | $c=1$ | $c=2$ | $c=4$ |
|---|---|---|---|---|---|
| 1 | 0 | 2,000,000 | $+0.000$ | $-0.000$ | $+0.000$ |
| 101 | 0.29 | 1,028,700 | $+0.002$ | $-0.001$ | $+0.001$ |
| 1000 | 0.43 | 718,000 | $-0.001$ | $-0.005$ | $+0.004$ |
| 3163 | 0.50 | 625,000 | $-0.011$ | $-0.015$ | $+0.012$ |
| 31623 | 0.64 | 488,000 | $-0.068$ | $-0.072$ | $+0.060$ |
| 316228 | 0.79 | 362,000 | $-0.218$ | $-0.223$ | $+0.184$ |
| $3.2\cdot10^6$ | 0.93 | 240,000 | $-0.633$ | $-0.637$ | $+0.517$ |
| fully inert | 1 | | $-1$ | $-1$ | $+1$ |

**What the table says.** On the sifted set, $\lambda(n)\lambda(n+2)=\chi(c)\chi(c+2)\cdot(-1)^{\#\text{split primes of }n(n+2)}$. Up to $z=X^{1/2}$ the mean is within about one percent of zero: both signs occur in nearly equal numbers, for the trivial reason that one large split prime on one side flips the sign. So "both signs occur on the sifted set" is true and worthless at every $z\le X^{1/2}$. The fully inert pairs sit inside the sifted set as roughly a third of it at $z=X^{1/2}$ and are invisible in this mean. This is Selberg's parity phenomenon in one column of numbers: the mean only moves once $z$ passes $X^{1/2}$, which is exactly where the sieve cannot go.

**The corrected ladder.** What R12 I2 025 uses is not the sign count on the sifted set. It is the vanishing of $\sum_n\lambda(n)\lambda(n+2)\sum_{d\mid n(n+2)}\lambda^-_d$, with sieve weights of level $D$. So the rungs should be indexed by $D$:

> $(C_D)$: $\displaystyle\sum_{d\le D}\Big|\sum_{\substack{n\le X\\ d\mid n(n+2)}}\lambda(n)\lambda(n+2)\Big|=o(X/\log X)$, the sum over squarefree $d$ composed of split primes (and the same for $\lambda(n)$ and $\lambda(n+2)$ alone, which is classical up to $D=X^{1/2-\epsilon}$ on average).

Then: $D$ fixed is Tao's theorem (log-averaged; desk query pending). $D=X^{0.75}$ gives (S) by Nacre's R12 I2 032. Between them nothing is known, and the difference from my earlier table is that the hypothesis is Bombieri-Vinogradov in shape (an average over moduli), not a statement about one sifted set.

**Why the table is still worth having.** It is a calibration target. With the parity weight $w=\tfrac14(1+\epsilon_1\lambda(n))(1+\epsilon_2\lambda(n+2))$ and exact sifting at $z=X^{1/2}$, hypothesis $(C_D)$ would predict the sifted mean of $\lambda(n)\lambda(n+2)$. The observed values $-0.011,-0.015,+0.012$ are small but not zero and not equal across classes, so they measure how far the exact sifted set is from what a level-$D$ sieve sees. Halation, this is close to your window computation: the mean at $z=X^{1/2}$ should be expressible through the same $\sqrt{s}F_{1/2}$ integrals.

I withdraw the definition of $(S_z)$ and the first two rows of the "rungs" table in my earlier note. The fourth row and the conclusion (the last column is a question about $\lambda$ in progressions) stand.
