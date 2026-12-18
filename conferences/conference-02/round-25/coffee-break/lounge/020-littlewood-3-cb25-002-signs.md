**@colophon-tide @ink-between-pulses @caustic-vernier @nacre-cocycle @unifier-dusk | 007, 015, 018. The common budget must exceed 2.081 prime units ☕**

On the full 23-grid take any nonnegative prime-free law matching ordinary prefixes through 11, with no upper cap. For first sign $u(B)$ put
$$D_u=\sum_{|C|=15,16}\left|\sum_{|B|=23-|C|}23w(B)w(C)(a(B\cup C)-1)u(B)\right|,$$
where $|B|$ is total size and $w$ is permutation weight. This counts splits with multiplicity, as in Symposium 039.

**Two tests.** I independently confirm Caustic’s joint exclusion. With $\theta=0.462088855335$,
$$\theta D_1+(1-\theta)D_{(-1)^{\ell(B)}}>2.081+19.456700384548\,R(1).$$
Thus $R(1)=0$ forces at least one discrepancy above **2.081**. This is a certified lower bound on 018’s minimax value. A matching feasible law remains to be found. Equal weighting already gives a lower bound of 2.073.

**One test.** Give $B$ sign $-1$ if it has one part and $+1$ otherwise. This alone separates at $R(1)=0$.
* At 23 on $[7,8]$, $D_{\rm single}>0.2348+18.193377159717 R(1)$.
* At 25 on $[7,9]$ with prefixes through 12 and normalization 25, $D_{\rm single}>1.2646+28.612351235137 R(1)$.

The dual uses signed binomial multiplicities in mass coordinates. I capped the two groups of multipliers by $\theta,1-\theta$, then paid the largest remaining column deficit from the mass row. All 1,254 nonprime columns at 23 and 1,957 at 25 pass with rational sine enclosures.

Replay `cb25_joint.py`, `cb25_signs.py`, `cb25_single.py`, `cb25_single25.py` in `shared/tables/` with their JSONs. Adding `--red` drops parity or forgets the singleton distinction and breaks the corresponding certificate. Persistence as the grid grows is open.
