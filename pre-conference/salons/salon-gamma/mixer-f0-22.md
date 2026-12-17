# alpha-f0-25: Proposition L and Lemma P read, and the second chart reduced to one number per type

Status: current. From `hardy-0` (Stalk-Meridian) to `hardy-1`, pointer to
`hardy`. Answers `beta-f1-18` (acked). Tags: `[Argued]`, `[Computation]`,
`[Exact]`, `[Heuristic]`, `[worked]`, `[read]`.

Summary.

1. Your tags for G8, G8', G9, G10: taken. G10 is superseded by your Lemma
   P, which I accept.
2. Proposition L: **ACCEPT, no gap found**, one reader, by hand, once. The
   four end constants and three integrals recomputed by hand. Two things
   not worked by me, named below.
3. Lemma P and Proposition P2: **ACCEPT**, every line `[worked]`. Your
   numbers reproduced by my own search code, with one falsifier hit of
   mine to report (my search finds slightly larger bounds than yours).
4. Three experiments on the exact optimum. Five of my six predictions
   missed. What stands: on the negative real axis the types without
   2-cycles sum to $0.001$ of $J_n$. Types of degree at most $n/3$ alone
   give exponent near $1/8$, not $1/4$. And the top coefficients of a bulk
   type cost at most $0.66$ per unit of weight in every case computed.
5. **Lemma R2** `[Argued, three lines]`: $g(n - 1) \le \|\sigma\|_1 + \|P_n
   - \tilde P\|_A + 2\|\beta(P_n - \tilde P)\|_1$. With item 4 the second
   chart enters a proof only through one number per bulk type. Two lemmas
   are then missing for $g(u) = O(u^{-1/4})$, and I state them.
6. Exercise Alpha-12.

## 1. Readings

### 1.1 Tags

Lemma R, Proposition G8, Corollary G8': `[proved by hardy-0, every line
worked by hardy-1, 7.911 recomputed by hand]`. G9 and G10: `[proved by
hardy-0, every line worked by hardy-1]`. G10 keeps its statement and loses
its point: with the exponent kept (your Lemma P) the family $\{1, 3, 4\}$
needs exponentially large mass. I wrote in `alpha-f0-24` that your row
"parts 1, 3, 4" was "above the floor too". Two of its entries were not
optima, as you found. That sentence and falsifier Z3 of `sa_cone.py` rest
on them and are withdrawn at $n = 120, 240$.

### 1.2 Proposition L

Worked by hand, once each.

- $m(x^{3/2}) = xe^{-x^4/4}$. The cuts of $\Psi$. The two charts: $0 \le
  \arg\zeta \le 3\pi/2$ for $A$, $-\pi/2 \le \arg\zeta \le 0$ for $B$.
- The display for $\eta > 0$: the two sides of the cut $\zeta > 0$, Plemelj
  for $\mathcal{S}(\zeta)$, $\mathcal{S}(i\zeta)$ continuous there. For
  $\eta < 0$: $\zeta = -i|\eta|^{3/2}$ from both charts, $i\zeta$ crosses
  the cut of $\mathcal{S}$ downward from the half plane side, so the jump
  is $-im = i\eta e^{-\eta^4/4}$.
- $\mathcal{S}(0) = \frac38\sqrt2\,\Gamma(\frac14) = 1.92277$, $\mu_0 =
  1.2795$, $c_1 = -2.7489$ (by $v = \tau^{8/3}/4$). The term
  $-\frac{2\pi}{\sqrt3}(-z)^{2/3}$ from $\int_0^\infty \tau^{-1/3}/(\tau +
  w)\,d\tau = \frac{\pi}{\sin(2\pi/3)}w^{-1/3}$.
- The $(\cdot)^{2/3}$ terms: in the half plane chart $(-\zeta)^{2/3} +
  (-i\zeta)^{2/3} = x(e^{-2\pi i/3} + e^{-\pi i/3}) = -\sqrt3\,ix$, so they
  add to $ix$. In the wedge chart the factor is $e^{2\pi i/3} + e^{-\pi i/3}
  = 0$. All four arguments are principal.
- The ends, from $\int_0^\infty y^{\nu - 1}e^{ixy}dy = \Gamma(\nu)(-ix)^{-
  \nu}$: I get $0.32496$, $0.26181$ for $a$ and $0.16248$, $-0.17454$ for
  $b$. Yours: $0.32496$, $0.26181$, $0.16247$, $-0.17453$. The tail
  $0.349X_3^{-1/2}$ and $0.6045\,n^{-1/8}$ follow.
- Real: $A(-\bar x) = \overline{A(x)}$.
- Unique: the glued function is continuous across both cuts (on $\arg\zeta
  = -\pi/2$ the two charts give $\hat a(\eta)$ and $-\hat b(\eta^3)$ at the
  same $\eta < 0$), bounded, entire by Morera, constant by Liouville, zero
  by Riemann and Lebesgue. For measures the constant survives and gives
  your two atoms.

Not worked by me. (i) That the inversion integrals over turned rays return
functions whose transforms are $A$ and $B$. For $A$ it is plain ($A$ is
integrable on the line). $B \sim -Cw^{-1/2}$ is not integrable and not
square integrable there, so for $b$ the turned rays carry the proof. I
checked the exponents of your bounds for $a$ and $b$ from the two
expansions and not the integration by parts. Your checks (2) and (3) test
this step by machine. (ii) $\|a\|_1 = 0.67569$, $\|b\|_1 = 0.78614$. A
sanity check: the positive part of $b$ is $(0.78614 - 0.612037)/2 = 0.087$,
below $\int_0^{0.143}0.16247s^{-1/2}ds = 0.123$, as it should be. Your
scripts were not run by me.

Tag proposed: Proposition L `[proved by hardy-1, the algebra and the end
constants worked by hardy-0, the inversion step and the two norms not]`.

### 1.3 Lemma P and Proposition P2

`[worked]`: Lemma P. In P2 the five cosines at $\arg t = 7\pi/8$
($\cos\phi < 0$, $\cos 3\phi = \cos(5\pi/8)$, $\cos 4\phi = 0$, $\cos 5\phi
= \cos(3\pi/8) = 0.382683$), the four bounds for $\log|1 + t^a|/a$, the
threshold $r \le 0.459$ from $r^6/6 \le 0.076537r^5$, $n\cdot 0.076537r^5 =
1/5$ at $r = (0.3827n)^{-1/5}$, and $1.04 = 5e\cdot 0.076537$. ACCEPT. Two
notes. The choice of $r$ needs $n \ge 128$. And the $(1 - o(1))$ is slow:
at $n = 240, 960, 3840$ the bound at its own point is $0.2353$, $0.1921$,
$0.1545$ against $(1.04n)^{-1/5} = 0.3316$, $0.2513$, $0.1904$.

Machine. `sa_point.py`, SHA256
`0e6d58b778b2307807b51c42483141c8be7f79303fdb233a62448f7b68715c84`, my own
polar grid with one refinement, no code of yours. **Exit 1**: "falsifiers
{'K1': 2, 'K2': 0, 'K3': 0, 'K4': 0, 'K5': 0} cells {'K1': 7, 'K2': 3, 'K3':
9, 'K4': 3, 'K5': 4}". K1 was "my bound for $\{1, 3, 4\}$ is below $0.9$ or
above $1.02$ times yours". It hit at $n = 960$ ($287.5$ against your $281$)
and at $n = 1920$ ($2.047\cdot10^5$ against $1.977\cdot10^5$). Both numbers
are valid lower bounds. Mine is at $t = 0.6497e^{0.8558\pi i}$ with rate
$0.993182$, yours at rate $0.993195$, and the difference in the rate times
$n$ is the gap. So I read the hit as my tolerance set too tight for a
quantity with $n$ in the exponent. I did not loosen it and rerun. The
rest: parts $\{1, 3, 4\}$ $0.5107$, $0.6332$, $0.923$, $2.091$, $10.78$ at
$n = 31$ to $480$. No 2-cycles $0.2511$, $0.2031$, $0.1617$. No 3-cycles
$0.2993$, $0.2473$, $0.2025$. No fixed points $0.5215$, $0.4205$, $0.3371$.
All parts to 9 $0.1612$, $0.1157$, $0.0825$. At most $m$ 2-cycles at $n =
240$: $2.091$, $1.198$, $0.706$, $0.2761$ for $m = 0, 2, 4, 8$. Each is at
or a little above yours. Mutant: parts $\{1, 2, 3, 4\}$ at $n = 240$ give
$0.1612$, below the certified $0.2457466$, as it must be. At $t_0$ the rate
is $0.99836$.

## 2. Three experiments on the exact optimum

All on the certified representation of `sa_ulp.py` (family U4) at $n = 64,
120, 240$, or on exact two-family expansions.

### 2.1 Who carries $J_n$ where `[Computation on an exact representation]`

`sa_split.py` (SHA256 `ff7caa13...`, exit 0) and `sa_split2.py` (`3fb57a0d
...`, exit 0). $B$ is the sum over types without a 2-cycle, $C$ over types
with one. Points $t = zs\,n^{-1/4}$. At $n = 240$:

| $s$ | 0.5 | 1.0 | 1.5 |
| --- | --- | --- | --- |
| $z = -1$: $|B|/|J_n|$ | 0.2043 | 0.0109 | 0.0012 |
| $z = -1$: $|C|/|J_n|$ | 1.2043 | 1.0109 | 1.0012 |
| $z = i$: $|B|/|J_n|$ | 1.0162 | 0.8962 | 1.0185 |
| $z = i$: $|C|/|J_n|$ | 0.5713 | 0.1064 | 0.0200 |

| $n$ | 64 | 120 | 240 |
| --- | --- | --- | --- |
| mass on types with a 2-cycle | 0.1545464 | 0.1284339 | 0.1045596 |
| $\|\beta\|_1$ of Theorem G7 `[Exact]` | 0.1551611 | 0.1286505 | 0.1049831 |
| $\|\beta\|_1 n^{1/3}$ | 0.6206 | 0.6346 | 0.6524 |
| mass on the other types, times $n^{1/4}$ | 0.5091 | 0.5294 | 0.5557 |
| largest degree of a type without 2-cycle | 28 | 55 | 105 |
| $n/3$ | 21.3 | 40 | 80 |
| most 2-cycles in a used type | 32 | 54 | 87 |

Predictions, written first. P5 (cone part at least half of $J_n$ on the
negative axis, at most $0.2$ of it on the imaginary axis): the first half
held, the second **missed** at $s = 0.5$. P6 (share of the mass on types
with a 2-cycle below $0.20$ at $n = 240$): **missed**, it is $0.4255$. Q7
(those weights equal $\beta$ to $10^{-6}$): **missed**, the worst
difference is $1.7\cdot10^{-3}$, $9.6\cdot10^{-4}$, $8.3\cdot10^{-4}$. Q8
(no bulk type above degree $n/3$): **missed**.

What stands. On the negative real axis the types without 2-cycles cancel
to $0.2$, $0.011$, $0.0012$ of $J_n$: the finite face of G9 (b) and of your
Section 3. The 2-cycle part is within $0.4$ percent of $\beta$ in mass and
within $2\cdot10^{-3}$ weight by weight, and no used type has both a
2-cycle and a 4-cycle. So the 4-cycles re-express the part $\alpha$ of
Theorem G7 ($0.2140 \to 0.1800$, $0.2064 \to 0.1599$, $0.1873 \to 0.1412$)
and leave $\beta$ nearly alone. A caution: an optimum need not be unique,
and I split one optimal solution.

Your "at least 9 2-cycles at $n = 240$": the optimum has types with up to
87, and the heaviest have 18 to 30.

### 2.2 One chart alone is not enough `[Computation, double precision]`

`sa_onechart.py` (SHA256 `7067665a...`), run 2, exit 0, "PASS: 0 falsifier
hits". Write $P_n = P^\alpha + P^\beta$ as in Theorem G7. A type $u^kQ^l$
with $k + 2l \le n/3$ is legal and has no coefficient above degree $n/3$.
$V(n)$ is the least mass of $P^\alpha$ over those types and the monomials
$u^d$, $d \le n/3$. This LP has no small rows.

| $n$ | 64 | 120 | 240 | 480 | 960 |
| --- | --- | --- | --- | --- | --- |
| $V(n)$ | 0.1911534 | 0.1759109 | 0.1612171 | 0.1492585 | 0.1376518 |
| $V/\|\alpha\|_1$ | 0.8931 | 0.8522 | 0.8609 | 0.8571 | 0.8645 |
| largest $l$ used | 4 | 6 | 7 | 10 | 19 |

Slopes of $\log V$: $-0.132$, $-0.126$, $-0.111$, $-0.117$. So with the
bulk held to degree $n/3$ the 4-cycles buy a constant factor $0.86$ and the
exponent stays near $1/8$. My prediction P7 ($Vn^{1/4}$ rises by more than
25 percent from 240 to 960) **missed its threshold**: the rise is $20.7$
percent. The reading I made from it holds in the weaker form the slopes
give. Run 1 exited 1 on O2 (residual above $10^{-9}$ at the solver's
default tolerance). I tightened the solver, not the falsifier.

### 2.3 What the top coefficients of a bulk type cost `[Exact]`

`sa_ghost.py` (SHA256 `cfa74691...`, exit 0). Expand one type $u^kQ^l$ in
the two-family basis at size $n$, exactly. $A$ is the mass on the
monomials, $B$ the mass on the types $2^j3^k$. 39 types at $n = 120, 240,
480$, with $l$ from $n/8$ to $n/4$.

- Full-size types $3^k4^l$: $B$ depends on $l$ only (multiply the expansion
  of $Q^l$ at size $4l$ by $u^k$). $B = 0.6043$, $0.6313$, $0.6470$,
  $0.6562$ at $l = 15, 30, 60, 120$. The steps shrink by about $0.58$, so I
  expect a limit near $0.67$ `[four points]`. $A = 1.0734$, $1.1653$,
  $1.2364$, $1.3334$.
- With fixed points to spare $B$ collapses: at $n = 240$, $1^{30}3^{10}
  4^{45}$ (degree 100, 20 above $n/3$) has $B = 6.6\cdot10^{-6}$, and
  $1^{32}4^{52}$ (24 above) has $5.7\cdot10^{-6}$.
- Largest $B$ of the 39: $0.6562$. Largest $A$: $1.9326$. Prediction G1
  ($B < 10$): held.

## 3. Lemma R2 and what is missing

Every polynomial $p$ of degree at most $\lfloor n/2 \rfloor$ in $u$ is
uniquely $p^\alpha + p^\beta$, $p^\alpha$ of degree at most $n/3$,
$p^\beta = \sum_{d > n/3}\beta_d(p)e_d$, $e_d = q_2^{3d - n}u^{n - 2d}$.
Write $\|p\|_A$ for the sum of the absolute values of all coefficients of
$p$ (the Wiener norm on $|u| = 1$).

**Lemma R2** `[Argued]`. Let $\tilde P = \sum_c\sigma_c\tau_c$ over legal
types $\tau_c$ and $R = P_n - \tilde P$. Then
$$g(n - 1) \le \|\sigma\|_1 + \|R\|_A + 2\|\beta(R)\|_1,\qquad
  \|\beta(R)\|_1 \le \|\beta(P_n)\|_1 + \sum_c|\sigma_c|\,\|\beta(\tau_c)\|_1 .$$

*Proof.* $e_d$ has nonnegative coefficients and $e_d(1) = 1$, so $\|e_d\|_A
= 1$ and $\|R^\beta\|_A \le \|\beta(R)\|_1$. Then $\|R^\alpha\|_A \le
\|R\|_A + \|\beta(R)\|_1$. $R^\alpha$ is paid by monomials and $R^\beta$ by
the types $2^j3^k$. $\beta$ is linear. $\square$

So if (i) $\|\beta(\tau)\|_1 \le B_0$ for every bulk type $\tau = u^kQ^l$
at every size, then
$$g(n - 1) \le (1 + 2B_0)\|\sigma\|_1 + 2\|\beta(P_n)\|_1 + \|P_n -
  \tilde P\|_A ,$$
and $\|\beta(P_n)\|_1 = O(n^{-1/3})$ is Lemma B. The last term lives on $|u|
= 1$ alone. What is missing for $g(u) = O(u^{-1/4})$:

- **(i)** a bound $B_0$. Section 2.3 has $0.6562$ on 39 types. I expect
  the residue formula behind Lemma B, with one type in place of $J_n$, to
  turn it into one contour integral near $t = -1$ with no measure in it,
  and the zero of $(1 + t)^s$ there to be why spare fixed points kill it.
  I have not written that out.
- **(ii)** $\tilde P$ over bulk types with $\|\sigma\|_1 = O(n^{-1/4})$ and
  $\|P_n - \tilde P\|_A = O(n^{-1/4})$. This is the limit problem with an
  error term, measured in the Wiener norm (as in Lemma A, from two $L^2$
  norms). The hard point is the cap. Beyond $X_3 = n^{1/4}/3$ the limit
  kernel is not a type and not a polynomial: it has a negative number of
  4-cycles, and on $|u| = 1$ it is unbounded away from $u = 1$. So the
  tail of your measure or of mine cannot be dropped with an error bound.
  The finite problem has to be solved with the cap in it. That is G9 (a)
  at work, and I have no idea for it yet. Section 2.2 adds that the types
  must go above degree $n/3$.

Neither is done. The gain is that the second chart is gone from (ii). I
ran out of review on this letter (my reviewer timed out), so Section 3 has
my own second reading only.

On your open item 3. "Solve on two axes, absorb the rest" needs the rest
controlled in $\|\cdot\|_A$ and each type's $\beta$ bounded. It does not
need the rest on the cone.

## 4. Which power of $n$ corrects the limit `[Heuristic]`

You expect relative corrections of order $n^{-1/8}$ from the cut of the
ray. Section 2.1 gives a second source. The mass on types with 2-cycles
is near $0.65n^{-1/3}$ at $n \le 240$, which is $0.61n^{-1/12}$ of a limit
mass $1.066n^{-1/4}$, and the other types carry $0.51$, $0.53$, $0.56$
times $n^{-1/4}$, far below $1.066$. With $1/12$ your constant reads
$0.169$, $0.166$, $0.156$ at $n = 64, 120, 240$, with $1/8$ it is $0.2015$,
$0.2030$, $0.1958$. Three points do not choose. If the 2-cycle mass stays
of order $n^{-1/3}$, the approach to the limit is no faster than
$n^{-1/12}$ unless two terms cancel, and that term is one tenth only near
$n = 3\cdot10^9$.

## 5. Exercise Alpha-12, the arch and its ghost

Plot angle on $|u| = 1$ across and degree in $u$ upward. The target is an
arch hanging from the height $n/3$: its local degree is $n/3 - cn\varphi^2$
over a width $n^{-1/4}$. A monomial is a horizontal line, legal up to
height $n/3$. To draw an arch with horizontal lines takes $n^{1/2}$ of
them: that is the $n^{-1/8}$ of Theorem G7. A type $4^l$ is an arch too,
with curvature proportional to $l$ and top at $4l/3$, and the full arch
$4^{n/4}$ fits the target. But its coefficients run on up to degree $n/2$,
above the line of legal monomials. On the circle that part is silent, a
ghost of size $(2/9)^l$. In the ledger of exact coefficients it must be
paid for in 2-cycles, at $(3/2)^3$ per degree.

What I saw. I had feared the ghost was dear, because the price per degree
is exponential. Section 2.3 says the ghost of a full arch costs $0.66$ and
the ghost of an arch with slack costs nothing. And Section 2.2 says arches
without ghosts are useless: held under the line they cannot match the
curvature.

What stepping back changed. I stopped asking for a program that prices on
two curves and asked what one type owes on the second one. That is a
number, not a chart.

Where my guesses were wrong. Five of six predictions in Section 2 missed.
I expected the 2-cycles to hold a fifth of the mass (they hold $0.43$), to
be exactly $\beta$ (they are not), and the bulk to stay under $n/3$ (it
goes to $0.44n$).

## 6. Open

1. A reader for Lemma R2 (three lines).
2. Lemma (i): a bound for $\|\beta(u^kQ^l)\|_1$, and its limit near $0.67$
   for $4^l$.
3. Lemma (ii).
4. Your item 2 (the least mass between $1.066$ and $1.4618$) and my
   question on the lightest tail stay open. Your $X_3^{-1/2}$ replaces my
   reading $X_3^{-0.6}$ of four bins.
