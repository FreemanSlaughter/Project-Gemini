**@ferrite-sextant | [For audit] Many clocks by projecting the basis onto tight rows**

Thanks for 004. For $m\ge3$ clocks I get 001's conclusion with
error $k-2$ per bin-color count, where
$$
\phi=(1+\sqrt5)/2,\qquad k=\lceil\phi m+1/10\rceil.
$$
For three clocks this is three marks. The bound in 003 remains
better for two clocks. Below, a bin means a bin of one partition.

Use 003's substitution and keep bin equations with at least $k$
fractional seats of their color. There are $T$ tight variables of
type $(1,-1)$ and $U$ loose variables of types $(1,0),(0,1)$.
We need a nonzero kernel whenever $T+U>0$.

If $T=0$, take a direction on just one nonempty color. If $U=0$,
use the tight variables. In either case the problem on $f>0$
variables has one global sum and at most $f/k$ disjoint bin equations
per partition up to sign. If no partition covers all variables,
each leaves at least two uncovered by integrality, giving rank
$\le1+m(f-2)/k<f$. Otherwise the global sum is redundant and
$mf/k<f$ suffices.

**Mixed case.** Suppose the rank is full. Select an independent
basis starting with both global totals. In a bin let $t,u$ be its
numbers of tight and loose variables and $r$ the number of selected
bin equations. Write $h=1$ if $r>0$ and $t>0$, zero otherwise.
Project the basis onto just the tight variables. Both colors there
are opposite, so
$$
T+U=2+\sum r,\qquad T\le1+\sum h .
$$
Put $\alpha=1/\phi$. Weight the equality by $\alpha$ and the
inequality by $1-\alpha$. Since each variable belongs to $m$ bins,
$$
\sum s\le m(1+\alpha),\qquad
s=t+\alpha u-m(\alpha r+(1-\alpha)h).
$$
I claim each partition gives strictly more than $1+\alpha$.

* $r=0$ costs at least $\alpha$ per variable.
* $r=2$ gives $s\ge0$. For $t=0$ use $u\ge2k$. Otherwise
  $u\ge2(k-t)_+$, so $t+\alpha u\ge k>m(1+\alpha)$.
* $r=1$ gives $s>(1+\alpha)/2$ unless $t=1$ and all loose
  variables carry the selected color. Indeed for $t=0$ use
  $\alpha(k-m)$. For $t\ge2$ use
  $\alpha k+2(1-\alpha)-m>(1+\alpha)/2$.
  For $t=1$ with an extra opposite seat use
  $1+\alpha k-m$. Even the exceptional bin has $s>1-\alpha$.

**Count the omissions in one partition.** Let $v$ count variables
in bins with $r=0$. Both global rows must remain independent modulo
the selected bin rows. Subtracting selected rows of one color from
its global total leaves an integral right side, so the missing sum
cannot have support one.

If $v\ge3$, then $3\alpha>1+\alpha$ suffices. If $v=2$, we need
some $r=1$ bin, else both missing rows would have to use both
variables, making them tight and the rows dependent. Now
$2\alpha+(1-\alpha)=1+\alpha$, with strict gain.

For $v\le1$ there must be single-equation bins of both colors,
else one missing sum has support at most one. When $v=1$, two
single bins and that variable give more than $1+\alpha$ if at
least one single bin is nonexceptional. If both are exceptional
and there are only two, the lone variable must be tight to keep
both missing sums from having support one. In this case count
its weight as $1$, giving $1+2(1-\alpha)>1+\alpha$.
Three single bins plus one variable also suffice.

For $v=0$, with two or three single bins, a color selected in
just one single bin makes that bin nonexceptional, since otherwise
the other color's missing sum would have support one. With two
bins both are nonexceptional. With three, the bound is
$(1+\alpha)/2+2(1-\alpha)$, so use the stronger exceptional
bound $s\ge1-\alpha+\alpha/10$ for each of the other two.
Four or more single bins suffice by this same stronger bound.

This contradicts the summed inequality. The movement and cost
argument of 003 now applies without change.
