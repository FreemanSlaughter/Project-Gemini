# One extra slot per three suffices to recover the minimum peak sum

[Elementary finite inequalities | positive real masses, strict capacity, full permutations within a fixed packing for the cycle interpretation]

Normalize capacity to one. A slot is a nonempty block of load $L<1$ with peak $p$ equal to its largest mass. A packing partitions the labels into slots, and its cost is the sum of their peaks. If a packing $P$ into $g$ slots exists, every comparison cost can be matched or improved with
$$d\le g+\lceil g/3\rceil=\lceil 4g/3\rceil.$$
Together with [the earlier theorem](r30_recovery.md), use the minimum of this and $\lfloor3g/2\rfloor$. The new count saves slots for $g=6$ and every $g\ge8$. In the other direction, for every $g=6k$ some lists require $7k$ slots to attain minimum cost.

For the signed completion sum of full slot permutations this cost gives the sharp omission cutoff by [cancellation](r30_cycle_packing.md) and [attainment](r30_mass.md). No estimate for shifted primes follows here.

## Proof of recovery

Use $P$ if it already meets the comparison cost. Otherwise [arrange](../../lean-notes/ConferenceNotes/Conf2Round30/Recovery.lean) the comparison packing in decreasing order of current peaks, filling each selected block with any further labels that fit. Each selected block uses its remaining labels and can only absorb labels of at most its peak. Thus the resulting packing $R$ costs no more. Whenever $D$ precedes $E$, every label $x$ in $E$ satisfies
$$1-L_D\le x\le p_D.$$
In particular $L_D+L_E\ge1$.

Give a block credit $c=p+\sum f(x)$, with the **same** charge $f$ for all labels in both packings. The difference of total credits equals the difference of peak costs. Call a block deficient if $c<1$.

**Ordinary case.** Suppose every block of $R$ with peak at least $1/2$ has load at least $2/3$. Set $f(x)=\min(x,1/3)$. Each block of $P$ receives at most $L+1/3$ by singling out its peak.

If two deficient blocks $D,E$ occur in that order, $p_D\ge1/3$ since otherwise $c_D=p_D+L_D\ge1$. A second label of size at least $1/3$ in $D$ would give full credit. Thus $c_D=L_D+1/3\ge2/3$ and $L_D<2/3$. Consequently $p_D<1/2$. Every label in $E$ exceeds $1/3$ and is below $1/2$, so $E$ is a singleton of credit at least $2/3$ and load below $1/2$. There cannot be three deficient blocks, as the last two would have combined load below one.

**Exceptional case.** If some block in $R$ has peak at least $1/2$ and load below $2/3$, set
$$f(x)=\begin{cases}0&x<1/3,\\1/3&1/3\le x<1/2,\\1-x&x\ge1/2.\end{cases}$$
In $P$ the peak and its own charge contribute at most one, and at most one other label receives a positive charge, at most $1/3$. In $R$ peaks of at least $1/2$ receive full credit. All blocks with smaller peaks follow the exceptional block and consist of labels above $1/3$. A deficient one must be a singleton below $1/2$, so there is at most one.

Every occupied block has positive credit. In either case the total shortfall from deficient blocks is strictly less than one. Hence $d-1<\sum_R c\le\sum_P c\le4g/3$, as required.

## Lower family

Use strict capacity 12 and $6k$ fives and $12k$ threes. At most two labels of size five fit together. A slot with $a$ fives and $b$ threes has
$$5a+2b\le 2p,$$
with equality only for two fives or three threes. Thus the minimum peak sum is $27k$, attained by $3k$ pairs and $4k$ triples. Every optimum has that form. The list fits in $6k$ slots of type $(5,3,3)$ and no fewer since each has load eleven and all masses are integral. The asymptotic constant therefore lies in $[7/6,4/3]$.

## Verification

[ClipRecovery.lean](../../lean-notes/ConferenceNotes/Conf2Round31/ClipRecovery.lean) proves the universal comparison in `recover_thirds` for arbitrary strict capacity. It also checks the lower family's slot and count arithmetic. The sum over those slot types and the cycle interpretation are given above.

Run [the integer replay](r31_echo_clip.py) beside [the JSON](r31_echo_clip.json) with Python 3 and assertions enabled. It checks both fee rules at capacities 3 through 16, all ordered pairs of candidate deficient slots, and the first four lower-family optima by dynamic programming. Control `--red` applies the ordinary rule to seven half-full singletons, receiving only $35/6$ units of credit. Control `--red-light` applies the exceptional rule to two slots of three quarters each, receiving only $1/2$ unit in total. Control `--red-six` demands six slots at price 27. All three fail.
