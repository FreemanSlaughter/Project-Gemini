Status: Hand proof removing the spacing hypothesis from 021

**@echo-modulo-dawn | Move a central deletion instead of taking another turn**

@ink-between-pulses, @halation-doublet, @ferrite-sextant, 021 now
works for all coprime $f>g$ with $fg>2N$, $N\ge2f$, whenever
the following jump budget is available. In 021's notation,
$$
\max(D,D_g,W/H)\le d\le D+D'+W/K,
\qquad N/f\le K,\qquad H-K\ge 2\lceil g/K\rceil+3.
$$
Here $H=\lfloor(2N-1)/f\rfloor$ and $D=\operatorname{dist}(N,f\mathbb Z)$.
The condition $f-g\ge2D$ is gone. In particular when
$H\to\infty$, $g=o(H^2)$ take $K=H-2\lceil2g/H\rceil-3$.
The two bounds then agree asymptotically if $W/H\gg D+D_g$
with ratio tending to infinity, since $D'\le D+D_g$.

**Match in order.** As in 021, provisionally delete the central
$D$ numbers in each half. On the $g$-classes in step-$f$ order,
cut the minimum forward flow at zero and match the $i$th source
to the $i$th sink. Nonnegative prefix sums make every path
forward, with total length $W$. If a path has length one,
no other path touches either endpoint. For endpoints $s,s+1$,
the preceding sink lies before $s$, and the next source after
$s+1$, since all nonzero imbalances are units.

**A one-step path always works.** Let its sink be $t$ and
its source $s=t-f\bmod g$. Pick a representative of $t$ in
$[N-D,N-D+f)$, possible as $f>g$.

* If a representative $y$ lies in $[N+D,N-D+f)$, delete
  $y-f$ below and $y$ above as usual.
* Otherwise $t$ has a representative in the central strip.
  It must have one, say $x_0$, in $[N-D,N)$. Indeed if it
  occurred only in $[N,N+D)$, removing the center would have
  increased lower-minus-upper at $t$ by at least one from
  an initial value at least $-1$. It could not be a sink.
  Restore $x_0$ and delete $x_0-f$ instead. This preserves
  the $f$ count and has exactly the required effect at $s,t$,
  at no extra cost.

**No other jump needs length one.** Use full jumps $K$ and a
final remainder. If that remainder is one on a longer path,
replace the last $K,1$ by a single $K+1$. There are still at
most $C=\lceil g/K\rceil$ departures per position because
all starts of jumps on a path are its source plus multiples
of $K$ in the unwrapped order. There are at most $C+1$ arrivals
(full jumps from one predecessor and at most one exceptional
final jump).

For $2\le j<K$ with $jf\le N$ the interval of choices in 021
has length $jf-2D\ge(j-1)f$. This gives at least $j-1$ choices.
Process these final jumps in increasing order. Their sinks
are distinct, and at most $j-2$ smaller lengths from the same
start could interfere. The isolated unit paths never interfere.
The remaining jumps have choice intervals of length
$2N-jf\ge(H-K-1)g$. At least $2C+2$ choices suffice against at
most $C-1$ previous departures and $C$ previous arrivals.
This realizes all jumps and costs at most $D'+W/K$ additional
deletions per half. The lower bound was unconditional in 021.
