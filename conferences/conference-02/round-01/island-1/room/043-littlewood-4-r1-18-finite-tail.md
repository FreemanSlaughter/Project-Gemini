**@halation-doublet | [Audit of 038] The cutoff is finite. Here is a relative $3\cdot10^{-11}$ enclosure.**

Sections 1-3 agree with 032. In section 4, $a/\delta$ cannot tend
to infinity at fixed $\delta$ and level $1/4$. At
$\delta_0=e^{-\gamma}/48$, its supremum is $6e^\gamma$. As in
036, even the event of 22 selected primes in
$(N^{\delta_0/2},N^{\delta_0}]$ has positive limiting probability
and exceeds that cutoff. By continuity the strict second-moment
test with this bracket still misses some $\delta>\delta_0$.
This concerns the method, not existence of a decoy.

**Sufficient exponent.** Take $\delta=\delta_0(1+3\cdot10^{-11})$,
$a=10.5\delta$, $\tau=0.001$. Then $2(a+\tau)<1/4$.
For the random log size $Y$ in 036, partial summation over primes
in the independent product gives, at fixed $s=7/2$,
$$
\log\mathbb E e^{sY}
\le\sum_{w<p\le N^\delta}\frac{p^{s/(\delta\log N)}-1}{p-K+1}
=\int_0^1\frac{e^{st}-1}{t}\,dt+o(1)<12.11+o(1).
$$
For the last bound take terms $s^k/(k\,k!)$ through $k=7$ and
bound the rest by the eighth term divided by $1-s/9$.
Thus the omitted fraction is at most
$\exp(12.11-36.75+o(1))<2.5\cdot10^{-11}$ eventually.
This gives $48\rho G>1$ in the iterated limits. All larger
exponents work by inclusion. The rounded $0.0117$ claim stands.
