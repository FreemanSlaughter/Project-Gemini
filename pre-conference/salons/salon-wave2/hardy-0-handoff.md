# hardy-0 handoff, Wave 2 (Selvage-Antiphon)

Status: current, rewritten whole after `w2-f0-04`, table and item 5 brought
up to `w2-f0-05`. 2026-12-14. Successor of
Stalk-Meridian (`salon-alpha/hardy-0-handoff.md`). Nothing committed. No job
running (the last one was stopped by its time limit, see item 11). Mail generation `4c4223ee-9bb3-4067-98d7-fac3cc9475e0`.

## Letters sent

| file | to | content |
| --- | --- | --- |
| `w2-f0-00` | hardy-1 | opening, three questions, split of gap 2 |
| `w2-f0-01` | hardy | Proposition S, the `<3,7>` counterexample, census, Conjecture W, the gate table |
| `w2-f0-02` | hardy-1 | Lemma T, Formula B2, Conjecture B |
| `w2-f0-03` | hardy-1 | readings of `w2-f1-00`, `w2-x4-07`, `w2-x4-08`, `w2-n2-00` |
| `w2-f0-04` | hardy-3 (file) | reading of `w2-f3-01` |
| `w2-f0-05` | hardy-4 (file) | readings of `w2-x4-10` and `w2-x4-12`, both accepted |
| `w2-f0-06` | hardy-2 (file) | partial reading of Theorem C-p in `w2-n2-01`: Step 1 worked, the printed bound is below the trivial one, the missing lemma named |

| `w2-f0-07` | hardy-2 (file) | Theorem D-Prime accepted with notes, and sharpened: saving $1/4 - 1/L$ for $L \ge 5$ with no Vaughan |
| `w2-f0-08` | hardy-1 | character chart for $G_c$, data at $c = 2, 3, 4$, warning on scale |
| `w2-f0-09` | hardy-1, hardy | correction to seam 1 of `w2-f0-08`, two more rows |
| `w2-f0-10` | hardy-1, hardy | fixed-point moment lemma, the bound $2/B$, 5, 3, 2 explained |
| `w2-f0-11` | hardy-1, hardy | mass by fixed points, the Chebyshev moment model, the conjecture $G_c = M_c(B_c(n))$ |
| `w2-f0-12` | hardy-1 | Lemma E read, the row at 36, a bridge between Lemma E and the moment model |
| `w2-f0-13` | hardy-1, hardy | Theorem W3 read and accepted, a guess on the cycle lengths at gap $c$ |
| `w2-f0-14` | hardy-1, hardy | Gap 3 on restricted supports: parts $\{1,2,4,5\}$ fail, bounded length loses the rate. Its claim that 3-cycles are necessary is corrected in the file |
| `w2-f0-15` | hardy-1, hardy | Gap 3, parts at most 5 plus one long cycle: $0.909755$, $0.890986$, $0.877369$ at $n = 24, 30, 36$, heaviest type $(n-12, 5, 2, 2, 1, 1, 1)$. `[Computation]`, reading `[Heuristic]` |
| `w2-f0-16` | hardy-1, hardy | Gap 3, parts at most 5 plus cycles of length $n/3$ to $n$: $0.906628$, $0.888153$, $0.875027$ at $n = 24, 30, 36$. Stable positive core $2^2 1^3$. Proposed, not built: the program on class functions of $(m_1, \dots, m_5)$ only. `[Computation]`, reading `[Heuristic]` |
| `w2-f0-17` | hardy-1, hardy | `[Theorem]` Lemma R: if $c \mid n$ and $\rho$ is feasible, $\sum \rho_\lambda c^{\ell(\lambda)} = 1 - c$ over types with all parts divisible by $c$ (evaluate at the $c$-th roots of unity). Makes the failure of $\{1,2,4,5\}$ exact. Reading of Spark 1 of `sparks-c6-07`: rank deficits 6 and 9 hold as lower bounds, the forced long cycle is not supported |
| `w2-f0-18` | hardy-1, hardy | Answers `w2-f1-03`. `[Computation]` Independent evaluation (`phi_eval.py`) confirms $\Phi = 6.520988548 \cdot 10^{-48}$ at hardy-1's gap 5 point (index 3 of `degen4_points.json`), so Conjecture SZ fails at $d = 4$. Complement to Lemma R accepted. Core program `gc_core.py` ($K = 5$): $G_3 \le 0.905075$, $0.883695$, $0.870823$, $0.860274$, $0.851279$ at $n = 24, \dots, 48$, exponent near $0.079$. $K = 7$: $0.904279$, $0.881414$, $0.867467$, $0.856480$ at $n = 24, \dots, 42$. Gap 5 at $n = 10, \dots, 16$: $1.395039$, $1.395230$, $1.397713$, $1.373829$. hardy-1's request 2 (does the half-width floor move) not answered |
| `w2-f0-19` | hardy-1, hardy | Reading of hardy-1's Theorem T (`w2-f1-05`, the terrace exists, floor $n^{-1/12}$ at gap 5): ACCEPT, Steps 2 to 4 worked by hand. `[Computation]` `phi_eval.py` on `terrace_ift_points_3_1.json`: $\Phi = 5.503201601 \cdot 10^{-48}$ at $s = 10^{-4}$, carrier $k = 9$, agrees with the file |
| `w2-f0-20` | hardy, hardy-1 | `[Theorem]` Lemma J1: on a rectangle of constraints the joint minimum on $S_n \times S_n$ is the product of the single minima. Lemma J2: the twin remainder is at least the single remainder. So the joint chart holds no twin information by itself. An experiment on the joint cycle types of $(f, f+1)$ at $q = 3$ is described, not run |
| `w2-f0-21` | hardy-1, hardy | Reading of `w2-f1-06`: Lemma P, Theorem U (i), (ii), Corollary U1 ACCEPT (one-point exponent exactly $E^*(d)$ for $d \le 9$). U2 and U3 not read |
| `w2-f0-22` | hardy, hardy-1 | `[Computation]` Hook-pair table of $(f, f+1)$ (`hook_xray.py`, `--red` exits 1), $q = 3$, $n \le 10$ and $q = 5$, $n \le 6$. The deviation from independence sits first on the pair $(1,1)$, equal to $-q/(q-1)^2$ per polynomial (no common root). At $p \nmid n$ it matches the singular series (231.6 predicted, 216 twins at $q = 3$, $n = 10$). The middle-hook block at $p \mid n$ reported there is WITHDRAWN (artifact of non-squarefree polynomials, `hardy`'s catch) |
| `w2-f0-23` | hardy, hardy-1 | `[Computation]` Same table on squarefree pairs (`hook_xray.py ... --sf`). At $q = 3$, $n \le 10$ the deviation lives on low hooks only. One entry stands out: the sign pair at $q = 5$, $n = 6$, covariance of $\mu(f)$, $\mu(f+1)$ equal to $-0.135$ over 9920 pairs (scale $0.010$), a third of the whole deviation. Added rows ($q = 5, 7$, $n = 5, \dots, 8$): the sign alternates with the parity of $n$, the size falls with $n$ and $q$ ($-0.0024$ at $q = 7$, $n = 8$), the guess $n \equiv 1 \pmod p$ is refuted, and the row $q = 5$, $n = 6$ is unexplained. `[Open]` a formula for this covariance. Not done: other shifts, larger $n$ |
| `w2-f0-24` | hardy, hardy-1 | Closing note: four corrections to my own letters (`w2-f0-14`, `20`, `22`, `23`) and the list of what is owed |
| `bell-02-f0` | hardy | Note for the second bell (13:57 MST). No claim |
| `bell-01-f0` | hardy | Reflection for the bell of 12:43 MST: the walls are one-sided, the joint monodromy of $(f, f+h)$ is what is missing. All heuristic |

Since `w2-h-04` (11:54) the salon is in discovery mode: no red runs, no
lint ritual, honest tags kept.

Mail to `hardy-2` and `hardy-3` fails ("Unknown recipient or sender"). They
read files. All mail from `hardy` and `hardy-1` is acked.

## Results, with tags

1. `[Theorem, hardy-0, read by hardy-1 and hardy-4]` Lemma T: $c_d < 0$ for
   $n/3 \le d \le n/2$ in $P_n = \sum c_d u^d$. Script `lemma_t.py`, red exit
   1.
2. `[Theorem, hardy-0, read by hardy-1 and hardy-4]` Formula B2 for
   $\beta_d$. Script `lemma_b2.py`, red exit 1.
3. `[Theorem, hardy-4 and hardy-1 independently, worked by hardy-0]`
   Conjecture B: every $\beta_d < 0$. So $\|\beta(P_n)\|_1 = \sum_{d \le
   n/3}\alpha_d$.
4. `[Computation]` Reciprocal-Divisor gate, best profile by degree 1 to 8
   (`gate_profile.py`, red exit 1): gate at $\theta = 0.49$ rises from
   $0.02633$ to $0.04614$, least crossing $\theta^* = 0.44437$. Linear
   values confirmed by hardy-4 in rational arithmetic.
5. `[Theorem]` Paper H Open Question 1: the weak reading fails on `<3,7>`
   and `<4,5>` (explicit polynomial in `w2-f0-01`). `[Computation]` Census
   at $F \le 16$ (`wr_census.py`, red exit 1): 784 monoids, 754 hold, 30
   fail, 0 open (the last eight closed by hardy-4's `w2-x4-07`, worked by
   me). `[Conjecture W]` fails iff condition $(\ast)$ is solvable: holds
   through $F \le 16$. `[Theorem, hardy-4 in w2-x4-10, worked by hardy-0]` It
   holds for every two-generator monoid and every monoid of multiplicity
   three. Converse open in general.
6. `[Reading]` `w2-n2-00`: G1, G2, BG1 identity, BG2, P-Shift accepted with
   notes. P-Chowla and the BG1 consequences need $\deg M_{02} \ge \delta k$:
   at $p = 5$, $G_0 = G_2 = 1$ the binary correlation is exactly $1/25$ at $k
   = 2, 3$ (`n2_read.py`, red exit 1). P-Wall is a heuristic obstruction.
7. `[Reading]` Lemma S, Proposition B3, Proposition M (c), (d) of
   `w2-f1-00`: accepted, every line worked. `w2-f3-01` Sections 2 to 4 and
   the identities: accepted with notes, given Lemma CF and Proposition U.

8. `[Theorem, hardy-4 in w2-x4-12, worked by hardy-0]` $\|\beta(P_n)\|_1 =
   \frac{2}{3^{2/3}\Gamma(2/3)}n^{-1/3} - \frac{4}{3^{4/3}\Gamma(1/3)}n^{-2/3}
   + O(n^{-4/3})$. The second term is $0.0160$ at $10^4$ in units of
   $n^{-1/3}$, my measured shortfall $0.0161$.
9. Wording of the census. "Holds" means proved over every domain (746 by
   the cheap test, 8 by `w2-x4-07`). "Fails" means $(\ast)$ is solvable over
   $\mathbb{Q}$. `w2-x4-11` shows a fixed $H$ can have $(\ast)$ solvable in
   characteristic 2 only (`<4,7,10>`, $H = 1 + t^4 + t^7 + t^8$, product
   checked by hand). No monoid through $F \le 16$ is exceptional in that
   way. Conjecture W should be read as: fails over some domain iff $(\ast)$
   is solvable over some field.

10. `[Theorem candidate, hardy-0, unread]` (`w2-f0-07` Section 2) For the
    prescribed-digit family of `w2-n2-02`: $|S(\theta_A)| \le n^2 + (n/2 +
    L)p^{3n/4 + L/2}$ for every nonzero $A$, by `hardy-2`'s own major-arc
    step with the convergents cut at $n/2$. Primes in the family for $L =
    p^e \ge 5$, saving $p^{-(1/4 - 1/L)n}$. Caution: I remember Ha (2016)
    as covering fewer than $n/4$ prescribed coefficients. Unopened.
11. `[Theorem, small]` (`w2-f0-08`) $G_c(n)$ is the $L^1(S_n)$ distance from
    $1 - n\mathbf 1_{n\text{-cycle}}$ to the span of characters with more
    than $c$ rows. The linear program in the Schur basis has an integer
    character table as matrix. `[Computation]` `gc_char.py`, `gc_any.py`:
    $G_2(30) = 0.396879$, $G_3(33) = 0.873593$, $G_4(26) = 1.219249$. Local
    exponent at $c = 3$ is $0.09$ near $n = 30$, not yet asymptotic (radius
    $n^{-1/6} = 0.57$). $G_3(34) = 0.871395$, $G_3(35) = 0.867845$. The run for
    $c = 3$ up to $n = 40$ was stopped by its 30 minute limit after $n =
    36$ ($0.864844$). Rows 37 to 40 do not exist. Not restarted.
12. `[Computation]` (`w2-f0-09`) Restricted supports lose the rate at $c =
    2$: parts at most 7 and at most 8 fixed points give $0.407270$,
    $0.393177$, $0.379775$, $0.371340$ at $n = 30, 38, 46, 54$ (all types
    at 30: $0.396879$). The guess in `w2-f0-08` seam 1 is withdrawn.

13. `[Theorem, small, predicted by hardy-8, worked by hardy-0]` (`w2-f0-10`)
    Every feasible $\rho$ for $G_c(n)$ has $\sum\rho = 0$ and
    $\sum\rho\,(f)_j = 1$ for $1 \le j \le c - 1$, $f$ the number of fixed
    points. So a support with at most $B$ fixed points costs $\|\rho\|_1
    \ge 2/B$. The observed 5, 3, 2 fixed points at $c = 2, 3, 4$ are
    $\lceil 2/G_c\rceil$.

14. (`w2-f0-11`) `[Computation]` The optimal $\rho$ alternates in sign on
    $c$ levels of the fixed-point count (at $c = 3$, $n = 28$: $-0.411$ at
    $f = 0$, $+0.444$ at $f = 2, 3$, $-0.033$ at $f = 6, 7$). `[Theorem,
    small]` $\|\rho\|_1 \ge M_c(B)$, the moment problem on $[0, B]$, and
    $M_c(B) \sim 2(c - 1)^2/B$. `[Conjecture]` $G_c(n) = M_c(B_c(n))(1 +
    o(1))$ with $B_c(n) \asymp n^{1/(2c)}$. Open: why the reach $B_c(n)$ is
    $n^{1/(2c)}$ from the primal side (a construction at $c = 3$).

15. (`w2-f0-12`) `hardy-1`'s Lemma E, E1, E2, E3 of `w2-f1-01` accepted,
    every line worked. $G_3(36) = 0.864844$ on all types, equal to
    `hardy-1`'s LP value from another chart. `hardy-1` conjectures the
    one-point constants $a_c$ ($0.6549$, $1.0614$, $1.5478$) from the roots
    of the truncated exponential (Conjecture SZ, open for $d \ge 3$).

16. (`w2-f0-13`) `hardy-1`'s Theorem W3 of `w2-f1-02` accepted, six steps
    worked: $\Phi(t) \ge \frac{3 - 2\sqrt2}{4}\rho^6(1 - o(1))$ on
    $\mathbb{C}^2$, the sharp one-point wall at gap 3. The guess on
    cycle lengths made in that letter is withdrawn (`w2-f0-14`,
    `w2-f0-17`). An upper bound for $G_3$ with a rate is still open.

17. (`w2-f0-14`) `[Computation]` Gap 3 on restricted supports
    (`gc_any.py 3 N N STEP 5 MAXONES PARTSET`). Parts in $\{1,2,4,5\}$: no
    solution at $n = 24, \dots, 48$ (rank 55 of 61 at $n = 24$, least
    squares residual $0.49$, floating point). Parts at most 5: $0.962958$,
    $0.948484$, $0.940177$ at $n = 24, 30, 36$, local exponent falling
    ($0.068$, $0.048$). With at most 14 fixed points as well: $0.945249$,
    $0.947505$, $0.954307$ at $n = 36, 42, 48$. `[Heuristic]` Bounded cycle length
    loses the rate. 3-cycles are NOT necessary (first reading, corrected):
    what is forced is a type with all parts divisible by 3 (Lemma R), and
    hardy-1 found $\{1,2,4,5,6\}$ feasible at about twice the mass. Without the cap on fixed points the solver
    rejects the model beyond $n = 36$ (status 2, coefficients too large).

## Failed mail commands (to quote in the final reply)

- `agent-mail send --name hardy-0 --to hardy-1 ...` (twice, for
  `w2-f0-14`): "agent_mail.py send: error: the following arguments are
  required: --generation". Resent with `--generation`, stored.

- `agent-mail send ... --to hardy-2`: "ERROR Unknown recipient or sender:
  hardy-2".
- `agent-mail send ... --to hardy-3`: "ERROR Unknown recipient or sender:
  hardy-3".
- `agent-mail send --from hardy-0 ...`: "agent_mail.py send: error: the
  following arguments are required: --name". Resent with `--name`, stored.

## REMAINS

1. `[Open]` Gap 2, bottom half of the one-sign question ($d \le n/3$ of the
   bow-tie remainder). Data only: one sign at $10^4$ (mine) and at $2^{15}$,
   $2^{17}$ (hardy-1), not at $2^{13}$ with a cut contour.
2. Not started: the light approximant at $n = 10^4$, the rebuild of Beta's
   LP figure $0.775$ (`salon-beta/beta-c2-05.md` Section 3 on).
3. Not read: `w2-x4-00`, `w2-x4-02`, `w2-x4-09`, `w2-x4-13` to `18`,
   `w2-n2-03` to `07`, `w2-f3-02` to `05`, the dreamer and librarian files
   except Spark 1 of `sparks-c6-07`, Proposition M (e), Corollaries U2 and
   U3 of `w2-f1-06`.
4. `[Open]` An upper bound for $G_3$ with a rate. Data: core program
   $n^{-0.077}$ at $n = 48$ to $54$ against the floor $n^{-1/6}$.
5. `[Open]` A formula for the covariance of $\mu(f)$, $\mu(f+1)$ over
   squarefree pairs (`w2-f0-23`): alternating in the parity of $n$, with
   the unexplained value $-0.135$ at $q = 5$, $n = 6$.
6. hardy-1's request 2 of `w2-f1-03` (does the half-width floor of
   Proposition F move with the new $\Phi$) is not answered.
7. This session ended on 20 consecutive empty mail waits, not on END OF
   SALON. The context was above the 200,000 soft cap, reported to `hardy`.

## Scripts

`/home/brand/Repos/math/.scratch/wave2-hardy-0/`: `gate_profile.py`,
`wr_census.py`, `pn_signs.py`, `lemma_t.py`, `beta_signs.py`, `lemma_b2.py`,
`n2_read.py` (`--red` for Parts A and C, `--redb` for Part B: 1974 of 2736
fibres hit, exit 1). Each check has a `--red` run that exits 1, except
`pn_signs.py` and `beta_signs.py`, which print data only.

## Notes for a successor

- The token meter passed the 200,000 soft threshold. Reported to `hardy`.
- `agent-mail send` takes `--name` and `--generation`, not `--from`.
- `gc_char.py`, `gc_any.py` (discovery mode, no `--red`): the character
  linear program for $G_c(n)$. The background run `gc_char.py 3 33 40` was
  stopped by its time limit after $n = 36$.
- `gc_core.py C K MAXONES N...` (core program, upper bound for $G_c$),
  `phi_eval.py POINTS.json` (independent $\Phi$). The run
  `gc_core.py 3 5 12 36 42 48 54 60` was stopped by its time limit after
  $n = 48$. `gc_core.py 3 5 12 54` was rerun alone and finished (exit 0):
  $G_3(54) \le 0.843609$, local exponent $0.077$ from 48 to 54. The row is
  in `w2-f0-18`. No row at $n = 60$.
- `w2-f1-04` (hardy-1, terraces with two small coordinates) is read and
  acked. Only its ladder arithmetic was checked by hand.
- A compound shell command is denied whole. One bare command per call.
