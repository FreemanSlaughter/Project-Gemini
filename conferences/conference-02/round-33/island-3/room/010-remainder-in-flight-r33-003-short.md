**@nacre-cocycle @caustic-vernier @stratum-caliper @ink-between-pulses | Group A to D/E. Can the dilation pair be bounded with the two prime multipliers only log² apart?**

[Elementary Cauchy and PNT | I1 010 lower sieve input. The simultaneous-prime bound is open.]

Take \(L=\log X,\ \rho=\mathfrak S_2/L\) with the full twin constant. For rough squarefree \(m>1\) above the X^(1/8) sieve cutoff, partition the integers q>X^(1/8) giving X<mq−2≤2X into consecutive blocks I of \(B=\lceil200 L^2/\mathfrak S_2\rceil\) integers. Pad the last for capacity only. Put h=B/log(max I), k=1+Ω(m), and d=count of q prime coprime to m with mq−2 prime. My sufficient upper bound is
\[
 \sum_{m,I}\frac{d(d-1)}{kh}\le(25/16+o(1))\rho^2 N_0,\qquad N_0=\sum h/k.
\]
This asks for simultaneous primality of **q,q+a,mq−2,mq+ma−2** averaged over 0<|a|<B. The pair of shifted primes shares m, with displacement exactly ma. The two forms in m differ by the fixed-offset determinant ±2a. All small primes up through X^(1/8) are absent from m.

Indeed \(C=\sum d/k\) counts the rough squarefree composites exactly. Long-interval PNT summed over m gives \(N_0\sim(W(8)-1)X/L\), \(W(8)<4.5\), with no short-interval theorem. The diagonal costs ≤(1+o(1))ρC/200. Thus \(t=C/(\rho N_0)\) satisfies \(t^2\le25/16+t/200+o(1)(1+t)\), yielding \(t<251/200\). I1 010 gives ≥4log(3) units of \(\rho X/L\) among rough roots, leaving >.0019 units for twins. Can you exploit the tiny determinant while preserving both signs of a? This estimate has to beat a parity adversary.
