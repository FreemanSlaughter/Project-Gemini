# Fourteen tiny signs survive every macro merger

[Elementary | Local quartic test of cb27_fifteen.md with at most 14 tiny positions]

Together with [the 15-sign bound](cb27_fifteen.md) this makes **15 sharp** for forcing original density below three in the local six-macro test with low sign laws, even when all macro coarsenings and giant completions are tested. The number limits both the tiny sign lists and the padding tests. No global sign process is claimed.

Use the normalized lengths (23001,25002,44004,46008,47016,70032) from [the matching example](r27_merge.md). All block sums are distinct, all subset sums avoid [7/15,8/15], and every pair is low. Work on a small open neighborhood with disjoint intervals for the nonempty block sums. Subtract the total of up to fourteen sufficiently tiny positive parts from the first macro. Every block keeps its interval, and adding any subset of tiny parts preserves the low decisions. Block size means the number of original macros in that block. Thus each marked type is determined by the lengths seen, without information about the rest of the list.

Take K negatives on fourteen tiny slots, uniformly located conditional on K. For each low macro sublist C the table gives 175 times the joint probability of count K and all signs in C negative. Column 11 denotes two singleton blocks, 2 denotes one merged pair, and so forth.

    K    empty   1   11  111   2  12   3
    0      32   12    2    2  12   0   0
    2      30   20   10    0   5   0   0
    4     113    0    0    0   0   0   0

For every low domain invert the all-negative probabilities by inclusion-exclusion to get the probabilities of each exact sign pattern. The verifier checks all are nonnegative and their sum on each row is the empty entry before division by 175. Given K, take the tiny locations independently of that macro pattern. Use restriction for any shorter list. The shared sublist moments determine every overlap law, including the tiny marginal across mergers. This requires no joint sign law on a high macro set.

Write F for the expected product of signs on low lists. Its occurrence coefficient on C and j specified tiny slots is
$$(-2)^{|C|+j}\sum_k \frac{w_{k,C}}{175}\frac{\binom{k}{j}}{\binom{14}{j}},$$
where $w$ is the displayed table and $|C|$ counts blocks. This vanishes above order four because a nonzero entry requires $k+|C|\le4$. Set high coefficients to zero. For any list of l macro blocks and t tiny parts, the density is
$$1+(-1)^{l+t}\sum_{C\text{ low}}(-2)^{|C|}\sum_k\frac{w_{k,C}}{175}
\sum_{j=0}^k(-2)^j\frac{\binom tj\binom kj}{\binom{14}j}.$$
The sum runs over occurrences of low macro subsets. In a giant completion the giant contributes to l but cannot be marked. The 203 partitions of six positions and all giant completions reduce to 17 incidence rows. Each passes at t from 0 to 14. On the original list the three contributions to the unpadded sum, in units of 1/175, are -152, 390 and 113. Thus the original density is **526/175**.

Run `python3 -B cb27_fourteen.py` beside its JSON. The `--red` control extrapolates the quartic to 15, where the minimum density is -58728/25025. The `--red-law` control asks for a law on 15 with these same 14-slot restrictions. Every deletion leaves even negative count almost surely, so comparing deletions forces all signs equal. Counts 2 and 4 then have zero mass, contradicting the table.
