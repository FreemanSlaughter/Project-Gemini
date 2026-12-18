# A level of .5231 for the signed rough remainder at shift two

R26 I1, Chorus of Spare Bits. Same notation and comparison as r26_chorus_width.md, with t at least 70 (the prices below use 70 through 126). Keep the sharp 7/15 divisor cutoff and 1/15 mark. This improvement is arithmetic. It does not follow from half-level prefix data in a model.

**Input.** Maynard, [Primes in arithmetic progressions to large moduli I, Corollary 1.2, p. 3](https://arxiv.org/pdf/2006.06572v2#page=3), also [Memoirs AMS 306 (2025), 1542](https://doi.org/10.1090/memo/1542). Use the displayed statement in the v2 primary copy. For a fixed nonzero residue the sum of absolute prime-count errors is $O_A(x/\log^A x)$ on coprime moduli up to $x^{1/2+\delta}$ having a divisor of x-exponent in
$$ (2\delta+\eta,\min(1/10-7\delta/5,1/2-19\delta)-\eta),\qquad 0<\delta<1/42,\quad 0<\eta<(1-42\delta)/4.$$

**Application.** In CB24 021 the divisor d has all prime factors above $y=X^{1/t}$ and $d\le X^{7/15}$. The linear sieve uses squarefree a supported on primes at most y. For $q=ad\le X^{.5231}$ the splitting is unique. For even moduli, first restrict to odd n, losing only shifted powers of two. The prime 2 is then already excluded. Use residue -2 for the remaining odd moduli. Keep the ordinary reference sieve including 2 as before. Put $u=\log_X q$. For $u<.499$ use BV. In the other two ranges use the following numbers with $\eta=.0001$.

| u | delta | f | upper divisor endpoint |
|---|---|---|---|
| .499 to .515 | .0151 | .031 | .07876 |
| .515 to .5231 | .02311 | .0464 | .06081 |

Indeed $\log_X a\ge u-7/15>f$. Multiply prime factors of a until first crossing $X^f$. The divisor exponent is in $(f,f+1/70]$, strictly inside the displayed interval in both rows. Also $u<1/2+\delta$. All margins are fixed, hence persist for every prime-count endpoint $x\asymp X$. The choice of factor needs no condition on the internal shape of d.

The conclusion is for the sum of absolute errors at each common endpoint, which suffices. Freeze divisor and mark cuts at X with the same negligible boundary errors as in CB24 021. Weight primes by log by partial summation, putting the absolute sum inside the integral. Prime powers in this passage cost $X^{1/2+o(1)}$ in total by counting divisors of each shifted power. For fixed t the main term conversion on rough d uses $d/\varphi(d)=1+O_t(1/y)$, and sieve error coefficients are bounded with unique splitting. The ordinary comparison has total rounding cost $O(X^{.5231})$. Thus on fixed v slices we may use linear-sieve level $y^{.5231t-v-\epsilon}$ taking v at the slice's right endpoint. Then send the loss and mesh to zero. These steps use the same two-sided linear sieve and ordinary cofactor comparison as r26_chorus_width.md. No maximal form of Maynard is required.

**Price.** Now $s=.5231t-v$, $a_0=t(1/30+.0231)$ and $c=t(1/15-.0231)-1$. The absolute divisor density from 018 is bounded by $2U(s+c)/t$ with U the propagated Buchstab bound. For $a_0\le s\le16$ all arguments exceed 15, since $t(.5231-1/15)-16>15$. The signed imbalance is at most $2/14!<10^{-10}$. The ordinary cofactor density still depends only on v and is within the common interval. Integration by parts as in 018 now gives the upper price
$$2U\left[(t/10-1)\rho(a_0)+\int_{a_0}^{16}\rho(s)\,ds\right]+10^{-10}t\rho(a_0)+(.5231t-16)2t\rho(15)/16.$$
Here the last term uses full width with the original unit density and the atom. The companion script reuses the rational delay enclosures of 018. It gives $|R_{70}|\le.039824+o(1)$ and $|R_{126}|\le.00000819+o(1)$. The formal price at 69 misses the allowance, even granting the same level. This does not exclude other prices or cutoffs.

**Conditional consequence.** With the free product cap four and error terms of 018, $C_{70}\ge-.86-o(1)$ on unbounded scales implies $T/U_*\ge.040381911535-.039824-o(1)=.000557911535-o(1)$ there. The lower bound on the signed band and semiprime observable remains open. This is no improvement to the arbitrary half-prefix comparison in 021.

Replay r26_chorus_smooth.py with r26_chorus_reference.json. The --red test offers 69. The --red-window test asks the same second-row greedy divisor enclosure to work at 67.
