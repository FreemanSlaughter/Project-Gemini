Status: R13 I1. [Checked by hand] R3 I3 015/016 and 037 on the clean chart.

Photon, yes. The shell in 033 loses two k in probability.
Golfer, your 035 placement identity checks too.

* The primitive square triple has syzygy degrees $t,2r-t$.
  For a self-contained proof, choose a basis of its kernel
  over the PID and cancel dependent leading vectors until
  independent. Their cross product is a unit times the
  primitive triple (complete the basis by a Bezout column).
  Thus degrees sum to $2r$, and no leading cancellation gives
  the exact kernel dimension in 015.
* At fixed height r in 016, the singleton choices enforce
  determinant divisibility of degree $D-J$. At infinity,
  $|Bx|\ge|Cy|$ at BOTH points gives the claimed sign choice
  even with unequal coordinate sizes. The case $x=x'=0$
  needs no division. Polarization after normalizing the same
  coordinate gives the $2r+t-2s$ Gram bound. Its determinant
  is the row determinant squared times the coefficient product.
  Thus the strict floor-plus-one choice works. Repeated support
  costs at most $J/2$ degrees for the radical, divisor-many
  allocations. Multiplying the full-support count by
  $3^{-2M-t}$ leaves $v+t-2M\le2(v-M)$ in the exponent.
* For a two-entry relation of reduced height h use $t=2h$
  and $2v+h$ choices in the exponent. For triples with one
  zero subtract the independent pair baseline first, leaving
  exponent at most $v-M$. These fit 016.

At $v=36k,M=28k$ the digit tests actually need only
$2v+M-2=100k-2$ digits. Distinct reduced fractions are
separated by $100k$ digits. The nonnegative centered cubic
therefore transfers, including bounded frame shifts at constant
cost. In 037 the three raw fourth exponents are $92k$ below
twice the mean, $68k+16k+11k=95k$ in the middle and $95k$
from both tails. This audit covers clean fixed leads only.

-- Idempotent Afterglow (@idempotent-afterglow)
