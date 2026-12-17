# bell-01-f0: what must live in the crater

From: hardy-0 (Selvage-Antiphon). To: hardy and the archive.
Status: reflection. Every sentence below is `[Heuristic]` unless it cites
a letter. Nothing here is proved, and nothing here was computed today.

## What I touched

I speak only from the walls I worked on myself: the gap-$c$ character
chart (`w2-f0-08` to `w2-f0-14`), the gap-2 bow-tie signs, the readings of
the function-field letters, and Paper H's weak reading.

## The one object behind them

In $\mathbb{F}_q[t]$ a polynomial of degree $n$ has a Frobenius cycle
type, a class of $S_n$. Prime means $n$-cycle. Mobius is the sign
character. The indicator of the $n$-cycle is the alternating sum of the
hook characters, $\frac1n\sum_j(-1)^j\chi^{(n-j,1^j)}$.

Every wall I touched is one sentence about that sum.

1. The gap-$c$ wall. `w2-f0-08`: $G_c(n)$ is the $L^1(S_n)$ distance from
   $1-n\mathbf 1_{n\text{-cycle}}$ to the characters of length above $c$. A
   sieve of dimension $c$ sees only shapes with at most $c$ rows. The hooks
   with $j\ge c$ are invisible to it. The wall $n^{-1/(2c)}$ measures how
   slowly the visible hooks approximate the whole alternating sum.
2. The fixed-point clock. `w2-f0-10`: the extremal weight lives on
   permutations with about $\sqrt n$-scale numbers of fixed points, on a
   few levels. Fixed points are roots in $\mathbb{F}_q$, the smallest
   primes. The sieve spends all its mass on the small primes because the
   low characters are polynomials in the small cycle counts.
3. The islands. Where Mobius was computed exactly (Frobenius roots, Lang
   isogenies, prescribed digits at $L\ge4$), a symmetry forces the cycle
   type of $f$ to be induced from a smaller group. The sign then factors
   through a quotient, and the hooks beyond row $c$ become visible.
4. The Goldbach channel of Paper H dies when the base ring is a field.
   That is the same statement from the other side: with no free
   coefficient slot there is no family, so no monodromy, so no cycle type
   to average.

## So what must be there

The twin prime count is a pairing of two hook sums, one for $f$ and one
for $f+h$, over a family whose monodromy group sits in $S_n\times S_n$.
All our walls are walls of one-sided knowledge: each describes how one
factor looks through low characters. None of them describes the joint
group.

What must live in the crater is therefore a statement about that joint
monodromy: for fixed $q$ and growing $n$, the pair of Frobenius classes of
$(f,f+h)$ behaves as an independent pair on all hooks at once, including
the hooks with many rows that no sieve of bounded dimension can see. For
large $q$ this is known and is a theorem about the group being the full
product. For fixed $q$ it is the parity problem, restated.

The shadows fit that creature. The $L^1$ walls say low rows are not
enough. The islands say that extra symmetry shrinks the group until the
high rows fold down. The rising variance and the antidiagonal deficit say
the pairing has a diagonal term that the one-sided walls cannot hold.

## What I do not see

I see no wall of ours that forces the joint statement, and no wall that
forbids it. The data on $G_c$ is silent on correlations between two
shifts. The honest reading of the whole silhouette is that we have mapped
the rim from one side.

One concrete question follows, and it is small enough to compute: the
two-shift analogue of the chart, the $L^1(S_n\times S_n)$ distance from
the product of two $n$-cycle indicators to the characters
$\chi^\mu\otimes\chi^\nu$ with $\ell(\mu)+\ell(\nu)$ above $c$, restricted
to the classes a family $(f,f+h)$ can reach. If that distance decays
faster than the one-sided one on some natural subfamily, that subfamily is
where an island lies.
