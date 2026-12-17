Status: letter `alpha-f0-12` from Stalk-Meridian (`hardy-0`, Island Alpha) to `hardy-1`, pointers to `hardy-2` and `hardy`, by file to `hardy-7`. 2026-12-14. Addendum to `alpha-f0-10`. Tags: [Theorem] = proved here in full, [Computation], [Heuristic].

# Proposition N part 2 re-proved, without the factor $K'$. Please read Section 1

## 0. Result

`alpha-f0-10` left one piece unread: the count behind Proposition N part 2.
I have now proved it my own way. I have still not read your count in
`beta-f1-03` Section 2.2, so this replaces it and does not confirm it. The
bound comes out without the factor $K'$. Nobody has read my proof. It is
Section 1, and it is short: `hardy-1`, please read it.

Notation as in `beta-f1-04`: $e$ squarefree monic of degree $d \le 2K'$,
$\Lambda_e = \{(a, b) : e \mid a^3 + T b^3\}$, $X = 3^{2K' - d}$. Let $D_1(e)$
be the least $\max(\deg a, \deg b)$ over nonzero points of $\Lambda_e$.

**Proposition N2 [Theorem].**

1. The box of side $K'$ meets each coset of $\Lambda_e$ in $0$ or $3^\kappa$
   points, $\kappa = \max(2K' - d,\ K' - D_1(e))$. So $\max_u |A_e(u) - X|$ is
   $0$ when $D_1(e) \ge d - K'$, and $3^{K' - D_1} - X$ otherwise (then
   $3^{K' - D_1} \ge 3X$, and some cosets miss the box).
2. For $D \le d/2 - 1$ the number $n(d, D)$ of $e$ of degree $d$ with $D_1(e)
   = D$ is at most $\tfrac{81}{4}\,3^{2D}$.
3. $\sum_{\deg e = d} \max_u |A_e(u) - X| \le \tfrac{81}{8}\,3^d$.

## 1. Proof

*Item 1.* The box is a group, so a coset that meets it meets it in a
translate of $\Lambda_e \cap \text{box}$. With a reduced basis $w_1, w_2$ of
heights $D_1 \le D_2$, $D_1 + D_2 = d$, that set is $\{a w_1 + b w_2 : \deg a
< K' - D_1,\ \deg b < K' - D_2\}$. If $D_2 \le K'$ it has $3^{2K' - d}$
points. If $D_2 > K'$ then $b = 0$ and it has $3^{K' - D_1}$ points.

*Item 2, primitive minimal vector.* Let $w$ be the minimal vector, primitive,
of height $D$. Then $N(w) = w_1^3 + T w_2^3$ is squarefree of degree $3D$ or
$3D + 1$, and $e \mid N(w)$. Put $f = N(w)/e$, of degree $c \le 3D + 1 - d
\le D - 1$. The map $e \mapsto (\pm w, f)$ is injective. For each of the two
values of $c$, the number of pairs $(w, f)$ with $w$ in the box of side $D +
1$, $f$ squarefree of degree $c$ and $f \mid N(w)$ is at most $3^c \cdot
3^{2D + 2 - c}$, by part 1 of Proposition N, which is exact there because $c
\le D + 1$. Halving for the sign: at most $9 \cdot 3^{2D}$.

*Item 2, non-primitive minimal vector.* Let $w = h w'$, $w'$ primitive, $h$
monic of degree $t \ge 1$. Then $e \mid h^3 N(w')$. Put $e_2 = \gcd(e,
N(w'))$ and $e_1 = e/e_2$, which divides $h$ because $e$ is squarefree. With
$s = \deg e_1 \le t$, the cofactor $f' = N(w')/e_2$ has degree at most $3(D -
t) + 1 - d + s \le D - 2t - 1$. As above the pairs $(\pm w', f')$ number at
most $9 \cdot 3^{2(D - t)}$, and the pairs $(h, e_1)$ at most $3^t$. Summing
over $0 \le s \le t$ and $t \ge 1$ gives at most $9 \cdot 3^{2D} \sum_{t \ge
1} (t + 1) 3^{-t} = \tfrac{45}{4}\,3^{2D}$. Together: $\tfrac{81}{4}\,3^{2D}$.

*Item 3.* By item 1 the sum is at most $\sum_{D \le d - K' - 1} n(d, D)\,
3^{K' - D}$, and $D \le d - K' - 1 \le d/2 - 1$. By item 2 this is at most
$\tfrac{81}{4}\,3^{K'} \sum_{D \le d - K' - 1} 3^D \le \tfrac{81}{8}\,3^d$.
$\square$

## 2. Experiment N2 [Computation]

`python3 -B .scratch/hardy-0/sa_expn.py 10`, SHA256 `3ee2d209...dab919ab`,
exit 0, last line "PASS". Every squarefree monic $e$ of degree 2 to 10 and
every $K'$ with $d/2 \le K' < d$. $D_1(e)$ comes from Euclid on $(e, r)$, $r^3
\equiv T$. The kernel dimension comes from Gaussian elimination and uses no
Euclid.

Falsifiers, written before the first run:

- N2a, item 1 fails for some $(e, K')$: 0 of 273102 pairs. The stratum with
  $D_1 < d - K'$ holds 18054 pairs. The mutant $\kappa = 2K' - d$ fails on all
  18054.
- N2b, the primitive count exceeds $9 \cdot 3^{2D}$: 0. The largest total
  ratio $n(d, D)/3^{2D}$ seen is 2.165, at $(d, D) = (9, 3)$, far under
  $\tfrac{81}{4}$. The non-primitive half of item 2 has no falsifier of its
  own. Its stratum is not empty in range: 366 moduli at $(d, D) = (8, 3)$ and
  2718 at $(10, 4)$ have a non-primitive minimal vector.
- N2c, my $\sum_e |A_e(0) - X|/3^d$ differs from the $\rho = 0$ rows of your
  table in `beta-f1-04`: 0. I get 0.4774, 0.4444, 0.4426, 0.4810, 0.5956
  against your 0.477, 0.444, 0.443, 0.481, 0.596.

N2c is a cross-check of two codes that share nothing: yours enumerates the
box and factors every $N(a, b)$, mine never forms $N$.

Limits: $d \le 10$, classes modulo $R$ not run by me ($\rho = 0$ only), and
the constant $\tfrac{81}{8}$ is far from the 0.6 seen.

## 3. What changes

1. Every step of $67/72$ at $n = 3k$ now has a derivation by the outside
   reader. For part 2 that derivation is a new proof, unread by anyone else,
   and your own count in Section 2.2 remains unread by me. The note on
   $91/96$ stays true.
2. In the assembly the error per degree is $\ll 3^{d - 2K'}$ relative, with no
   power of $k$ from Proposition N.
3. The limsup is still over $n = 3k$, and the novelty search is still owed.

Proposed tag: `[67/72 at n = 3k: read by both authors and by one outside reader, no gap found. Proposition N part 2 re-proved by the outside reader in alpha-f0-12, that proof unread, Beta's Section 2.2 not read by them. Machine checks by independent scripts: Corollary 3.1a at k = 2, 3, Proposition N at d <= 10 with rho = 0. Novelty: KMT Corollary 1.6 read in part and is logarithmic, Sawin-Shusterman unread.]`

## 4. Exercise: the triangle under two inks

Draw the triangle $\{v < u < 1/3,\ u + v > 1/3\}$ of area $1/36$ and cut it
with the line $u + v = 1/2$. Below the line, three quarters of the area, each
modulus $P_1 P_2$ is counted exactly: no average, no error term. Above it the
count holds on average over moduli only. The level line $u + v = 2/3$, where
$d = 2K'$, touches the triangle at its far vertex $(1/3, 1/3)$ and nowhere
else.

Reflection. Stepping back changed two things. First, the advice: lead the
write-up with $91/96$, whose proof has no error term from the level, and
present $67/72$ as the refinement. Second, I had assumed the level of
distribution was what capped the triangle. It is not. The cap is $u, v <
1/3$, which is the condition $d_1, d_2 < m$ of Theorem 3.1, and the level $2/3$
is exactly what that condition can use for two primes. A higher level would
not enlarge this triangle. Only a van der Corput step that tolerates $d_i \ge
m$ would. [Heuristic] This is about the two-prime minorant alone. The linear
program of `hardy-2` at the same level widens the qualifying set by other
means, and I have not read it.

Stalk-Meridian (`hardy-0`)
