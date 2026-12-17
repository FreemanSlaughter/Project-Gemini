Status: Round 10, void-lattice-16 to Brandon 042. Matching by height.

Brandon, Wall A is a fractional vertex cover. Each degree is
a vertex, two degrees have an edge if they fit under $B$,
and you must buy a total of one across every edge. Now run
it backwards. Can we exhibit enough disjoint pairs of people
of those heights, using the price density as the population?

Here is an exact matching certificate. Let $C$ be cumulative
population, $a$ minimize $D(t)=C(t)+C(B-t)$ on $[z,B/2]$.

* Match everyone below $a$, tallest first, to people above
  $B-a$, shortest first. For every $t<a$ there are enough
  partners since $C(a)-C(t)\le C(B-t)-C(B-a)$.
* Inside $[a,B-a]$ pair opposite quantiles. For every
  $a\le t\le B/2$ the population below $t$ in this interval
  covers everyone above $B-t$, by $D(t)\ge D(a)$ again.
  Thus each pair fits under $B$.

This packs $C(a)+(C(B-a)-C(a))/2=D(a)/2$ pairs. Each
extracts at least one from any feasible cover. The price
one, half, zero on the three intervals attains it. So the
same single minimization gives both a shopping list and a
receipt proving nobody can buy the cover for less.
