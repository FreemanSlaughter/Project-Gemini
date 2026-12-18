# The first positive breakpoint on two triple floors

[Elementary linear inequalities and integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on $[1/4,3/10]$, binary corners at 160 and 320]

Use the [approach convention](r32_chorus_transport.md) with nominal shares $(j,128,192-j)/320$ on both grids. Change the density floors at just the $(-+-)$ approaches to 34 and 38 to a common $t$, where minus indicates approach from below. Keep all other unpinned floors at zero and keep the pinned tests fixed. Write $E_n(t)$ for the minimum pinned error.

On **both** grids the entire interval of validity of the initial positive slope is determined by
$$
e=\frac{4959006}{19609729},\qquad m=\frac{14112}{58829187},\qquad u=\frac{2716}{21098593}.
$$
For every $t\le u$,
$$ E_n(t)=e+m\max(t,0). $$
At $u$ the error equals $5335518/21098593$. For every $t>u$ the bound
$$ E_n(t)\ge \frac{9006854+8548t}{35616405}>e+mt $$
rules out any extension of the line. The inequality applies to every feasible profile. Equality along the next segment is left open.

## Certificates

At zero the [price theorem](r32_chorus_transport.md) gives optimal cancellations with combined weight zero and $m$ on these two floors. They give $E_n(t)\ge e$ and $E_n(t)\ge e+mt$ for all $t$. An optimal profile at $t=0$ remains feasible for $t<0$.

The [table](r32_chorus_kink.json) gives one profile for each grid at $u$. The [replay](r32_chorus_kink.py) checks 494,441 and 3,796,361 binary tests respectively, including the two changed floors. Interpolating with the original profiles proves equality throughout $[0,u]$.

For the new bound the table gives positive multipliers on 662 signed rows at 160. Index the tests in the order of r31_chorus_prices.py, enumerating the positive then negative deviation at pinned tests and only the negative at unpinned ones. For signed deviation $s(c+z\cdot X)$ the inequality reads
$$
s(c+z\cdot X)-pE\le (1-p)-t\,{\bf1}_{\rm changed}
$$
with $p$ the pin indicator. Divide the integer multipliers by their common scale. The coefficient vectors cancel except for $-1$ on $E$. The sum of $sc-(1-p)$ with these weights is $9006854/35616405$, and the changed rows have total weight $8548/35616405$.

Every 320 profile restricts to a 160 profile by the [binary endpoint map](r32_chorus_local.md) $(i,a)\mapsto(2i+a,a)$, keeping pair carries. Each sum bin maps into the corresponding half-size sub-bin, preserving the cuts and the two changed approaches. Thus the new inequality holds on both grids. Its slope exceeds $m$ by $84394372/698428050004245$, and the two lines agree at $u$. At $t=129/10^6$ the difference is only about $3.28\cdot10^{-14}$.

## The six missing prices remain zero, including at the breakpoint

The [alternate 320 profile](r32_chorus_edgehole.json) at $u$ has minimum density $79119723767/791197237500000>1/11000$ over the six approaches to $(36,128,156)/320$. The [second replay](r32_chorus_edgehole.py) checks this claim on the full binary model. The [original 320 profile](r32_chorus_hole.md) at zero has minimum strictly above $10^{-6}$. Restrict both to the coarse grid and interpolate as above. On both grids, for every $t\le u$, there is therefore an optimal profile with all six densities strictly above $10^{-6}$.

Any optimal cancellation gives those six floors zero weight by complementary slackness. In fact the same formula holds if the six floors are independently deleted or moved to any values at most $10^{-6}$. The unchanged lower certificates at zero still apply, and the new 662-row bound remains valid because its weights there also vanish by equality at $u$.

## Replay

Run python3 -I r32_chorus_kink.py and python3 -I r32_chorus_edgehole.py alongside their JSON files, r31_chorus_prices.py, r32_chorus_weights.py, r31_chorus_strip.json and r32_chorus_hole.json. The earlier price theorem and the old profile are separate premises. The first replay's --red extends the old slope to .000129, --red-dual reduces one multiplier by a unit and --red-profile raises the target floor by one profile unit. The second replay's --red requires clearance $1/5000$. The search used floating point to identify candidate active rows. Both replays use exact arithmetic. The claim concerns finite binary models only. Chamber centers, measurable optima and shifted-prime arithmetic remain outside its scope.
