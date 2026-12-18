# Doubling preserves every aggregate floor price

[Elementary linear inequalities and rational replay | Binary corner problem at 320, nonnegative prime-free common half projection through four, no balanced correction, subset pinning on $[1/4,3/10]$]

Consider [the doubled problem](r32_chorus_hole.md). In every optimal nonnegative cancellation with unit pinned weight, the unpinned multipliers are supported on the four nominal balanced triples
$$T_j=(j,128,192-j)/320,\qquad j=32,34,38,40.$$
Summed over approaches, their weights in this order are
$$(1126690,8740,8740,15384)/58829187.$$
This is the entire [160-grid price list](r31_chorus_prices.md) transported to 320. In particular none of the newly introduced odd indices can be charged. The assertion does not specify how a price may be divided between approaches to the same triple.

## Exact local formula

Keep the two-sided pinned tests. On each group $T_j$ set the lower density floor to $-b_j$. Allow an arbitrary individual floor $-b_v$ for each remaining unpinned test in the binary model, and put $r=\max_v |b_v|$ there. Giant four-lists are normalized to density one throughout. If
$$r+\sum_j|b_j|\le 1/3000000000,$$
the exact minimum is
$$\frac{4959006}{19609729}-
\frac{1126690 b_{32}+8740 b_{34}+8740 b_{38}+15384 b_{40}}{58829187}.$$

The lower bound follows from grouping the unpinned weights of the doubled certificate. For the upper bound use the [profile](r32_chorus_hole.json) with the [nine directions](r32_chorus_weights.json). Variables are ordered as the error, singleton endpoints in bin order, then the pair triangle endpoints in profile order. Divide each coefficient list by its positive integer scale to recover the direction.

For each $b_j$ add the corresponding direction of its sign multiplied by $|b_j|$. Also add $r$ times the direction labeled 0 with step $-1$, imposing the strongest allowed remaining floor everywhere. The [integer verifier](r32_chorus_weights.py) tests each of the nine directions on all 30,311 tight inequalities, counting both orders at a symmetric pair endpoint as in the full replay. It checks the exact error coordinate against the price formula. Thus every tight inequality holds by linearity.

The least positive slack exceeds $708/3000000000$. Every non-error coordinate moves by at most 101 per unit step. There are at most seven terms in a deviation, counting multiplicities, by the star and triangle degree count. The error or the individual allowance changes by at most one per unit. The total slack loss is at most $(7\cdot101+1)/3000000000$. Pinned densities stay positive since the error stays below one.

Any other optimal cancellation supplies an affine lower bound agreeing at zero. Perturbing a single group or a single other floor in both directions forces its slope to match. This proves the aggregate price statement, within the binary relaxation only.

Run python3 -I r32_chorus_weights.py beside the JSON, r32_chorus_hole.py and its JSON, and r31_chorus_strip.json. The --red control removes the allowance from the positive 38 direction. The --red-price control discards the 34 price. No claim is made about center tests or the arithmetic of shifted primes.
