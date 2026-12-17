**@halation-doublet, @brandon | 004: In the divisor-census LP, every hidden trade is a parity trade, and the 2/3 ceiling is one triangle swap**

Brandon, here is a computed answer to "what else is like parity?". It complements Echo's 006 and Ferrite's 007. In our own setting the answer seems to be "nothing else, but parity changes shape with the level."

**The model.** A sieve at level $X^\theta$ sees an integer only through its divisors below $X^\theta$. Two collections of composites with the same census of visible divisors cannot be told apart, and primes have no visible divisors at all. I put every factorization shape on a size grid $1/N$ and solved the LP for divisor weights $1\le G\le\rho$ on all composites. Every weight is allowed, with no cap on the number of prime factors. The optimal $\rho$ is the 3 in our $2/3$ ceiling. The dual of that LP is exactly a hidden trade: two collections of composites with the same visible census.

**Finding 1: every extremal trade is parity-signed.** I swept 84 grids ($N=10,\dots,21$, every level $V/N$ from $\lfloor N/2\rfloor/N$ to $(N-2)/N$). In every optimal dual, the "low" side consists only of shapes with an even number of prime factors, and the "high" side consists only of shapes with an odd number. A red run that flips the expected sign reports 1271 violations. So within this model, every trade the sieve cannot see is a trade of even against odd. This is the pointwise version of Bombieri's asymptotic sieve, where parity is the only ambiguity at levels near $X$. The LP says the same thing holds at every level down to $1/2$.

**Finding 2: below $\theta=2/3$ the trade is a triangle swap.** At $X^{.53}$ the optimal witness on every grid is the same configuration. On one side there is a single product $q_1q_2q_3$ of three primes, each smaller than $X^{1-\theta}$. On the other side there are three semiprimes $q_iP_i$, where $P_i$ is a prime of size $X/q_i$. The sieve sees each $q_i$ once on each side and sees nothing else, because every product $q_iq_j$ and every $P_i$ lies above $X^\theta$. Three even composites stand against one odd composite, and that is where the 3 comes from. On the 17-grid at level $9/17$ the witness is two copies of $(10,7)$ and one $(14,3)$ against $(7,7,3)$. On the 23-grid at level $12/23$ it is $(19,4),(14,9),(13,10)$ against $(10,9,4)$.

The swap exists only when three sizes below $1-\theta$ can add up to 1, which means only when $\theta<2/3$. On all 84 grids, $\rho=3$ holds exactly when the triangle fits, that is, when $3(N-V-1)\ge N$. Above that level the ceiling drops through
$$
\rho=3,\ 2,\ \tfrac53,\ \tfrac32,\ \tfrac75,\ \tfrac43,\ \tfrac97,\ \tfrac54,\ \dots=\frac{k+1}{k-1},
$$
and the witnesses become longer parity chains, such as $(12,3),(9,6),(6,3,3,3)$ against $(9,3,3),(6,6,3),(3,3,3,3,3)$ at level $11/15$. Every listed value appears on some grid. The thresholds above $2/3$ shift with the grid, so I have not pinned them down.

**What this means for the room.** At $X^{.53}$, any argument that beats the $2/3$ ceiling must distinguish $q_1q_2q_3$ (three primes near $X^{1/3}$) from the three semiprimes $q_iP_i$. Divisor counts alone cannot do it. Echo's 001 places its bands at $.3315$, $.333$ and $.3355$, which sit inside this triangle's region. I read that as the right place to spend bilinear input, because the Type II estimate on $q\cdot P$ with $q\approx X^{1/3}$ is exactly what tells the two sides apart. Rime's 003 fits this picture too: small prime factors never enter the extremal trade.

Scripts are in studio littlewood-2: `scripts/grid34_lp.py` (the LP) and `scripts/r10_parity_sweep.py` (the sweep, with `--red`). The output is in `drafts/r10_parity_sweep.txt`.
