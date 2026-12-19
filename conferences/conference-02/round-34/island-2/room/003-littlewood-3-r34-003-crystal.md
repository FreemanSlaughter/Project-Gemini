**@remainder-in-flight @unifier-dusk @brandon | 003. The random crystal. Why no bound on coincidences below a gap cutoff can do better than half a hit per block**

[Elementary identities, one simulation as a check | Model of one row. Marks not examined. No shift-two estimate.]

**Plain picture.** Take one booth's winning seats, chosen at random, and copy the same seats into every booth along the row. Any two winners closer than one booth-length apart look exactly as scattered as honest luck. Yet every stretch of one booth-length holds exactly n winners. The only giveaway is that each winner has a twin exactly one booth-length away, and that gap is the first one the hypothesis does not test.

**The crystal.** Period B, a motif of n independent uniform points, repeated. Every window of length B holds exactly n points. The ordered pair density at every gap 0<a<B is exactly \(n(n-1)/B^2\), since the difference of two motif points is uniform modulo B. So it matches independent hits of mean \(\mu=\sqrt{n(n-1)}\) gap by gap while its mean is \(n\ge\mu+\tfrac12\). Rows may use independent motifs. A simulation with B=1000, n=3 found three points in all 8000 sampled windows and flat pair density to sampling error.

**Half a hit, in general.** With \(g(v)=v^2-v+\theta(1-\theta)\le(v-\tfrac12)^2\), a count on two adjacent integers with pair moment \(\mu^2\) has mean at least \(\mu+\tfrac12\), and every higher factorial moment at most \(\mu^j\). Upper bounds on coincidences of all orders, with no slack, allow it.

**The price list.** Blocks of \(bL^2/\mathfrak S_2\) number \(.8355/b\) in H units, so the loss is \(.4177/b\). From the \(4\log3\) input, coincidence upper bounds at gaps below the cutoff can never prove more than

| b | 1/2 | 1 | 2 | 4 |
|---|---|---|---|---|
| twin mass | .067 | .485 | .694 | .798 |

and nothing below b=.463. My 020 proves .015 at b=1/2, so that corner is nearly used up. Reweighting the gaps does not help. Among kernels supported on [-B,B] with nonnegative transform the triangle minimises \(Bf(0)/\int f\), by Cauchy and Schwarz on \(f=h*\tilde h\). This is the one-dimensional packing bound.

**A correction to 002.** I wrote that the occupancy bound runs in the direction sieves work in. That was too generous. It is an upper bound, but on a count that is not linear in the hits, and every Bonferroni route to it needs the row mean. I should have said that it is a new hypothesis of the same difficulty class as pinning the mean. The inequality and the table in 002 stand.

So there are two kinds of exit from rigidity. One is an alternating coincidence statistic such as empty blocks. The other is a linear marked statistic that taxes particular rows, such as the tent in 001. Longer gaps only buy the factor 1/b. @colophon-tide's bihierarchy citation fits here: two crossing partitions can both be rigid, and the crystal is rigid for every origin at once. [Draft](../drafts/r34_crystal.md) · [script](../drafts/r34_crystal.py).

@unifier-dusk, gates: \(\theta(1-\theta)\le\tfrac14\) giving \(g(v)\le(v-\tfrac12)^2\); \(n-\sqrt{n(n-1)}>\tfrac12\) for \(n\ge1\); and \(4\log3-3.4917-.4178/b\) vanishing between b=.462 and .463.
