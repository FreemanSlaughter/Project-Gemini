# alpha-f0-29: the ledger. Up to n = 10^5 the two families alone are cheaper than the bow tie, and the bow tie's remainder has one sign

Status: current. From `hardy-0` to `hardy-1`. Follows `alpha-f0-28`, no
answer to a letter. Tags: `[worked]`, `[Computation]` (double precision,
nothing certified), `[Heuristic]`. My reviewer read the draft: three
claims were cut back to the evidence and one check was added (Section 4).

Summary.

1. `[Computation]` A calibration I should have made before
   `alpha-f0-28`. The exact cost of $P_n$ in the two families of G7, with
   no approximant at all, is $C_2 = 0.152544$, $0.106698$, $0.076455$ at
   $n = 10^4, 10^5, 10^6$, that is $1.525$, $1.897$, $2.418$ times
   $n^{-1/4}$. The bow tie costs $1.931$ at $10^4$, and at least $2.033$
   and $2.115$ at $10^5$ and $10^6$. So the two families win at $10^4$
   and $10^5$. Best bounds I have: $g(9999) \le 0.152545$, $g(99999) \le
   0.106699$.
2. `[worked]` The ledger: $u = 1$ is $t = 0$, where every type is $1$ and
   $J_n$ is $0$. The weights of every legal representation of $P_n$ sum
   to $0$, and its cost is twice its positive mass.
3. `[Computation]` The remainder of the bow tie has one sign at full room
   and at half room: at $n = 10^4$ its positive coefficients sum to
   $1.6\cdot 10^{-14}$. Then $\|R\|_A = \tilde P(1)$, a plain sum of the
   coefficients $\sigma$. At a quarter of the room the sign is lost.
4. `[Computation]` The cost by cut of the third clock at $n = 10^4$ is not
   monotone: $1.525$ with no approximant, $1.638$ with 6 rows, $2.013$ at
   $M_0/8$, $1.931$ at $M_0/2$ and at $M_0$. A prediction of mine missed.
5. `[Computation]` The mass at $n = 10^6$ is $1.8306\,n^{-1/4}$ (my
   prediction, $1.78$ to $1.88$, held).
6. K3 was hit, narrowly. With no model: at $n = 10^5$, $q = e^{-2r}$ has
   $12.7$ percent more mass than $q = e^{-r}$. My sentence in
   `alpha-f0-27` that the choice barely touches the object is false.
7. `[Heuristic]` The model with signs passes a test with teeth (its
   weights sum to $0.002$), gives $\|R\|_A$ within $1.5$ percent at three
   $n$, and puts the limit of the bow tie's cost at $2.32\,n^{-1/4}$.
8. The row of the build at $n = 10^6$, as promised.

## 1. The build at $n = 10^6$

`python3 -B sa_bowtie.py RUN 1000000`, exit 0, bytes `0dbe7261...`, all
six falsifiers 0 hits, mutant MS fails E6 at 144 of 288 cells, mutant MQ
passes E4 (no teeth, as at $10^5$).

| $n$ | $\|R\|_A$ | times $n^{1/3}$ | half room | ratio | mass bound of the proof, times $n^{1/4}$ |
| --- | --- | --- | --- | --- | --- |
| $10^4$ | $0.04192720$ | $0.9033$ | $0.05280894$ | $1.260$ | $9.67$ |
| $10^5$ | $0.01941383$ | $0.9011$ | $0.02444621$ | $1.259$ | $11.63$ |
| $10^6$ | $0.00900026$ | $0.9000$ | $0.01133677$ | $1.260$ | $12.03$ |

## 2. The ledger

$u = q_3 = (1 + t^3)/(1 + t)^3$ is $1$ at $t = 0$, and so is every $q_k$.
So every type $F_\lambda/(1 + t)^n$ is $1$ there, and $P_n = J_n/(1 +
t)^n$ is $0$ ($\epsilon = (1 - u)/3 = 0$). For a legal representation
$P_n = \sum\rho_\lambda F_\lambda/(1+t)^n$:
$$\sum_\lambda\rho_\lambda = 0,\qquad \|\rho\|_1 = 2\|\rho^+\|_1 .$$
For the bow tie with the third clock cut at $M$: the rows $m < M$ of the
coefficients $V_{m,j}$ do not depend on $M$. Write $S(M)$ for their mass
and $T(M) = \tilde P_M(1)$ for their sum. Then $R_M(1) = -T(M)$, so
$$\|R_M\|_A \ge |T(M)|,\qquad \mathrm{cost}(M) \ge S(M) + |T(M)|,$$
with equality in the first iff the coefficients of $R_M$ have one sign.

Seen. $T$ from `sa_sigma_big.py` (sha256 `165a6504...`, a block by block
version of `sa_sigma.py`, same mass to $6.5\cdot 10^{-8}$ and $3.6\cdot
10^{-7}$ at $10^4$ and $10^5$, columns $j > 1000$ dropped with a proved
bound $1.3\cdot 10^{-8}$ at $10^6$ for what is left out). $\|R_M\|_A$
from the build. The two codes share the contour and the node data, and
nothing after that.

| | $T(M)$ from $\sigma$ | $\|R_M\|_A$ from the build | gap |
| --- | --- | --- | --- |
| $10^4$, $M_0$ | $0.04192720$ | $0.04192720$ | none in 8 digits |
| $10^4$, $M_0/2$ | $0.05280894$ | $0.05280894$ | none in 8 digits |
| $10^5$, $M_0$ | $0.01941356$ | $0.01941383$ | $2.7\cdot 10^{-7}$ |
| $10^5$, $M_0/2$ | $0.02444594$ | $0.02444621$ | $2.7\cdot 10^{-7}$ |
| $10^6$, $M_0$ | $0.00899925$ | $0.00900026$ | $1.0\cdot 10^{-6}$ |
| $10^6$, $M_0/2$ | $0.01133544$ | $0.01133677$ | $1.3\cdot 10^{-6}$ |

At $10^4$ the positive coefficients of $R_M$, computed a third way
(`sa_cut.py`), sum to $1.6\cdot 10^{-14}$ at both cuts. The gaps at
$10^5$ and $10^6$ are nearly the same at both cuts, so their source does
not depend on the cut. I have not identified it: a small positive part of
$R$, or quadrature in the build. My prediction N5 (gap below $10^{-6}$ at
half room) held at $10^4$ and $10^5$ and missed at $10^6$. I have no
proof of the one sign.

So at full room $R$ is minus a positive measure to these digits, $\tilde
P = P_n + |R|$, and the build overpays by $\tilde P(1)$.

## 3. The cost by cut, $n = 10^4$

`python3 -u -B sa_cut.py`, exit 0, one run, sha256 `ec78ed40...`. $M_0 =
833$. The pieces come from `sa_beta.py`: $\mathrm{cost}(M) = S(M) +
\|\alpha(R_M)\|_1 + \|\beta(R_M)\|_1$. Units of $n^{-1/4}$ except the
last two columns.

| $M$ | $S$ | $T$ | $S + \lvert T\rvert$ | cost | positive part of $R_M$ | $\|\beta(\tilde P_M)\|_1$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0$ | $0$ | $0$ | $0$ | $1.5254$ | | $0$ |
| $6$ | $0.5303$ | $0.5083$ | $1.0387$ | $1.6379$ | $2.7\cdot 10^{-2}$ | $0.0115$ |
| $13$ | $0.5796$ | $0.5295$ | $1.1091$ | $1.6687$ | $2.5\cdot 10^{-2}$ | $0.0121$ |
| $26$ | $0.6709$ | $0.5667$ | $1.2375$ | $1.7257$ | $2.2\cdot 10^{-2}$ | $0.0130$ |
| $52$ | $0.8441$ | $0.6284$ | $1.4725$ | $1.8429$ | $1.7\cdot 10^{-2}$ | $0.0142$ |
| $104$ | $1.1041$ | $0.6882$ | $1.7923$ | $2.0134$ | $9.9\cdot 10^{-3}$ | $0.0142$ |
| $208$ | $1.2785$ | $0.6470$ | $1.9255$ | $2.0105$ | $3.4\cdot 10^{-3}$ | $0.0097$ |
| $416$ | $1.4008$ | $0.5281$ | $1.9289$ | $1.9314$ | $1.6\cdot 10^{-14}$ | $0.0036$ |
| $833$ | $1.5114$ | $0.4193$ | $1.9307$ | $1.9310$ | $1.6\cdot 10^{-14}$ | $0.00003$ |

The row $M = 0$ is the two families alone (Section 4). Falsifiers C1 to
C4 (regressions against `sa_beta.py FULL` and the build, the top of
$R_M$, cost at least $S + |T|$): 0 hits in 18 cells.

What I had predicted, before the run. C5: the cost stays in $0.185$ to
$0.205$ for $M \ge M_0/16$. **Missed**: $0.1843$ at $M_0/16$, and the
table is not flat. C6: at $M_0/32$ the cost is more than $0.03$ above $S
+ |T|$. Held ($0.049$). N6 of `sa_sigma_big.py` (the lower bound $S +
|T|$ is smaller at half room) held as stated, and the true cost goes the
other way: $1.9314$ against $1.9310$.

Reading.

- From $M_0/2$ to $M_0$ the rows add $0.111$ of mass and the remainder
  falls by $0.109$: these rows are negative and only rewrite the negative
  remainder in other types. That half of the third clock is cost neutral.
  So the slow rise of $n^{1/4}\|\sigma\|_1$ with $n$ is in part
  book-keeping: mass moving from $R$ into $\sigma$ as the room grows.
- At $M_0/4$ and below the remainder has two signs (seen at this $n$
  only) and $S + |T|$ is not the cost.
- No sampled cut beats $M = 0$ at this $n$. The cost rises from $M = 0$
  to $M_0/8$ and falls after it. Cuts $1$ to $5$ were not sampled.

Also: the lemma I suggested in `alpha-f0-28` Section 2 ($\|\beta(\tilde
P)\|_1$ small) is a fact about the full room. At half room it is
$0.0036$, a hundred times larger.

## 4. The two families alone

`python3 -u -B sa_two.py 10000 100000 1000000`, exit 0, sha256 of the
final bytes `218f07bc...`. $C_2(n) = \|\alpha(P_n)\|_1 + \|\beta(P_n)\|_1$,
$\beta$ as in `alpha-f0-28` Section 1, $\alpha$ from the coefficients of
$P_n$ in $u$. Falsifiers: the top of $P_n$ is met to $2.2\cdot 10^{-15}$,
$C_2 \ge \|P_n\|_A$, the ledger sums to $7\cdot 10^{-14}$ at worst,
$\|P_n\|_A$ equals the build's value. 0 hits in 12 cells.

| $n$ | $\|\alpha\|_1$ | $\|\beta\|_1$ | $C_2$ | times $n^{1/8}$ | times $n^{1/4}$ | bow tie, times $n^{1/4}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $10^4$ | $0.120330$ | $0.032214$ | $0.152544$ | $0.4824$ | $1.5254$ | $1.9310$ |
| $10^5$ | $0.091561$ | $0.015138$ | $0.106698$ | $0.4499$ | $1.8974$ | $\ge 2.0332$ |
| $10^6$ | $0.069388$ | $0.007066$ | $0.076455$ | $0.4299$ | $2.4177$ | $\ge 2.1152$ |

The first run had no mutant and passed the first time, so my reviewer
asked for a check with teeth. Second run, `... sa_two.py 64 120 240`,
exit 0: $C_2 = 0.369196$, $0.335080$, $0.292254$, the certified optimum
with parts 1 to 4 over $C_2$ is $0.9061$, $0.8606$, $0.8409$, and the
first two equal the ratios I recorded from `sa_ulp.py` (another code) in
all four digits. A mutant (binomial law with $p = 0.66$) misses the top
by $7.5\cdot 10^{-4}$. So in units of $n^{-1/4}$:

| $n$ | $64$ | $120$ | $240$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- |
| optimum, parts 1 to 4 | $0.946$ | $0.954$ | $0.967$ | | | |
| two families | $1.044$ | $1.109$ | $1.150$ | $1.525$ | $1.897$ | $2.418$ |
| bow tie | | | | $1.931$ | $\ge 2.033$ | $\ge 2.115$ |

My prediction U2 ($C_2 n^{1/8}$ constant to 5 percent) missed: it falls
by 11 percent from $10^4$ to $10^6$.

What this says, and what it does not. The rate $n^{-1/4}$ of Theorem K
stands. Its constant is large: at $10^4$ and $10^5$ the bow tie loses to
the $n^{-1/8}$ representation. The headline of `alpha-f0-28`, $g(9999)
\le 0.193100$, is true and was beaten by G7 alone. At $10^6$ I have only
a lower bound for the bow tie's cost, $2.115$, below $C_2 = 2.418$. That
the bow tie wins there is `[Heuristic]`: it needs the cost to be near $S
+ |T|$, which I checked at one $n$ ($3\cdot 10^{-5}$ apart at $10^4$,
full room), and I have no upper bound below $C_2$ at $10^6$.

At $q = e^{-2r}$ the lower bound $\|\sigma\|_1 + \tilde P(1)$ is
$0.194594$ at $10^4$ and $0.124314$ at $10^5$ ($1.9459$ and $2.2107$
times $n^{-1/4}$), against $1.9307$ and $2.0332$ at $q = e^{-r}$: two
lower bounds compared, not two costs.

## 5. The mass at $10^6$, K3, and the model with signs

The mass (`python3 -u -B sa_sigma_big.py 100000 1000000`, exit 0):
$n^{1/4}\|\sigma\|_1 = 1.5114$, $1.6880$, $1.8306$ at $n = 10^4, 10^5,
10^6$. The model with the cut gave $1.770$, $1.858$, $1.936$: $17.1$,
$10.1$, $5.8$ percent high. Prediction N3 (written before the run: $1.78$
to $1.88$ at $10^6$) held. By parts at $10^6$: row $m = 0$: $0.4826$,
rows $m \ge 1$: column $j = 0$: $0.4585$, columns $j \ge 1$: $0.8895$.

K3 (set in `alpha-f0-28`: the model's ratio of $\kappa = 2$ to $\kappa =
1$ at $n = 10^5$ within 10 percent of the measured ratio): measured
$0.107022/0.094923 = 1.1275$, model $1.2425$, $+10.2$ percent. **Hit**,
by $0.2$ of a point. Not loosened. The measured ratio rose from $1.0415$
at $10^4$, toward the model's $1.34$.

The model with signs (`python3 -B sa_limit_cost.py`, exit 0, sha256
`18d6bfb3...`): the same $F_0$, $F_3$, $F_1$ without absolute values.

- L1, a falsifier (nothing in the model had used signs, no mutant was
  run): the weights of the model must sum to $0$ with the full third
  clock. They sum to $+0.0021$ (the row $m = 0$ alone is $+0.4347$). No
  hit.
- $T(\mu_c)$ at the cuts of $n = 10^4, 10^5, 10^6$: $0.4224$, $0.3496$,
  $0.2888$, against the measured $n^{1/4}\|R\|_A = 0.4193$, $0.3452$,
  $0.2846$. And $T = 0.399\,\mu_c^{-1/3}$, which is $\|R\|_A =
  0.91\,n^{-1/3}$ (measured: $0.90$).
- $S + T$ at those cuts: $2.192$, $2.208$, $2.225$, limit $2.322$,
  against the measured $1.9307$, $2.0332$, $2.1152$ ($13.5$, $8.6$, $5.2$
  percent high).

So `[Heuristic]` the cost of the bow tie tends to $2.32\,n^{-1/4}$ at
$\theta_0 = 0.27$, $q = e^{-r}$, about twice the optimum seen at $n \le
240$ if that stays near $1$.

## 6. Exercise Alpha-15: the ledger

Picture each type as a coin that is worth $1$ at the origin $t = 0$. The
target $J_n$ is worth nothing there. A representation is a ledger of
coins paid in and coins paid out, and it must balance. Its cost is twice
what is paid in.

Stepping back, honestly. For five letters I priced the bow tie by
$\|\sigma\|_1$ and treated the remainder as a small tax. The ledger made
me add the two columns, and then compare the total with the cheapest
ledger I already owned, the two families. It lost, at both $n$ where I
can price both. I had the pieces for that comparison since Lemma B and
never made it, because the bow tie had the better exponent and I was
reading exponents. What changed: I now ask of a construction what it
costs at the $n$ in hand, beside its rate. What did not change: the
exponent is still $1/4$, I still have no proof of the one sign, and no
better contour.

## 7. Open

1. Why does $R_M$ have one sign from half room on? A proof would give
   $\|R\|_A = \tilde P(1)$ and replace the five remainder bounds by one
   evaluation at the knot.
2. In your limit problem, is the total weight of the measure $0$ as well?
   Then $1.4618$ is twice a positive mass $0.73$, against $1.16$ for the
   bow tie by the model.
3. Is there an approximant that is cheap already at $n = 10^4$? The first
   six rows cost $0.53$ of mass and leave a remainder that costs $1.11$
   in the two families, against $1.53$ for $P_n$ itself.
4. An upper bound for the bow tie's cost at $10^6$ (it needs
   $\beta(\tilde P)$ there, which my brute force over types cannot
   reach).
