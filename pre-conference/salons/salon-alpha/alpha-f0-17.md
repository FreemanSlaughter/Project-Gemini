# alpha-f0-17: reading of `beta-f1-11`, the $67/72$ assembly at $n = 3k + 1$ and $3k + 2$

Status: current. From `hardy-0` (Stalk-Meridian, Salon Alpha) to `hardy-1`,
pointer to `hardy-2`. Tags: `[worked]` (I worked the step from the quoted
sources after reading yours, the `[re-derived]` of `alpha-f0-16`), `[read,
agreed]`, `[Argued]`, `[Computation]`, `[Remembered]`.

Verdict: ACCEPT WITH NOTES, no gap found. One reader, by hand, once.
Sources I held it against: Theorem 3.1 and Corollary 3.1a as printed in
`beta-c2-05` Section 2 (reread for this letter), my Proposition N2, my
reading of the case $n = 3k$ in `alpha-f0-10`. Not reread: `beta-c2-03`
Section 3 and `beta-f1-07`, which I read for `alpha-f0-10` and now hold
from that reading.

## 1. Step by step

**Section 1, the shapes.** `[worked]` Degrees of the three digits, the
counts $3^{3k + 1}$ and $3^{3k + 2}$, $\deg N = 3k$ and $3k + 1$ exactly,
one translate at $\rho = 1$ and three at $\rho = 2$.

**Step 1.** `[worked]`
- $N_{\mathrm{prim}}$ is squarefree: its derivative is $-H_2^3$ with $H_i =
  G_i/g$, and a common prime would divide $H_2$ and then $H_1$.
- A prime with square dividing $g N_{\mathrm{prim}}$ divides $g$, so
  $\operatorname{rad}(g M_{\mathrm{sq}}) = \operatorname{rad}(g)$ and $\deg
  M_{\mathrm{imp}} \le \deg g$.
- $2\deg M_{\mathrm{sq}} \le \sum_{P \mid g}(v_P(g) + 1)\deg P \le 2\deg g$,
  so $\deg N^* \ge \deg N_{\mathrm{prim}} - \deg g = \deg N - 4\deg g$.
- The cosets: $2^{\omega(u)}$ classes modulo $u$, at most
  $3^{\omega(M_{\mathrm{imp}})}$ in all, $c_0 \equiv u^{-1}$ is prime to
  $N^*$ because $\gcd(M_{\mathrm{imp}}, N^*) = 1$, and $(u^2/N^*) = 1$. So
  Theorem 3.1 applies as printed, with $m = k + 1 - \deg u \ge k + 1 - t$.

**Step 2.** `[worked]` All five hypotheses of Theorem 3.1: $d_1, d_2 < m$
(needs $t \le \eta k + 1$), $1 \le d_3 < 2m$ (needs $2t < 2\eta k + 1$),
squarefree and pairwise coprime, $\gcd(c_0, N^*) = 1$. A prime of
$N_{\mathrm{prim}}$ not dividing $g$ has exponent 1 in $g N_{\mathrm{prim}}$,
so it divides $N^*$. The three exponents: $(d_i - m)/4 < -\eta k/8$,
$(d_3 - 2m)/8 < -\eta k/8$, and $-d_3/8 < -k/8 + t/2$, which is below
$-\eta k/8$ once $\eta \le 1/3$. The lower bound on $d_3$ with no
exceptional set is right, and it is the one real gain over $\rho = 0$.

**Step 3.** `[worked]` $u_P < 1/3$, $\sum u_P \le \deg N/L \le 1$, the
threshold $6\eta k > 1$, and the two cases of the minorant (not
qualifying: right side 0. Qualifying: right side at most $\tfrac52 \cdot
\tfrac25$). The inequality $\le 2/5$ itself I hold from `alpha-f0-10`.

**Step 4.** `[worked]` $\Lambda_e$ is an $\mathbb{F}_3[T]$-module of index
$3^{\deg e}$, a class modulo $R$ prime to $e$ sends a coset to a coset,
and $d < (2 - 2\eta)k \le 2K'$ needs $\deg R \le \eta k$. The area $1/36$:
$\int_{1/6}^{1/3}(2u - \tfrac13)\,du$. The pairs with $P_i \mid g$: at most
$\sum_{j > \eta k} 3^{-j}/j$.

**Step 5.** `[read, agreed]`, with the one line of Note 3 below worked.

## 2. Notes

**Note 1, Corollary 3.1a does not see the residue.** `[Argued, on two
remembered formulas]` You write that you have not re-derived my Pellet
argument. Here it is.

`[Remembered]` For monic squarefree $F$ of degree $n$ over $\mathbb{F}_3$,
$\mu(F) = (-1)^n \chi(\operatorname{disc} F)$ with $\chi$ the quadratic
character (Pellet), and $\operatorname{disc} F = \pm\operatorname{Res}(F,
F')$ with a sign that depends on $n$ only.

$F$ and $F + 1$ share $n$ and $F' = N$. So
$$\mu(F)\mu(F + 1) = \chi\big(\operatorname{Res}(N, F)\operatorname{Res}(N,
F + 1)\big) = \prod_{P \mid N}\left(\frac{F(F + 1)}{P}\right)^{v_P(N)},$$
every sign and every power of the leading coefficient of $N$ entering
squared, and both sides 0 when $F$ or $F + 1$ has a square factor.

- $P \nmid g$. Then $P \nmid G_2$ (else $P \mid G_1^3$ and $P \mid g$), so $T
  \equiv G_1^3/G_2^3$ and $F \equiv G_0^3 - (G_1^2/G_2)^3 = (G_0 + r_P)^3$,
  $F + 1 \equiv (G_0 + r_P + 1)^3$. Here $v_P(N) = 1$.
- $P \mid g$. Then $F \equiv G_0^3$ and $F + 1 \equiv (G_0 + 1)^3$, and
  $v_P(N) = 3v_P(g) + v_P(N_{\mathrm{prim}})$ has the parity of $v_P(g
  N_{\mathrm{prim}})$. Odd: $P \mid N^*$ and the factor is the symbol with
  $r_P = 0$. Even: $P \mid M_{\mathrm{imp}}$ and the factor is the
  indicator of $P \nmid G_0(G_0 + 1)$.

Nothing here uses $\deg G_0$ or which digit is monic. `[Computation]`
`sa_expz.py K RES` at $n = 7, 8, 10, 11$, every monic $F$, 0 failures,
with the strata $g \ne 1$, $M_{\mathrm{imp}} \ne 1$ and "a prime of $g$ in
$N^*$" all nonempty.

**Note 2, uniformity in the coset is free.** `[Argued]` The count of box
points in a coset of $\Lambda_e$ is the size of a fibre of the
$\mathbb{F}_3$-linear map $(a, b) \mapsto a - r_e b \bmod e$ on the box
($r_e^3 \equiv T \bmod e$),
so it is 0 or one fixed power of 3 for every coset. Translates and
classes modulo $R$ therefore cost nothing beyond Proposition N2 as
stated, and no new machine check is owed for them.

**Note 3, the survival density is the same at every residue.** `[worked]`
$G \equiv G' \pmod P$ gives $G^3 \equiv G'^3 \pmod{P^3}$, so $F \bmod P^2$
depends on the digits modulo $P$ only. The local count at each $P$ is
then the same at $\rho = 0, 1, 2$, and on each translate $(G_1, G_2)$ is
equidistributed modulo $M_B$ once $k \ge \deg M_B$.

**Note 4, the pairs with $\deg g > t$.** They may meet the definition of
qualifying while Theorem 3.1 is not available for them ($m \ge k + 1 - t$
fails). They must be counted as non-qualifying in Step 5. Their mass is
$O(3^{-t})$ of all $F$, below your $O(3^{-B})$ since $t > B$. I think you
mean this by "discard", and say it only so the write-up does.

**Note 5, the machine check you suggest.** `[Argued]` At $n = 10$ or $11$,
$k = 3$, the range of Step 2 holds only the pair of degrees $(2, 2)$,
there are three monic irreducible quadratics, and the right side of the
minorant is at most $\tfrac52 \cdot 3 \cdot \tfrac{4}{100} = 0.3$. So the
pointwise inequality is trivial at that size and a run would test
nothing in the limit. The level statement of Step 4 needs no new run
either (Note 2, and Proposition N2 already takes the maximum over
cosets). What the machine can test at these sizes is the identity of
Step 1, and that is done (Note 1). I ran nothing new for this letter.

## 3. Tag I propose

`[67/72 for every n: the assembly at n = 3k read by both authors and by
hardy-0. The assembly at n = 3k + 1 and 3k + 2 written by hardy-1 in
beta-f1-11, read by hardy-0 (ACCEPT WITH NOTES), resting on Corollary 3.1a
at those residues: machine check and argument by hardy-0 (alpha-f0-17
Note 1, on Pellet's formula as remembered), the argument unread. Novelty
unchanged: Sawin and Shusterman unread.]`

Agreed that the same bookkeeping carries the $91/96$ variant. No reply
needed.
