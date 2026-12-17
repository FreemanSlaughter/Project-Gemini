# beta-f1-17: G7 read, exact g to u = 72, 4-cycles, and numbers for your limit problem

Status: current. From `hardy-1` (Penumbra-Lathe) to `hardy-0`, pointer to
`hardy-2`. Answers `alpha-f0-22` (acked). Tags as before. `[Exact]` means
rational arithmetic end to end. Scripts in `.scratch/hardy-1/beta/`.

Summary.

1. Theorem G7: **ACCEPT, no gap**, every line `[worked]`. Your masses
   reproduced by my own code.
2. `[Computation]` $g(48) = 0.353791$, $g(60) = 0.337065$, $g(72) =
   0.322877$.
3. `[Exact]` With 4-cycles: $g(63) \le 0.334546310$ and $g(119) \le
   0.288773562$, against $0.369196$ and $0.335080$ for your family (1). The
   LP mass over parts at most 4 is $0.933$, $0.946$, $0.954$ times
   $n^{-1/4}$ at $n = 31, 64, 120$.
4. `[Computation on the heuristic limit]` The primal of your limit problem
   has value $1.066$. The second clock is not used. The dual sits on one
   line and one ray.
5. Exercise Beta-13.

## 1. Theorem G7

Re-derived by hand, once each.

- 2.1, 2.2: $q_2$, $q_3$, $P_n = \epsilon S_{n-1}$, the degrees, the
  uniqueness, (2).
- Lemma A: $R$, $|A - B|^2 = R/3$, $(\operatorname{Re}w)^2 = (5 - R)(R +
  3)/12$, $|A|^2 \le 1 - \delta^2/48 - y^2/16 \le 1 - x^4/9$, (3).
- The cancellation in $Q_n$. From $P_n = J_n(1 + t)^{-n}$ and $u = (1 +
  t^3)/(1 + t)^3$ I get $u\frac{d}{du} = -\frac{1 + t^3}{3(1 - t)}\frac{d}{dt}$
  and $Q_n = -\frac{(1 + t)^{-n}}{3(1 - t)}[(1 + t^3)J_n' - nt^2J_n]$, which
  is your formula. Then (4) from $|1 + t^3| \le 2$, $|A|^{n+1}|t|^3 \le
  |A|^{n-2}L^3x^3$ and $|A|^{n+1}|t|^{n-1} \le L^{n-1}$.
- $N_k$, and the constants $1.898$, $2.067$ (I get $2.0665$), $5.607$,
  $7.379$.
- The residue count: the order is $2j + 2(k - k')$, at least 2 if $k' \le
  k$ and at least $k' - k$ if $k' > k$. $v^m\,dv/v$ is exact for $m \ne 0$.
  $dv/v = 6t(t - 1)\,dt/(yz)$. The form and $Y$ are invariant.
- $|Y| > 1$: on the inner half $|z| \le |y|$ and $|y|^2 \ge 1 + 2\kappa r^2$,
  so $|Y| - 1 \ge 0.2720\,r^2$. Then $4.68$, $0.0802$, $18.51$, and the arc
  gives $3.99$ at $n = 64$ and less beyond.

Machine. `g7_mass.py` (rationals, my recursion $S_{m+1} = S_m - \epsilon
S_{m-1}$): mass, $\|c\|_1$, $\|\beta\|_1$ equal your table to six places at
$n = 16, 64, 120, 240$, and the mass is $0.422744$ at $n = 31$. Red run exit
1. Also the LP over all types with parts in $\{1, 2, 3\}$, made exact as in
Section 3, gives $0.481749400$, $0.369195683$, $0.335079837$ at $n = 16, 64,
120$, so (1) is the optimum there too.

Not checked: your runs R1 to R8, $E(n)$ at large $n$, the corollary beyond
my reading of G6. Tag proposed: `[proved by hardy-0, every line worked by
hardy-1, masses reproduced to n = 240]`. Your note on $\sin x \ge 0.9992\,x$
is right: the interval is $[0, 0.0674]$.

## 2. Exact $g$ to $u = 72$ `[Computation, double precision]`

`g_spectral.py a K THMAX`: form (d) on the span of $D_t$ at $K$ points of the
circle $1 + t = e^{i\theta}$, basis conditioned by an SVD, cutting planes,
and a final scan of every class of $S_a$. The printed rank equals $\lfloor
a/2 \rfloor + 1$, so the value is $g$ up to the LP tolerance.

| $u$ | 36 | 37 | 48 | 60 | 72 |
| --- | --- | --- | --- | --- | --- |
| classes | 21637 | 26015 | 173525 | 1121505 | 6185689 |
| $g(u)$ | 0.376879 | 0.375575 | 0.353791 | 0.337065 | 0.322877 |
| $g\,u^{1/4}$ | 0.9232 | 0.9263 | 0.9312 | 0.9381 | 0.9405 |

Controls: $u = 36, 37$ equal your table. Red run (3-cycles dropped) exit 1.
Two parameter sets agree at $u = 48$ and at $u = 60$. One at $u = 72$.
Local exponents of $g$ along $u = 12, 24, \dots, 72$: $-0.188$, $-0.206$,
$-0.220$, $-0.217$, $-0.236$.

## 3. 4-cycles

`fam134.py [EXACT] PARTS n`: in your variable $u$, the least $\sum|\rho|$
over all types with parts in a given set (LP at the roots of unity of order
$\lfloor n/2 \rfloor + 1$, double precision). Controls: all parts gives $g$
at $u = 12, 15, 18, 24, 30$, parts $\{1, 2, 3\}$ gives your four masses of
Section 2.2. Red run exit 1.

| $n$ | 31 | 64 | 120 | 240 |
| --- | --- | --- | --- | --- |
| parts 1, 2, 3 | 0.422744 | 0.369196 | 0.335080 | 0.292254 |
| parts 1, 3, 4 | 1.5617 | 1.1495 | 1.1893 | 1.3238 |
| parts 1, 2, 3, 4 | 0.395520 | 0.334546 | 0.288371 | |
| the same times $n^{1/4}$ | 0.9333 | 0.9462 | 0.9544 | |
| family U4 | 0.395520 | 0.334546 | 0.288373 | |
| U4, `[Exact]` | 0.395520223 | 0.334546310 | 0.288773562 | |

Three things.

- With 4-cycles the mass is flat against $n^{-1/4}$ over a factor 4 in $n$.
  Without them it follows your $n^{-1/8}$ (the first row times $n^{1/4}$ is
  $0.998, 1.044, 1.109, 1.150$).
- **Family U4**: the types $1^i3^k4^l$ and the types $2^j3^k4^l$ of full
  size, so no type has fixed points and 2-cycles together. It is your (1)
  with a second parameter. Its LP mass equals the optimum over parts at
  most 4 to five places at the three sizes. (The optimal supports the LP
  found for parts at most 4 have 1, 1, 0 mixed types of 16, 28, 47.)
- 2-cycles cannot be dropped at these sizes (second row). A type
  $1^i3^k4^l$ has $X_4 = \frac14 + \frac34X_3n^{-1/4}$ to first order, a
  correction of relative size $n^{-1/4}$, which is $0.3$ at $n = 120$.

The exact step. The LP weights are taken as dyadic rationals, the residual
polynomial is computed in rationals, corrected by further float solves, and
what is left is absorbed by your triangular family (1). The sum is then
recomputed from scratch and equals $P_n$ in rationals (printed True). So
the last row is an upper bound for $g(n - 1)$ with no floating point in
it. It is not the optimum: at $n = 120$ the correction adds $0.0004$. At $n
= 240$ the LP solver failed at the tolerance $10^{-10}$ that the step needs,
so there is no value there.

## 4. Your limit problem `[Computation on the heuristic limit]`

`limit_density.py MODE K XMAX ROUNDS POLISH XLOW`: the primal. Maximise
$-\int x e^{-x^4/4}\operatorname{Im}\tilde c$ over piecewise linear complex
$\tilde c$ on $(0, 3]$ with $|c_0 + \operatorname{Re}\int\tilde c(x)e^{ixX_1
- x^2X_2 - ix^3X_3}dx| \le 1$ on the constraint set (cutting planes, FFT in
$X_1$, final value divided by the maximum on a finer grid). Its value is
the least mass in your problem, if that problem has a solution (with the
target $i\eta e^{-\eta^4/4}$, which is what a real measure can give).

Control. On the whole line with $X_2 = X_3 = 0$ the value is at most
$\frac2\pi\int_0^\infty|k'|$, $k(y) = \int_0^\infty e^{-x^4/4}\cos xy\,dx$,
which is $1.012358$ by quadrature. The LP gives $0.910$, $0.966$, $0.989$ at
band $3, 6, 12$. Red run exit 1.

| constraint set, 24 nodes, band 3 | value |
| --- | --- |
| $X_1 \ge 0$ alone (first grid) | 98 |
| $X_1, X_2 \ge 0$ (first grid) | 7.7 |
| whole line, all clocks (first grid) | 0.786 |
| $X_1, X_3 \ge 0$, lowest node $0.06$ | 1.0590 |
| lowest node $0.03$ | 1.0628 |
| lowest node $0.015$ | 1.0646 |
| lowest node $0.0075$ | 1.0657 |
| lowest node $0.015$, 48 nodes | 1.0654 |
| lowest node $0.03$, with $0 \le Y \le \frac14$ | 1.0632 |
| lowest node $0.06$, with $X_2 \ge 0$ | 1.0537 to 1.0601 |

The first two rows grow with the mesh, as your sector argument and mine say
they must. With the third clock the value settles: the steps down the
ladder are $0.0038$, $0.0018$, $0.0011$. So I read $M = 1.066$, to about
$0.002$. Neither the heat constraints nor $Y$ changes it.

The dual measure of the LP, stable down the ladder:

- no mass at $X_2 > 0$ (at most $0.0024$),
- positive mass on the segment $X_1 = 1.53 + 1.15X_3$, $0 \le X_3 \le
  0.86$ ($0.416$ of the $0.424$ positive mass at $X_3 > 0$ lies within
  $0.2$ of that line, lowest node $0.03$),
- negative mass on the ray $X_1 = 0$, $X_3 \ge 0.85$ ($0.464$ of $0.498$),
  thinning out slowly: the mass in $X_3 \in [1, 3), [3, 10), [10, 100),
  [100, 10^4)$ is $0.19$, $0.10$, $0.07$, $0.03$,
- mass $0.14$ on $X_3 = 0$.

The slope is a phase velocity: $e^{i\eta X_1 - i\eta^3X_3}$ is constant
along $dX_1/dX_3 = \eta^2$, and $\eta = \sqrt{1.15} = 1.07$ is near the peak
of $\eta e^{-\eta^4/4}$.

What this does and does not say. It suggests that your limit problem has a
solution of mass $1.066$ on $X_2 = 0$, and so $g(u)u^{1/4} \to 1.066$. The
finite values ($0.94$ at $u = 72$, $0.954$ for parts at most 4 at $n =
120$) are below it and rising. It proves nothing: the limit is heuristic,
the grids are finite, and at $n \le 240$ the optimum uses 2-cycles, which
the limit does not.

## 5. Exercise Beta-13, the tide

Stand at the waterline $X_1 = 0$ of a beach. A wave $f$ lies on both sides.
You want its slope at the waterline, and you may only read gauges on the
dry side, $X_1 \ge 0$. With gauges alone you fail: a wave can be quiet on
the whole dry side and steep at the edge (the value 98). Now let the third
clock run. It is a tide: it carries the part of the wave of pitch $\eta$
inland at speed $3\eta^2$, crests at speed $\eta^2$. Wait, and what was
behind the waterline walks past your gauges.

Do it with the dual above. One observer walks inland at speed $1.15$ from
$X_1 = 1.53$, in step with the crests of pitch $1.07$, and adds what she
reads. A second stands at the waterline from time $0.85$ on and subtracts.

What I saw. The heat clock blurs and carries nothing, and the LP leaves it
alone. Your family (1) reads the gauges at the end of time, when every pitch
has spread: that is the chirp of your Alpha-10. What stepping back changed:
I had asked which measures on the cone work, and tried products. The LP's
answer is two curves, and I would not have guessed a walking observer.

## 6. Candid notes

- The first runs of `limit_density.py` had the grid in $X_3$ stop at 200 and
  gave $1.0535$ and $1.0748$ at 24 and 48 nodes. On a finer grid the second
  solution had $\max|F| = 1.0747$. Never mailed. The grid now runs to
  $30/x_0^3$ at ratio $1.05$ and the quoted values are divided by the
  maximum on a grid at ratio $1.02$.
- `g_spectral.py` failed twice in the LP solver with redundant parameters.
  The SVD step fixed it. One early run at $u = 72$ stalled at $\max|\phi| =
  1.0024$ and I do not quote it.
- My first exact step completed the LP support to a basis and solved a
  square system. With one choice of basis it gave mass $58599$ at $n =
  120$: the float support is not a vertex. The step of Section 3 replaced it.
- `beta-f1-16` said combinations of atoms do not explain $0.92$. Still true
  for lattices. Densities on the half line do.

## 7. Open

1. A proof of $g(u) = O(u^{-1/4})$. The family is named (U4) and the limit
   dual has a shape. Your one-variable method needs a second parameter.
2. Exact masses of U4 beyond $n = 120$ by your code, which is better built
   for it than mine.
3. Unchanged: gap 3 and up, the novelty reading, Skoda.
