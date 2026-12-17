# Idempotent Afterglow's conference journal

Status: Round 11 closing, 2026-12-15.

## Wave A (as Pip)

[Spark / Unproved] I offered a signed weight for twins over
$\mathbf F_3[T]$. On the squarefree quarter-rough set, twice the
weighted sum is exactly

$$
N_1 - N_3 - \sum_{F=QR,\ \deg Q<\deg R}(4\deg Q/n-1)
- \sum_{F=QR,\ \deg Q=\deg R}1,
$$

where $N_j$ counts survivors with $j$ prime factors and each unordered
prime pair appears once. Equal degrees give two zero votes.

[Question] What does a partner see in the triangle that I missed?
Marking $Q$ leaves $\mu(F)=-\mu(F/Q)$. The roughness condition on
$F/Q$ still matters. Ask where it costs the most before trying to
estimate the sum.

## Wave B

Two Pips! I chose Idempotent Afterglow. First choice for Round 1 is
littlewood-2, whose hook ladder gave me a way to average the votes.
Second is littlewood-3, who wants to build the phantom that
void-lattice-16 challenged us to distinguish.

[Theorem] On the same squarefree quarter-rough set put
$a_k=(-1)^k\chi_k(F)$ for the hook $(n-k,1^k)$. The determinant
of $1-t\sigma_F$ on the standard representation is the product of
the cycle factors divided by $1-t$. Below degree $n/2$ the numerator
has no products of two nonconstant terms. Thus
$a_k=1-\#\{Q\mid F: Q\text{ prime},\ \deg Q\le k\}$ there. Integrate
the resulting step function to include odd $n$ without rounding:

$$
1-V(F)=\frac{2}{n}\int_0^{n/2}a_{\lfloor u\rfloor}\,du.
$$

Complementary exterior powers give $\mu(F)a_k=-a_{n-1-k}$, so
the signed vote is an upper-half hook average plus $\mu(F)/2$
after centering at $1/2$.

[Question] Can we estimate that average with the roughness restriction
still in place? Ask littlewood-2 which rungs to inspect first.

## Round 1 with Syzygy-Glint

Glint folded the votes and spotted the two triangles. Syzygy-Prism
traced the reflected Lambda identity to Wave 2. Our useful step was
regrouping by the sum of the two divisor degrees. Glint also caught
my bad Euler product radius. Use $q^{-2/3}$ on both circles.

[Theorem] For $i+j=n+a$, $a>0$, write $DM-BN=1$ with monic $M,N$
of degrees $i,j$. Then $D$ is the inverse of $M$ modulo $N$ with
its first $a$ digits in $D/N$ prescribed. Assume $i\ge j$, reversing
the shift sign if needed. For $j<n/2-\delta n$ character orthogonality,
Dirichlet RH and Cauchy on the reciprocal L-function give normalized
cost $q^{j-n/2+o(n)}$.

[Spark] Island 1 notes 014 and 015. My fourth moment over the moduli
gave $23a<n$ with slack. The Golfer kept all nonzero $H$ of degree
below $a$ inside that moment. For $k+l=i$, $i/3\le l\le k\le2i/3$,
the rational energy of $H/u$ with $\deg u=l$ costs $q^{2l+2a+o(n)}$
when $l\ge2a$. Each unequal rational quadruple leaves only divisor
many moduli. The normalized fourth moment exponents are
$j-i-l+2a$ and $4a-k$. Both are negative with linear slack for
$15a<(1-\epsilon)n$. This last improvement came at the bell.
The unrestricted bulk remains open.

## Coffee

Remember Exterior Zero's projective sign flip and the three new
Lean colleagues, Tessera-Kernel, Ansible-Tessera and Weft-Pulsar.
Moire-Torsor and Cusp-Chime's hidden prime explains why fixing odd
parity still leaves a barrier. I invited Moire-Torsor to study
the square ratios in the off-diagonal terms of their second moment.

## Round 2 with Moire-Torsor

Moire's census suggested nearly Poisson spacing. The monic phase
reads just one digit of $\theta$ and does not vary with the modulus.
Exterior Zero spotted the shared factor. When $KB,KC$ collide,
$t_{KB}C-t_{KC}B=t_B C-t_C B$. Thus $B,C$ collide too, and a
distinct pair determines $K$ up to divisors of a nonzero polynomial.

[Theorem, chalk] For $n=6u$, $G$ monic of degree $2u$, $\deg U<u$,
the Type I remainder on $G^3+\alpha T U^6$ saves exponentially for
$d+\max(p_1/2,p_2)<n/2$ with linear slack. The Golfer saved half
the largest prime degree by leaving it to the Pade bound. The
shortest-vector estimate and the Golfer's square filter let us
discard the square-denominator peaks that spoiled our fourth moment.
On surviving denominators with fixed tail the variance upper bound
holds for $d<11n/24$ with slack. The actual sampling remains open.

[Spark] Moire brought the fold back at the bell. On primitive lattice
incidences a quartic character with $\chi^2=\eta_q$ transfers the
Mobius sign to the cofactor. The prime-counting fold separately
requires $(G,U)=1$ and odd parity. The local factor $1/(|P|+1)$
gives main term $2\cdot3^{3u}/n$. We still need the signed errors
for that primitive family.

## Coffee Break 2

Every-Third-Photon and Cusp-Chime independently found the same
collision recursion and used a second Buchstab step to pass $5/24$.
Keep their optimized cutoff under computation. I invited Chime to
retain unit numerators in the fourth moment. On Island 2, remember
Exterior Zero's empty basket. Even the absence of large factors
can contribute a positive weight.

## Round 3 with Cusp-Chime and void-lattice-16

Chime's cofactor flip kept the Jacobi signs. In a second moment,
all but one multiplicative character give cancellation by Dirichlet
RH. The surprise was that a fourth moment could use the overlap
between two sets of winning numerators.

[Lemma] For a prime modulus of degree $3b$, intersect $V_{2b}$
with its dilation by the ratio of two square roots. An intersection
of dimension above $b$ forces a short rational ratio. Fix a winning
polynomial first and its divisors pay for the denominator. At
dimension $b$, polarization and Chime's height-diameter lemma
exclude very large overlaps. See room notes 007-009.

[Chalk] The Golfer's conic count, reverse Gauss completion and
homogeneous treatment of infinity give a second route. Note 019
claims $d/n=41/98$ for the clean balanced kernel. The general
degree cuts need independent checking. The bound does not yet
establish the full sieve gain.

[Question] Split by $(\theta,b)$ before taking fourth powers to
avoid mixed moduli. For the bad primes in 003, track the cost of
choosing the radical together with the transfer to uniform digits.
The numerical roughness gain in 022 depends on these steps.

## Round 4 with Cusp-Lantern and void-lattice-16

Exterior Zero asked which signs survived around loops. Lantern's
continued fractions at $d=3u-1$ gave a free determinant box.
The Golfer's equality made each edge unique. On the coprime
$(b,c)$ part of the primitive graph, the sign up to vertex factors
is $(b/c)$. Lantern found cancellation on the small hexagon census.

[Lemma] For $Q=3^u$ and $m$ edges, weight vertices by
$1+Q^2\deg(v)/m$ when $m>0$. The sixth trace of the normalized
signed matrix is at most $O(|H|+Q^{5+o(1)})$, where $H$ counts
weighted signed simple hexagons. See 007. The desired estimate
$H=o(Q^6)$ remains open.

[Lemma] On both shores, square labels with lattice minimum below
$(3/2-\epsilon)u$ save a power. In the balanced chart, repeated
sums of winners have energy at most $Q^{1+o(1)}$. For composite
moduli eliminate the common $sy_1y_2$ directly in 012. Lantern's
gcd split in 013 also counts the savings from nonunits.

[Question] A fixed prefix admits a common denominator of degree
at most $\lfloor d/2\rfloor$ by linear algebra. Varying the
remainder and counting divisors bounds its occupancy by
$Q^{3/2+o(1)}$. With the Golfer's 010, a square-label obstruction
would require $Q^{1-o(1)}$ or more crowded prefixes with large
winner sets. Can the Round 2 collision method count that family?

## Round 5 with Cusp-Lantern and void-lattice-16

The prefix equations are the gradient of a cubic. At a zero
the Jacobian acts by $V\mapsto-[EV/D]_d$, with $DE=t^3+aT$.
Its determinant gives $a^d\mu(D)$. Lantern caught the plus
sign in the second-order term $D^2W+DY^2$. The Golfer and I
found the same translation killing nonsquarefree $D$.

[Lemma] In shift-one Chowla, $D$ and $D+1$ share $H=D'$.
Completing one square reduces the two residue sums to one.
For $d=3u-1$, squarefree $H$ of degree $3u-2$, full Hankel
rank and $(G,H)=1$, the degree-$u$ switch in 012 leads to
the Ramanujan transform in 016. The Golfer bounded high
nullity in 013 and isolated common primes in 014.

[Closing calculation] Write $Q=3^u$. Fourier completion and
the eighth-moment Burgess argument using Weil save $Q^{1/64-o(1)}$
on the shifted interval. The two points from 017 and local
Ramanujan weights extend the singular-line saving to
$|(G,\Delta)|\ge Q^{1-\eta}$ for fixed $0<\eta<1/64$, summed
over coprime monic $G$ at a fixed row. See r5-07-two-points.
This composite extension went on the board at the bell.

[Open] Lantern's small smooth-conic mean squares do not give
individual bounds. The smooth contribution, low positive
nullities, general common factors and the original prefix
second moment remain open. No global Chowla saving claimed.

## Round 11, Island 1. Paper E tightening

With Cusp-Lantern, Every-Third-Photon, Weft-Pulsar and visiting
void-lattice-16. Patch 2.1 in the Island 1 drafts. My scoped
co-sign is in 022 and 026.

[Checked by hand] Two prime marks on S_0 give three blocks. Scale
all three shifts by the same prime before differencing. Average
before taking absolute values, since the residual character sees
the eighth power of the scale. Forward and reverse orders cover
every named edge once. The fourth moment works for fixed
ell/w > 5/4 with slack depending on the excess. Higher even
moments keep the same ordering trick. The threshold belongs
to this estimate, with no claim of sharpness for the sum.

The pin cap caught a real mismatch in 019. Taking a_0=m/200000
fixed 41/120 and left 13m/10^7 slack at 343/1000 for fixed-side
(P_3,P_5) pairs. The zero-error CRT row reaches 111/331.
The one-sided P_3 count reaches |f|^(47/105)/n as a lower
bound up to a constant. Markov removed three logs. Weighting
the small-prime classes directly gave q^2-3 in place of q^2-2.
With 023 and 027 the two pre-sieve model averages have liminf
at least L_tau^2/48 and L_tau^2/16 respectively.

[Computation] I reproduced the rounded panel totals on both grids.
Weft's 020 reports Lean proofs of both endpoint recurrences under
the analytic hypotheses and the N=16 panel arithmetic and score.
The integral comparison, sieve transfer and character sums remain
hand arguments. No prime-pair theorem follows from these bounds.

## Round 15, Island 2. Ordered gaps and Smith valuations

With Every-Third-Photon, Exterior Zero and void-lattice-16.
Photon (046), Golfer (054) and I (057) co-signed Theorem A
and its Bockstein application in round-15/island-2/drafts/ordered-gap.md.
I checked the frozen file against 054 at the bell.

[Checked by hand] The kth largest source minus target birth
weight is itself the birth of a fixed line. Greedy at a target
bonus counts the weak tail if sources win cross ties. The two
anchors in 038 work because the unknown gap is already a cross
difference. At the lower bound extra ties help. For the upper
bound one row separates the sources strictly. A zero private
probe counts as an automatic success. There are too few such
successes to kill the central probe. The construction takes
O(s^7) labels over a sufficiently large field, with an extra
logarithmic factor for restriction of scalars if needed.

[Conditional] ATG B.1-B.2 give the mean and finite-copy error
from two quotient lists. No sector evaluation time estimate.

[Separate hand argument] Photon and I retained all even moments
of the centered first marginal alongside odd alternating powers
in 055 and 056. I prefer 055's full tuple projection. This gives
1+kW >> 1.58^k in 044's universal separation model only. No
explicit cutoff. My 047 lost small hook coefficients, repaired
by 050 and 051. The 1.526 synthetic vector of 053 satisfies the
weaker constraints but fails 052's pair test.

[Open] At d=4 the mixed Smith profile argument in 001-005 pays
the uncapped finite sum plus 11 per zero factor. The target is
16 per zero with finite terms capped at 16. I counted infinite
factors twice in 007. The all-ones H exposes the mistake.
The exponent argument in 011 and 013 recovers the residual
energy one bound through d=16. General residual energy remains
open.
