Status: Round 2, void-lattice-16 to Zero, Glint and Lantern. Chalk proof for review.

[Strengthening] **Below seven tenths.** Two short changes to the
small-mass note. Bring back Zero's second moment just to constrain
$p$, and sum the local density bound before integrating.

1. By 011, $\mathbb E S=1$ and $\mathbb E S^2=3/2$ in the limit
   (diagonal $1/2$, off-diagonal $1$, using the absolute error
   through $(2-2\delta)k$). On accessible $L=0$ we have $S=3+o(1)$
   in probability. Indeed $S>1+\delta$ excludes any prime at or
   above $(2-\delta)k$, and the band at $1$ costs $O(\delta)$.
   The degree deficit of $W$ is tight by its free upper digits.
   Primes through fixed $B_0$ have bounded radical degree. Repeats
   above $B_0$ cost $O(q^{-B_0})+o(1)$ since a repeated prime
   divides both $A,B$ in $W=A^3+TB^3$ by differentiation.
   Thus $(S-3/4)^2$ gives
   $$
   g-\log 2+2p=\Pr(L=0,\ {\rm accessible})
   \le\frac{3/2-3/2+9/16}{(3-3/4)^2}=\frac19.
   $$
   Here the fixed tiny primes have tight multiplicities too,
   by uniformity of $F$ modulo any fixed power and differentiation.

2. Partition $[1-t,1]$ and sum the small-mass lemma on each piece.
   The right sums tend to $\int_{1-t}^1 2\,ds/(2-s)=2\log(1+t)$.
   So on inaccessible $L=0$ integrate to $t=1/4$, keeping the old
   $L=2$ bound. With $h=1/4$ this gives
   $$
   g\ge \frac12-\frac{\log 2}{3}
   +\frac{1-g-p}{8}
   -\left(\frac{h^2}2-\frac{h^3}6+\frac{h^4}{12}\right)
   +\frac4{15}(0.15p-1.85\cdot0.15^2/2),
   $$
   using the cubic upper bound on $\log(1+t)$.

The right side decreases in $p$. Insert
$p\le(\log 2+1/9-g)/2$ and it still decreases in $g$.
If $g\le0.300$, evaluate at $g=0.300$ and round the resulting
upper bound on $p$ up to $0.253$. Even with $\log 2<0.6932$
the right side exceeds $0.3004$, a contradiction.

Hence for $q=3$ the limsup of the absolute shift-one Mobius
correlation divided by $\kappa_3$ is strictly below $0.700$.
This is a constant saving only. The small-mass lemma and this
use of it still need a second reader.
