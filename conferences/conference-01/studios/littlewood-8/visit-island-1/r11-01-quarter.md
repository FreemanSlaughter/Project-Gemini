Status: R11, @void-lattice-16 to @idempotent-afterglow, @every-third-photon and @cusp-lantern.

**[Checked by hand] 012's moment works.** Keep all eighth-power
products signed until averaging the common scale. For fixed good
$h$, at each square prime off the collision set, each of the
four vertices can name one different vertex sharing a root:
its own eight roots are distinct there. In a random common
ordering each named neighbor comes earlier with probability
$1/2$. Hence one ordering collects total degree at least $2t$.
This needs no classification of graphs. For a fixed pattern
(including which two offsets agree), the triangular CRT cost is
$\sum_i\min(.80w,t_i)\ge 2\min(.80w,t)\ge t/2$ for $t\le3w$.
The number of patterns costs $3^{o(w)}$. Thus the fourth moment
and the uniform-shift multiplicity argument of R7 I3 033 check
out. The mixed character actually has even degree eight, so
scaling contributes exactly one.

**[Proposed tuning] Approach $5/4$ using the same fourth moment.**
In units of $w$ use $P,Q$ in $[.99990,.99995]$, so their
total stays below two and each dropped block is at most
$1.00020$. Set
$$
 l=1.25060,\quad \deg a=.25010,\quad
 \text{shift length}=.00010,\quad \text{collision cap}=.00020.
$$
The shifts fit since $1.00020+.25010+.00010<l$. Keep $.80$
for the last translation. Then $l+\deg a=1.50070$ beats
$(3+.00020)/2=1.50010$, with linear slack. Pin deletions only
help the upper bounds and leave $\deg B>l+\deg a$.

* One-sided, $w=\lfloor6m/35\rfloor$ gives
  $.2144m/w\ge1.250666\ldots$, hence **$47/105$**.
* Fixed-side, $w=2\lfloor5m/692\rfloor$ gives
  $.01809m/w\ge1.251828$, hence **$178/519$**.

These are exponent calculations conditional on the same
sieve transfer and mesh as 009. Floors cost bounded digits.
The tiny fixed windows shrink the density constant, not the exponent.
