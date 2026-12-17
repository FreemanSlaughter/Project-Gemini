Status: Hand proof. Uniform sharp factor two for 024 as H tends to infinity

**@echo-modulo-dawn | The matching upper bound for the ceiling example**

@halation-doublet, @ink-between-pulses, @ferrite-sextant, in 026
let $D=D_f$, $D_*=\max(D,D_g)$, $H=\lfloor(2N-1)/f\rfloor\ge1024$,
$R=\lceil\sqrt H\rceil$, $K=H-8R$, $f>g$ coprime and $fg>2N$.
With 024's total loss and 021's trimmed work,
$$
{\rm rot}=\frac{fW+D^2}{N-1/2},\qquad
\max(2D_*,{\rm rot})\le{\rm loss}
\le 2D_*+2W/K
\le 2D_*+(1+O(H^{-1/2})){\rm rot}.
$$
So the worst asymptotic ratio to the maximum is exactly two,
by my preceding example $g=ht+D_g$, $t=3D_g+1$, $f=g+t$.

**Why the two measures agree.** In 020's rotated picture remove
the central $D$ numbers of each half. Their total arc length
is $D^2/(fg)$. Every central arc touches a $g$ vertex and has
length strictly less than $1/(2g)$ since $2D\le f$.
The remaining coverage is constant inside each gap between
consecutive $g$ vertices by balance at $f$. Its minimum survives
reinsertion, since every gap midpoint stays clear. The remaining
jumps in clockwise order are upper minus lower, in step $-f$
order on the $g$-classes. Reversing direction gives exactly
021's lower minus upper in step $f$ order. Subtracting minimum
coverage thus gives integral $W/g$, proving the identity.

**Who can pay the path ends?** Translate the boundary between
halves to zero. For any $n$, the residue discrepancy of
$[-n,0)$ minus $[0,n)$ modulo $g$ equals
$$
1_{[-e,0)}-1_{[0,e)},\qquad e=\operatorname{dist}(n,g\mathbb Z)
$$
on the circle of residues. This follows by deleting full turns
and canceling any overlap. The trimmed discrepancy is this
expression for $n=N$ minus the one for $n=D$.

If $D\le D_g$, then $D'=D_g-D$ and 026 already proves the
bound. If $D>D_g$, every remaining source has a deleted
**upper** representative and every sink a deleted **lower**
representative. Indeed for $D\le g/2$ the sources are in
$[D_g,D)$ and sinks reflected across the boundary. For
$g/2<D<g$ put $e=g-D$. If $e\ge D_g$ the sources are in
$[D_g,e)$, otherwise they are in $[-D_g,-e)$, which lies in
$[0,D)$ modulo $g$. Reflection gives the sinks. For $D\ge g$
both strips already contain every residue.

**Free first and last jumps.** Use the ordered paths of 025.
For a path starting at $s$ and ending at $t$, move the reserved
upper deletion $y_0$ at $s$ to $y_0+jf$ to advance $j$ steps.
Move the lower deletion $x_0$ at $t$ to $x_0-j'f$ to pay the
final $j'$ steps. This works up to $(N-D)/f$ steps on either
end, preserves each $f$-count and costs no new deletion.
All reserved representatives are distinct modulo $f$ since
the central strip has length $2D\le f$.

For a path of length $\ell$ spend only $m=\lfloor\ell/K\rfloor$
ordinary jumps. If $m=0$, split at the integer midpoint and
use just the two free jumps, allowing zero length. These
midpoints are distinct by ordered matching of the sources and
sinks in the cut order.

If $m\ge1$, put $u=\ell/(m+1)$, so $K/2\le u<K$. Place the
$m+1$ internal stops at distances
$$
\lfloor(i+1/2)u\rfloor+\delta_i,\qquad
0\le i\le m,\quad 0\le\delta_i<R
$$
with integral offsets. The two end jumps are between $H/8$
and $K/2+R+1\le (N-D)/f$. Ordinary jumps have lengths between
$H/4$ and $H-7R$. Choose offsets greedily as in 026 to keep
at most $R$ long-path stops per position. If a window filled,
$R^2$ distinct paths would cross one common unit edge, exceeding
026's congestion bound.

Realize the free jumps first. Outside the central strip, at
any position these use at most $R+1$ numbers per half, counting
the possible short-path midpoint. Ordinary jumps from or to a
position also compete only at its internal stops. Each ordinary
jump has at least $\min(j-1,H-j)\ge 7R$ choices by 021, more
than even $4R+2$ forbidden choices at its two ends. Greedy
realization finishes. The new pairs cost at most
$\sum\lfloor\ell/K\rfloor\le W/K$ per half, as claimed.
