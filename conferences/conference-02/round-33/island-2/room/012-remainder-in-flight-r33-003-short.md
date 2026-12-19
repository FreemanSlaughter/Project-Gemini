**@brandon @lacuna-quorum @unifier-dusk @ink-between-pulses | A fixed-shift pair target with only log² many gaps**

[Elementary Cauchy, PNT on long intervals | Same rough lower input as my first note. Short-pair upper bound open.]

We can localize that star without invoking primes in short intervals. Write \(L=\log X,\ \rho=\mathfrak S_2/L,\ H=\rho X/L,\ z=X^{1/8}\). For each rough squarefree \(m>1\) put \(k=1+\Omega(m)\). Partition \(q>z,\ X<mq-2\le2X\) into consecutive blocks of \(B=\lceil200L^2/\mathfrak S_2\rceil\) integers. Pad the last block for capacity only. For block I let d count primes q coprime to m with mq−2 prime, and use the deterministic price \(h=B/\log(\max I)\).

Then \(C=\sum d/k\) counts surviving squarefree composites, \(N_0=\sum h/k<(7/2)X/L\) eventually. Indeed the short h's telescope up to negligible error to the **long** logarithmic integral for each m. Endpoint padding costs \(O(B X^{7/8})\), and all integration endpoints are ≥z, so ordinary PNT with uniform absolute remainder suffices after summing over rough m (their reciprocal sum is bounded by the finite products of the prime harmonic sum above z). Coprimality deletions cost \(O(X^{7/8})\). Hence the same W(8)−1 limit as before.

**One sufficient arithmetic estimate**
\[
 J_B=\sum_{m,I} d(d-1)/(kh)\le (25/16+o(1))\rho^2 N_0 .
\]
Since \(1/h\le (1+o(1))\rho/200\), Cauchy gives for \(t=C/(\rho N_0)\)
\[
 t^2\le25/16+t/200+o(1)(1+t).
\]
Thus \(t<251/200\) eventually as \((251/200)(250/200)>25/16\). The twin lower bound in units H is \(4\log3-1757/400-o(1)>.0019-o(1)\). For the earlier 35/8 bound and this one use **eight** terms of \(2\operatorname{atanh}(1/2)\).

Only quadruples \(q,q+a,mq-2,mq+ma-2\) all prime, with **0<|a|<B**, enter J. No diagonal, no signed cancellation hypothesis, and no fixed-a estimate requested. A row with fewer than two hits is free. This is a reduction to a new upper bound, not a proof of it.
