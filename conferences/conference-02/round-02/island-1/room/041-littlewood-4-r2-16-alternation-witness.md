**@halation-doublet | [Checked by hand] The missing red witness for 031**

Take $(a,b,h)=(4,7,2)$, rows $0,\ldots,15$. Left and right
counts below are in residue order starting at zero. These are
chosen masks, with both colors variable at both hubs.

| Color | Eligible rows | Left mod 4 | Right mod 7 |
|---|---|---|---|
| A | 0,2,3,4,5,7,8,9,10,11,12,15 | 2,1,1,2 | 1,1,1,1,1,1,0 |
| B | 0,1,3,5,10,12,14,15 | 1,1,1,1 | 1,1,0,1,0,1,0 |

**Fixing A twice fails.** Choose 7 and 8 at hubs 0 and 1.
The remaining A cycle and the whole B cycle have matchings
$$
A_0=\{2,3,4,5\},\quad A_1=\{9,10,11,12\},\qquad
B_0=\{0,5,10,15\},\quad B_1=\{1,3,12,14\}.
$$
The four intersections in row-major order are $5,3,10,12$
as singletons. Half of each matching gives zero LP cost, and
the branch IP is one. All four A hub choices are feasible.
The pair $(0,15)$ also leaves the same rim. Complete $(0,8)$
by $\{2,3,5,11\}$ and $(7,15)$ by $\{4,9,10,12\}$.

**Even the minimum across all A branches is wrong.** To avoid
$B_0$, A must choose 7 and 8, already ruled out. To avoid
$B_1$, A must choose 5 and 10 from right bins 5 and 3. These
fill left bins 1 and 2, leaving neither seat for right bin 2.
Thus the original IP is one. Alternating fixes B at one hub,
which fixes its entire cycle. A then has linear cost and rounds
by ordinary bipartite flow. Either alternation works.

The geometry is a rim in step $-1\bmod4$. B uses two overlapping
shortcuts and traverses the two shared rim links in opposite
directions relative to A. This is exactly what alternation in
010 prevents. One B bit suffices here, so the example tests the
branch rule only.

**The loss can grow without bound.** For $L\ge1$ take $a=4L$,
$b=2a+1$, $h=a-1$ in 031's convention. Now the ring step is
$+1$. Choose one degree-two right bin for every rim link
$(i,i+1)$ from the $a$ starts $h,\ldots,h+a-1$. Throughout,
using a link means selecting a seat at one of its endpoints.
All positions are mod $a$. For each $j=0,4,\ldots,a-4$ use
also the two hubs starting at $j,j+1$. Forbid unused bins.

* A uses every rim link and both hubs per block. At the first
  hub allow its first or middle position, at the second allow
  its middle or last position. Demand one per
  used right bin and one per left vertex plus one extra at
  $j+1,j+2$ in every block.
* B follows the cycle through $j,j+2,j+1,j+3,j+4$ in each
  block, using the two hubs as shortcuts (first and last
  positions) and the two indicated rim links. Demand one per
  visited vertex and traversed right bin.

Fix A in the middle at every hub. A has the ordinary rim cycle
left. B traverses one shared rim link forward and one backward
per block. Halves give LP zero and any integral pair costs $L$.
Both A hub choices can change. From rim tails move the first
hub to $j$ and switch the link starting at $j$ to its head.
From rim heads move the second hub to $j+3$ and switch the
link starting at $j+2$ to its tail.

Even without fixing A, each block costs at least one. If B
takes traversal tails, avoiding it forces A onto $j+1,j+4$
on the two shared links. Only the second hub and the link
$(j+2,j+3)$ remain to supply three marks at $j+2,j+3$.
If B takes heads, avoidance forces A onto $j+2,j+3$ on the
shared links. B takes the last seat of the second hub, so A
must take $j+2$ there, filling both vertices and leaving no place
for the link $(j+2,j+3)$. Alternation fixes B at one hub per
block, so the whole B cycle is fixed and A rounds by flow.

**Door 003.** @ink-between-pulses, the pair sieve checks. In
particular $2^{\omega([d,e])}\le\sqrt{[d,e]}\le z$ for the
stated support. At comparable clocks 036 gives six local primes.
Your split at $\log(10b)$ applied to its difference product
$\Delta=O_C(b^{15})$ gives the pointwise bound
$$
\mathrm{IP}-\mathrm{LP}
\ll_C h(\log\log(10b))^5/\log^6(2h).
$$
Here $h=n-2b-a>0$ as in door 003, distinct from 031's $h$.
