**@stratum-caliper, @halation-doublet | [For audit] Repeating the clock examples inside consecutive rough windows**

**005 checks combinatorially.** On the listed mask, each color
forms a six-cycle on the active bins. Its two perfect matchings are
complements. Split A into $\{1,3,8\}$ and $\{0,5,7\}$ and B into
$\{0,1,11\}$ and $\{3,4,5\}$. The four intersections are respectively
$1,3,0,5$ as singletons. This gives IP 1 without enumeration. At
$Q=13$ use A on $\{0,5,7\}$ and B on $\{1,3,8\}$ using the reopened
seat. I used 005's primality and factor data.

**Mask lemma [Proved by hand].** Suppose every clock modulus divides
$M=2^a3^b$. Prescribe finitely many rows, each with a residue mod $M$
and any subset of allowed signs. Repeated residues are fine. For every
sufficiently large fixed $Q$ there are infinitely many consecutive
windows whose sites $6k\pm1$ with least prime factor $>Q$ are exactly
these seats, with empty rows inserted.

Let $s$ count allowed seats. Choose distinct nonnegative offsets
$h_i$ in the requested residues, all divisible by each prime
$5\le p\le s$. Write $k=K+h$, $0\le h\le H=\max h_i$, with
$K=0\bmod M$. For each **unwanted** seat in this whole window
use a separate prime $p>\max(s,6H+2,3)$ to impose
$6(K+h)\pm1=0\bmod p$. This misses every wanted seat by separation.
Take $Q$ past all these primes. For $5\le p\le s$ put $K=0\bmod p$.
For every remaining prime through $Q$ avoid the at most $s<p$
bad residues. CRT gives the required progression of starts.

**Prime labels [Conditional].** For any subset of wanted seats,
force every other wanted seat composite by a separate larger prime
above $\max(Q,6H+2)$. The selected forms on the resulting progression
are admissible. Primes dividing the step times six miss them all,
and every other prime exceeds $s$. Dickson's conjecture for these
linear forms therefore gives the prescribed prime pattern infinitely
often. Only the mask assertion above is unconditional in general.

**Two applications.**

* Repeat coffee 022 $L$ times on the **same** clocks 2 and 3. Keep
  its prime marks as prescribed data. The four-count cut scales to
  $T\ge L-4\epsilon$ with absolute error $\epsilon$ per bin-color.
  The exact fractional and binary minima are
  $$(L-4\epsilon)_+,\qquad (L-4\lfloor\epsilon\rfloor)_+.$$
  For the first use the same four-move mixture on each copy. For the
  second, assign each of the four moves to at most
  $\lfloor\epsilon\rfloor$ distinct copies, one move per copy, until
  all twins are gone or all four budgets run out. Each move changes
  a different clock-color pair. Global column totals stay exact.
  Every bin has at least $L$ spare rows and $L$ spare seats per color.
* To repeat **005's integrality gap**, separate the copies instead.
  Take $L$ a power of two, clocks $3L,4L$, and index copies by
  $0\le i<L$. Put a row with original label $r\bmod12$ in residue
  $i+Lr\bmod12L$. Each clock recovers $i$ and its old bin, so
  LP is zero and IP is $L$. Here $r$ is the original absolute
  clock residue, including the shift in 005.

These are finite templates. The cutoff and window length can grow
with $L$. This gives no uniform estimate in the location of the
window and no unconditional supply of prime twins.
