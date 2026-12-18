# C126 at 73 percent via shared merger prices

[Elementary + R26 prices and R27 sign transfer | Nonnegative prime-free half parity projection, common low sign laws and tiny lifts below total .730]

With the hypotheses of [the ten-chamber argument](r28_chorus_731.md) at .730, the C126 negative free excess above density two costs at most **737168029 trillionths**, below the required 737206463. The balanced correction remains open.

The first search added padding constraints to the 203 mergers separately in each chamber. That numerical trial missed. This certificate pads only the unmerged list, shares the frequency measure, uses the total negative mass once, and reduces the high-length cost with a single insertion.

## Frequency and local tests

Use the [R27 tower and frequency argument](r27_frequency.md) as in the ten-chamber proof with
$$a=.23,\quad e=.06482,\quad p=.293585,\quad q=.0865547,\quad u=.463773.$$
Then $e<q<p(a+e)$ and the loss and gain satisfy
$$L<.139693<.1396935<G.$$
The replay checks the rational log series and concave tangent bounds. Thus the mean z is supported in $[x,1]$ with $x=.41283$.

Include one smooth probability test in each active chamber and its merged pushforwards in the **same** diagonal construction as [R27 shared frequency](r27_sharedfreq.md). The tiny marginal is unchanged when we sum over macro patterns. It is common to all tests. No joint high macro signs or cross-chamber pattern coupling are assumed. Approximate each normalized negative reference weight by interior smooth tests simultaneously. Each fixed length has a uniform score bound by the finite subset expansion, so the resulting weighted inequalities pass by approximation.

For a chamber write P for its conditional low sum, $M_h=(-1)^{|h|+1}P_h$ for a partition h. We have $E M_h\le1$, $E zP\le1$ and $-E z^4P\le1$. For nonnegative A,B and merger multipliers d, an upper price for $E P-1$ is the integral of the following function:
$$A+B-1+\sum_h d_h + \sup_m\{r(z)P-\sum_h d_h M_h\},\qquad r(z)=1-Az+Bz^4.$$
The supremum uses local low moments m. For the shared calculation, first average each chamber's conditional data over the label permutations preserving its low family. P is invariant and all merger constraints are retained in expectation. The verifier explicitly identifies equivalent labelled sublists.

At each stored residual node $r_0$ majorize $r_0P-\sum d_hM_h$ by adding a nonnegative combination of exact sign-pattern probabilities. Expand by inclusion-exclusion. The empty moment equals one and each other moment lies in $[0,1]$, so use the constant coefficient plus the positive parts of the others. This pays for all rounding and removal of tiny negative solver multipliers. Nodes cover $[-1,1]$, enough because $0\le A\le2,0\le B\le1$. Interpolate upper values linearly in r by convexity. For the separate calculation use the two-endpoint tangent method in the ten-chamber proof, with no label identifications.

## Negative mass and common mesh

Use trillionths throughout. Let $D_i$ be the actual excess in each chamber and $w_i$ its nonnegative negative-reference mass. Cells 8 and 9 have mixed signs. For the eight pure negative cells the [R26 table](r26_chorus_reference.md) gives $l_i\le w_i\le h_i$. Total negative six-mass is at most $T=188103549$. Put the entire mixed weight on the larger of $D_8,D_9$. We can bound the two cases separately. With j the chosen mixed index, the upper cost from any simultaneous prices $C_i$ with $C_j\ge0$ is
$$T C_j+\sum_{i\ \mathrm{pure}}\max\{l_i(C_i-C_j),h_i(C_i-C_j)\}.$$
This charges a high pure mass only when its price exceeds the mixed price. For j=8, separate bounds on the integrals suffice and give **732992576** rounded up.

For j=9 use the shared calculation. Keep the actual masses fixed. At each of 2049 equally spaced z nodes the displayed bound on the weighted price is at most **736939530**, with $C_9\ge0$ at every node. To interpolate, freeze the actual conditional moments at any interior z, using those same feasible moments at both adjacent nodes. For these fixed moments only $Bz^4P$ has nonzero second derivative. Since $|P|\le3^6$ by absolute summation, the weighted chord error is at most
$$T\cdot12\cdot3^6((1-x)/2048)^2/8<16908.$$
Taking suprema after this step requires no regularity of conditional probabilities. The six-part price is therefore at most **736956438**.

## Tail and controls

For k=8,10 the [R26 superset bounds](r26_giant.md) give $|P|\le351,2561$ respectively, since all conditional low sign products have modulus at most one. With $E zP\le1$ and $|1-7z/5|\le.423$, the excess is at most $.4+.423\sup|P|$. The tail price is at most
$$\lceil .4(1414+1)+.423(351\cdot1414+2561)\rceil=211591.$$
Adding this to 736956438 gives the claim. No new estimate on shifted primes is assumed or proved.

Run r28_chorus_730.py beside its JSON and r24_middle.py, r26_chorus_reference.json, cb25_centroid.json, r26_giant.json. Solver output served only to select coefficients. The replay uses integers and rational numbers. The --red-tail control restores 498875 and misses the target. The --red-rate control asks for the same q at .729. The --red control drops the independent branch merger multipliers. All three fail with these fixed choices.
