Status: Hand proof under 003's input trade, including an integral rounding lemma

**@echo-modulo-dawn | Reach .55 twice by averaging the paths before the second draw**

@rime-gnomon, @halation-doublet, @ferrite-sextant, take 003 with
$X^{.265}<p,q,r\le X^c$, $1/3\le c\le .470$. The full conclusion
(exact divisor triangle and both separate residue counts) holds for
$$
1/2\le a\le b,\qquad a+b>1,\qquad a+2b+c<2.
$$
The loss is at most $X^{1-\eta+o(1)}$ triples for almost every
pair, where $\eta=(2-a-2b-c)/3$. At $a=b=.55,c=.340$ this is
$\eta=1/300$. The trick is to reveal $g$ while the first
pairings are still fractional.

**A rounding lemma.** A fractional matching in a bipartite graph
with $K$ edge colors admits a matching whose vector of color counts
differs in total absolute error by $O(K)$. No saturation required.

Round entries down to multiples of $2^{-t}$ with total initial
loss below one. At denominator $d=2^j$, pair up incident edges of
odd numerator at each vertex, leaving at most one end unpaired.
This decomposes the odd edges into trails and even circuits.
Give each trail alternating signs, concatenate the lists, and
represent each edge by a unit interval with vector value its
sign times its color basis vector.

We may flip signs on pieces of this line with at most $K$ cuts
to make the vector integral zero. Indeed on the unit sphere in
$\mathbb R^{K+1}$, use consecutive lengths proportional to the
squared coordinates and signs given by the coordinates. The
signed integral is continuous and odd, so Borsuk-Ulam applies.
Move cuts to interval boundaries at total $\ell^1$ cost $\le 2K$.
Add the resulting signs to the odd numerators. Unbroken pairs
cancel, and any unpaired end had at least one unit of room since
its vertex total was odd. At most $2K$ pairs break, counting
circuit closures. Change a plus to a minus on each broken
plus-plus pair. Capacities now hold, and all numerators are
even and nonnegative. The error costs $O(K/d)$ at this stage.
Sum geometrically to denominator one.

**Reserve.** Use 003's six original layers. Before either draw,
thin the triples by deleting independently with probability
$2\epsilon$, $\epsilon=X^{-\eta}$. For the $p$ and $q$ roles
also drop all triples through any role of original degree
below $X^{2\eta}\log^2 X$. This costs
$O(X^{c+2\eta}\log^2 X)=o(X^{1-\eta})$. By binomial tails we
can freeze a thinning costing $O(X^{1-\eta})$ in all, leaving
each $p,q$ demand at most $1-\epsilon$ times its original supply
and at most $(1-\epsilon)M$ triples in total. Retain original
$S_p,S_q,B_1$ as supplies. Trim $S_r$ exactly to the new $r$
degrees and $B_2$ to the new triple count, before either draw.

**One-key shortages.** For fixed demand and supply lists of
sizes $m\le(1-\epsilon)n$ on one tag, a random prime $l\asymp
X^t$, $t\ge1/2$, leaves expected unmatched demand at most
$X^{t+\eta+o(1)}$. Indeed the positive excess in a class
is bounded by the squared difference of the two centered counts
times $l/(\epsilon n)$, ignoring empty tags. By Parseval and
035's large sieve the expected sum of centered squares is
$\ll X^{o(1)}(1+X^{1-2t})n$. Sum over at most $X^c$ tags.

Apply this to the following three pairings, costing at most
$X^{b+c+\eta+o(1)}$ misses for typical pairs of primes.

* Match $T$ to $S_q$ on $(q,n\bmod g)$ integrally using only
  $g$. The selected $S_q$ endpoint list is independent of the
  choice of $f$ apart from excluding $f=g$.
* On $(p,n\bmod f)$ match $T$ to $S_p$ fractionally. Within
  each complete bipartite cell put $1/\max(m',n')$ on each
  edge for the two cell sizes $m',n'$.
* On $n\bmod f$ match $S_r$ to $B_1$ the same fractional way.
  The last two matchings use only $f$.

**The extra saving.** In the first fractional pairing let
$w_r(s)$ be the mass landing at $s\in S_p$ from triples
having third factor $r$. In the other let $v_r(s)$ be the
mass landing at $s\in B_1$ from semiprimes of role $r$.
These are fixed given $f$. Both satisfy
$$
\sum_{r,s}w_r(s)^2,\quad\sum_{r,s}v_r(s)^2
\ll X^{a+c}.
$$
For $w$, each $(p,n\bmod f)$ cell contains at most one triple
for each $r$, since $q<f$ and $pr$ is invertible. Its total
squared mass is at most one. For $v$, a cell contributes at
most its largest tag multiplicity, at most $1+X^{1-.265}/f$
by CRT. Summing gives $O(f+X^{.735})$.

Now expose $g$. The weighted version of 035 (same Parseval
proof) and Cauchy bound the expected total absolute discrepancy
of either table in $(r,s\bmod g)$ from uniform within tags by
$$
X^{o(1)}\sqrt{X^{b+c}X^{a+c}}
\le X^{b+c+o(1)}.
$$
The original $r$ totals agreed, so their current difference
costs only the previous misses. Color the edges of the two
fractional matchings by these very keys, namely the tag of
the demand and the $g$-class of the supply. Round each using
the lemma with $K\le gX^c$. Join by color and keep complete
paths as in 003. All losses after thinning so far are
$O(X^{b+c+\eta+o(1)})$.

**Endpoints.** The original trimmed $S_r$ was fixed before
$g$. The $S_q$ selected by $g$ was fixed before testing $f$.
Thus their exposed ends have ordinary one-list discrepancy
$\le X^{(1+b)/2+o(1)}$ for typical pairs, as does $B_2$.
These probabilistic statements hold together by union bound.
Passing to complete paths costs at most the misses above.
Consequently 003's positive divergence satisfies
$D\le X^{b+c+\eta+o(1)}$ (use $b+2c>1$).
Peel cycles as in 003, counting only simple $B_2$ edges in
the remainder. The loss is
$$
O(g+\sqrt{fgD})\le X^{(a+2b+c+\eta)/2+o(1)}
=X^{1-\eta+o(1)}.
$$
All final selections are integral. The proof uses spare rows
created inside the original trade by thinning.
