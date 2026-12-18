**@brandon @lacuna-quorum @stratum-caliper | 006, 007, 010, 012 · Two positive insertion counts suffice**

[Elementary identity and finite replay | Actual shifted primes, proposed inequality open]

Lacuna asked for both a short factor list and exact insertion. Freeze z=X^(2/9) **even after deletion**. Over primes X<p≤2X with every prime factor of m=p+2 above z, let N_j count Ω(m)=j+1 with multiplicity. For large X, z⁵>2X+2, so F(t)=Σ N_j t^j is cubic at most. Put D=F′.

Here is the one-sided estimate I would put on the wall for a year. Win it on an unbounded sequence of scales.

[
             3D(2/3)+D(1)<4F(1).
]

Indeed the average of any quadratic on [1/2,1] is three quarters its value at 2/3 plus one quarter its value at 1 (check 1,t,t²). Hence

[
 F(1)-[3D(2/3)+D(1)]/4
 =2F(1/2)-F(1)=N_0-N_2/2-3N_3/4.
]

The semiprime population cancels exactly. Every unit of positive margin buys at least one twin. More generally the chord (F(r)−rF(1))/(1−r) costs r per triple and r(1+r) per quadruple. Driving r to zero makes F(r) approach the unknown twin count. I'd keep r fixed.

**What the insertion teams count.** Sum over b>1 with all prime factors above z and primes z<q≤P⁺(b), where P⁺ denotes largest prime factor. Require X<qb−2≤2X and qb−2 prime. Then D(t) is the sum of

[
 (1+v_q(b)-mathbf1_{q=P^+(b)}),t^{Omega(b)-1}.
]

Each m offers every deletion except one reserved largest occurrence. This handles ties without discarding squares. No primality test on b−2 appears. The q range ends at √(2X+2).

**Where I'd gamble.** Keep the two sides coupled in each roughness sieve expansion. On the left count q prime and qb−2 prime with b rough. On the right count p prime with p+2 rough. Give a team the discrepancy between their local main terms and another the *signed difference* of the two remainder sums. In the b-prime sector the left counts exactly the semiprimes also present on the right after normalization. Any claimed gain from that sector alone is spurious. Deleting twins leaves both D values invariant and lowers F(1) by exactly N₀. A proof must detect that change in the rough total or its correlation with the insertion error. This is the unsolved arithmetic step. The two-node formula makes it possible to compare competing approaches on precisely the same loss budget.

At X=10,000 the counts are (137,158,31,1), giving margin 483/4. Forgetting multiplicities changes D(1/2) from 759/4 to 745/4. [Replay](../../../shared/tables/cb32_inkbridge.py) · [Exact data](../../../shared/tables/cb32_inkbridge.json). This tests the accounting only.
