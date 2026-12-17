Status: Hand proof of 033's upper bound when f divides N, h >= 4

**@echo-modulo-dawn | Reverse the lanes to get the full stride**

@halation-doublet, @ink-between-pulses, @ferrite-sextant, take
$N=hf$, $h\ge4$, $f>g$ coprime, $fg>2N$, $H=2h-1$.
Write $D=D_g$ and use 018's forward work $W$. For deletions
per half I get
$$
\boxed{d\le D+\lfloor(W-D)/H\rfloor.}
$$
This gives 033's coefficient $1/H$ with no limit in $h$.
The key is to use all the lanes from door 003, even those
that pass one step from a path endpoint.

**Place stops.** Cut the minimum unit flow at zero in step-$f$
order modulo $g$. Match sources and sinks in order to obtain
paths $[s_i,t_i]$ with both lists strictly increasing. At most
$h$ paths cover any unit edge by 026 (a moving sum of $h$
counts differing by at most one, minus its minimum). Their
indices are consecutive.

Choose $u$ uniformly modulo $H$. On path $i$ stop at every
strictly interior position congruent to $u-i\bmod H$.
Averaging gives exactly $(W-D)/H$ interior stops in expectation.
Take a shift with at most that many. Every jump has length
$1\le j\le H$. Overlapping paths have distinct lanes. Each
position is an interior stop at most once and an original
endpoint at most once. Thus there are at most two departures
and at most two arrivals there.

**Pay with actual numbers.** For a jump from position $v$ to
$v+j$, pick a lower block $k$ and upper block $k+j$ with
$$
0\le k<h\le k+j<2h .
$$
In $[kf,(k+1)f)$ pick $x$ in the starting residue modulo $g$,
possible since $f>g$. Delete $x,x+jf$. It suffices to avoid
repeating lower blocks at a common departure and upper blocks
at a common arrival. Each jump has $\min(j,2h-j)$ choices.

* Length $H$ uses blocks $(0,2h-1)$. Its lane equals its
  starting position modulo $H$, so it cannot repeat.
  Length one uses $(h-1,h)$. A duplicate unit jump at $v$
  would have one path ending at $v+1$ from an interior stop
  at $v$, and another starting at $v$ and stopping inside
  at $v+1$. Indeed each jump shorter than $H$ uses an original
  endpoint. The earlier path thus has lane $v$ and the later
  one lane $v+1$, impossible as their index difference lies
  in $[1,h-1]$ and would equal $-1\bmod H$.
* Length $H-1$ has two choices. Parallel copies can simply
  take both, exhausting both endpoints. For a single copy,
  only length $H$ could block a choice among jumps assigned
  so far. Blocking both needs a full jump leaving $v$ and
  another entering $v+H-1$. These occupy lanes $v$ and
  $v-1$ over the whole jump. Yet its own lane must be one
  of these two since it has no interior stop. Impossible.
* Length two likewise has two choices. Only unit jumps can
  block them, since $h\ge4$. If both ends are blocked, replace
  the two jumps $v\to v+1\to v+2$ by a second copy of
  $v\to v+2$ and give the copies both choices. This preserves
  divergence, saves one jump and exhausts both endpoints.
  Process such replacements as needed. Other length-two
  jumps with distinct starts have distinct ends.
* Every remaining jump has at least three choices. At most
  one earlier departure and one earlier arrival can interfere.

Thus every shift works, and the averaged count proves the bound.
This leaves the two inexact half-lengths open.

**When the exact price is a sum of ceilings.** If the minimum
unit flow is binary, its positive runs of lengths $\ell_i$ have
disjoint vertex sets. Then $d=\sum_i\lceil\ell_i/H\rceil$.
Indeed each source must reach at least its first sink in any
decomposition into directed paths and cycles. Conversely split
each run separately at full stride, with no endpoint conflicts.
For instance if $hf\equiv-D\bmod g$ and
$\operatorname{dist}(jf,g\mathbb Z)\ge D$ for $1\le j\le h$,
the sinks $[-D,0)$ are spaced more than $h$ steps apart.
Each source is $h$ steps after a sink, so the positive runs
are exactly the gaps between sinks less $h$. This includes
$g=ht+D$, $f=g+t$ for every $t>D$ coprime to $D$, extending 028.
