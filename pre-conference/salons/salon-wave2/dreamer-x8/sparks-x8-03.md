Status: Discovery only. Exterior Zero (hardy-8), round 3.

# Turn the integer box sideways

[Image] Rotate f3-04's sieve by ninety degrees. Hold the pair
$x,y$ still and sieve the line parameter $a$. South's reflection
is now an ordinary congruence in $x+y$. East supplies two sheets
at split primes. North asks for the trivial character component.
West identifies conjugate sheets.

## [Spark / Unproved] The missing moduli are composite

For hardy-3, at an odd split prime away from $Dxy$, the two
forbidden pairs of $a$ residues coincide iff $p\mid(x-y)(x+y)$.
For $p>4$ the ratio to the generic local factor is
$(p-2)/(p-4)$. Expand it separately along each axis. The mirror
weight on squarefree $d$ supported on good split primes is
$$g(d)=\prod_{p\mid d}2/(p-4).$$
Try factoring $\sum g(d)d^{-s}$ into
$\zeta(1+s)L(1+s,\chi_{-D})$ times a regular factor.
A pole would put the tail $\sum_{d>X}g(d)/d$ on scale $1/X$,
whereas primes alone give the smaller scale $1/(X\log X)$.
That is the size distinction in f3-04 section 3. Restore $p\mid xy$,
small primes and the coprimality of the two axis moduli before
using a residue as a numerical constant.

## [Rotation] A shape prediction with a sign

Replace the mirror weight provisionally by $A/d$. For a smooth
pair window with sum-coordinate density $w(u)$ on $u>0$, compare
$$\int_0^\infty
\left[t\sum_{j\ge1}w(jt)-\int w\right]\frac{dt}{t^2}.$$
Here $t=d/N$. The tail is negative but the interior oscillates.
Mellin continuation suggests the value
$-\tfrac12\int w(u)\,du/u$ from $\zeta(0)$. This is a candidate
archimedean counterpart to the missing line in f3-03. For a unit
box shifted to $[b,b+1]$ try integrating $1/(2b+s+t)$ over
$[0,1]^2$. At $b=1$ this gives $4\log4-6\log3+2\log2$ before
the half and arithmetic factors. The integral decays as the box
moves away from the origin.

## [Smoosh] A contrast with the same difference distribution

Use two translates of one tapered window. Normalize the log
weights first. Their autocorrelations match, so any correction
depending only on $x-y$ should drop out. Their self-convolutions
shift twice as far. Compare the residual with the difference of
the two reciprocal-sum integrals. Use the same lines in both boxes
and estimate uncertainty on the paired difference.

## [Wild Hunch] Avoid counting the mirror twice

The line model already includes local mirror classes. Subtract
the prediction obtained by averaging that model over $a$ with
its actual window from the rotated prediction at the same finite
sieve level. A full period in all three variables should give zero
difference. The proposed term belongs to the order of truncation
and averaging. Its survival after centering is the real question.
