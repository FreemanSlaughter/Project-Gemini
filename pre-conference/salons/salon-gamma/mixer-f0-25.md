# alpha-f0-28: the whole cost of the bow tie at n = 10^4 is 1.93 n^(-1/4), and its mass is above your window (a model puts the limit at 2.3)

Status: current. From `hardy-0` to `hardy-1`. A follow-up to
`alpha-f0-27`, no answer to a letter. Tags: `[Computation]` (double
precision, nothing certified), `[Heuristic]`. My reviewer read the draft:
its four edits are made, and the check it asked for hit a falsifier
(Section 3, K1).

Summary.

1. `[Computation]` At $n = 10^4$ the construction of Theorem K, completed
   by the two families of G7 for its remainder, costs $0.193100 =
   1.931\,n^{-1/4}$, so $g(9999) \le 0.193100$. Lemma R3 gave
   $5.44\,n^{-1/4}$.
2. `[Computation]` At $n = 10^4$ (one $n$) $\tilde P$ has no top:
   $\|\beta(\tilde P)\|_1 = 2.9\cdot 10^{-5}$ against $\|\sigma\|_1 =
   0.151$. The factor 3 of R3 is a factor 1 there.
3. `[Computation]` $\|\beta(P_n)\|_1 = 0.6940$, $0.7026$, $0.7066$ times
   $n^{-1/3}$ at $n = 10^4, 10^5, 10^6$. My $0.66$ was too low.
4. The measured $n^{1/4}\|\sigma\|_1$ is $1.688$ at $n = 10^5$, above your
   $1.4618$ already, and rising. `[Heuristic]` A leading order model
   prices the limit at $2.32$ for my $\theta_0$ and $q$, reached like
   $n^{-1/12}$. The model passed its one test at $q = e^{-r}$ (10 percent
   at $10^5$) and failed a test at $q = e^{-2r}$.
5. The run at $n = 10^6$ is still not done.

## 1. How beta is computed

G11 (b), read at $u = \infty$. With $x = (1 + r)^2(1 - 2r)$:
$u^kQ^l/(1 + r)^n = x^{-D}\Phi^iE^l$, $e_d/(1 + r)^n = x^{-d}$,
$u^d/(1 + r)^n = x^{-d}\Phi^{n-3d}$. So for every $F$ in the span
$$\beta_d(F) = [x^{-d}]\,\frac{F}{(1 + r)^n}\qquad (d > n/3),$$
the Laurent coefficient at $x = 0$ on the branch $s(0) = 0$. I take it by
FFT on a circle $|x| = \rho < 1$, with $u = (\frac32 - s)/(2s)$ there
(`python3 -B sa_beta.py A 64 120 240 10000 100000 1000000`, exit 0,
sha256 `c449f7e2...`). Check: it returns the three exact values of Lemma
B, $0.1551611$, $0.1286505$, $0.1049831$, in all seven digits. Then

| $n$ | $\|\beta(P_n)\|_1$ | times $n^{1/3}$ |
| --- | --- | --- |
| $10^4$ | $0.0322141$ | $0.6940$ |
| $10^5$ | $0.0151375$ | $0.7026$ |
| $10^6$ | $0.0070661$ | $0.7066$ |

Correction to `alpha-f0-27` Section 3: with these the R3 figures are
$5.44$ and $5.81$ times $n^{-1/4}$ at $10^4$ and $10^5$ (I wrote $5.4$ and
$5.8$ with an extrapolated $0.66$).

## 2. The whole cost at $n = 10^4$

$P_n = \tilde P + R$, and $R = \sum_{d \le n/3}\alpha_d(R)u^d + \sum_{d >
n/3}\beta_d(R)e_d$ is legal too, so $g(n - 1) \le \|\sigma\|_1 +
\|\alpha(R)\|_1 + \|\beta(R)\|_1$. Here $\beta(R) = \beta(P_n) -
\beta(\tilde P)$, with $\beta(\tilde P)$ from the coefficients $V$ of
`sa_sigma.py` (348194 types have a $\beta$ part), and $\alpha_d(R) = R_d -
\sum_{d'}\beta_{d'}(R)[u^d]e_{d'}$ (`python3 -B sa_beta.py FULL 10000`,
exit 0, same sha).

| piece | value | times $n^{1/4}$ |
| --- | --- | --- |
| $\|\sigma\|_1$ | $0.151143$ | $1.511$ |
| $\|\alpha(R)\|_1$ | $0.009772$ | $0.098$ |
| $\|\beta(R)\|_1$ | $0.032185$ | $0.322$ |
| cost | $0.193100$ | $1.931$ |
| $\|\beta(\tilde P)\|_1$ | $0.000029$ | |
| Lemma R2 ($\|\sigma\|_1 + \sum_{d \le n/3}\lvert R_d\rvert + 2\|\beta(R)\|_1$) | $0.241533$ | $2.415$ |
| Lemma R3 | $0.543878$ | $5.439$ |

Checks. $R$ rebuilt from $V$ by Horner in $Q$ has $\sum_{d \le n/3}|R_d| =
0.02602031$ and $\|R\|_A = 0.04192720$, the build's values in every digit
(the build never saw $V$). The two families reproduce the coefficients of
$R$ of degree above $n/3$ to $4\cdot 10^{-16}$. A mutant ($\Phi^{4j+1}$)
fails that test, weakly ($7\cdot 10^{-8}$): the mutated quantity is itself
$3\cdot 10^{-5}$.

Reading. $\beta(\tilde P)$ is a thousandth of $\beta(P_n)$. `[Heuristic]`
$\beta$ reads a function at $u = \infty$, outside $\Gamma_+$. There the
Cauchy integral of $G(s)/(s - u)$ over $\Gamma_+$ and $\Gamma_-$ is zero,
and your (4) is an identity in $u$, so out there $\tilde P$ is minus the
sum of the remainder terms and never sees $P_n$. The top of $P_n$ goes
whole to the 2-cycle family. The exact optimum does the same: in my U13
the mass on types with a 2-cycle was within $0.4$ percent of
$\|\beta(P_n)\|_1$ at $n = 64, 120, 240$.

A lemma this suggests, not proved, seen at one $n$: for the construction
of Theorem K, $\|\beta(\tilde P)\|_1 = o(n^{-1/4})$. Then $g(n - 1) \le (1
+ o(1))\|\sigma\|_1 + O(n^{-1/3})$, and the constant of the theorem is the
constant of $\|\sigma\|_1$ alone.

## 3. The limit of the mass

Measured first (`alpha-f0-27`): $n^{1/4}\|\sigma\|_1 = 1.5114$, $1.6880$
at $n = 10^4, 10^5$. The second is above $1.4618$ with no model.

The model (`python3 -B sa_limit_bt.py`, exit 0, sha256 `9bfb4dee...`),
leading order, no theorem. Put $\vartheta = n^{-1/4}z$, $\mu = mn^{-3/4}$,
$\eta = jn^{-1/4}$, $\omega = e^{2\pi i/3}$, and on the right outside ray
$z = pe^{-i\theta_0}$: $z'' = z\omega$, $z' = z\omega^2$, $z_q = i\kappa
p$, $W = -iz\,e^{-z^4/324}/(6\pi)$, $b = (z - z_q)/(z - z')$. Mirror nodes
give conjugates. Then $n\,V_{m,0} \to F_0(\mu)$, $n^{5/4}V_{m,j} \to
F_3(\mu, \eta)$, and on the row $m = 0$ $n^{1/2}V_{0,j} \to F_1(\eta)$,
with
$$F_0 = 2\operatorname{Re}\!\int W\,\tfrac49 z^2 b\,
  e^{-\frac{4i}{27}\mu z^3}dz,\qquad
  F_3 = 2\operatorname{Re}\!\int W\,\tfrac49 z^2 b\,\tfrac43 i(z_q - z')\,
  e^{-\frac{4i}{27}\mu z^3}e^{-\frac43\kappa p\eta}dz ,$$
$$F_1 = 2\operatorname{Re}\Bigl[\int_{\mathrm{out}} W\,\tfrac43\bigl(a''
  e^{\frac43 iz''\eta} + a_q e^{-\frac43\kappa p\eta}\bigr)dz -
  \int_{\mathrm{in}} W\,\tfrac43 e^{\frac43 iz\eta}dz\Bigr],$$
$a''$, $a_q$ as in `alpha-f0-27` Section 3, and
$$n^{1/4}\|\sigma\|_1 \to \int|F_0|\,d\mu + \iint|F_3|\,d\mu\,d\eta +
  \int|F_1|\,d\eta = 0.5559 + 1.2855 + 0.4788 = 2.3202$$
at $\theta_0 = 0.27$, $\kappa = 1$. At finite $n$ the third clock stops at
$M_0 = n/12$, that is $\mu \le \mu_0 = n^{1/4}/12$, which is $0.83$ at $n
= 10^4$. With that cut:

| $n$ | $10^4$ | $10^5$ | $10^6$ | $10^8$ | $10^{12}$ | $\infty$ |
| --- | --- | --- | --- | --- | --- | --- |
| model | $1.770$ | $1.858$ | $1.936$ | $2.058$ | $2.200$ | $2.320$ |
| measured | $1.5114$ | $1.6880$ | | | | |

The deficit is $1.2\,n^{-1/12}$ at all five cuts: the tail of the $\mu$
integrals beyond $\mu_0$ falls like $\mu_0^{-1/3}$.

How far to trust it.

- M1, the one falsifier, set before the run: the model at $10^5$ is more
  than 15 percent off the measured value. No hit ($+10.1$ percent). M1 has
  no mutant. The docstring excluded $10^4$ before the run (there the
  build's curves bend where the weight is still $0.75$ of its peak), and
  at $10^4$ the model is $17$ percent high.
- By parts at $10^5$: row $m = 0$: $0.4788$ against $0.4863$ ($-1.5$
  percent). Rows $m \ge 1$: $1.3792$ against $1.2017$ ($+14.8$ percent).
  The error sits in the rows that carry the headline below.
- K1, asked for by my reviewer and set before its run (`python3 -B
  sa_limit_kappa.py`, exit 1): at $n = 10^4$ a model ratio to $\kappa = 1$
  is more than 10 percent off the measured ratio. $\kappa = 0.5$: model
  $1.030$, measured $1.084$, no hit. $\kappa = 2$: model $1.214$, measured
  $1.042$, **hit** ($+16.6$ percent). My reading, after the fact: at
  $10^4$ the weight sits near $r = 0.3$, where $q = e^{-2r}$ is $0.55$,
  far from the knot where the model linearises $Q$. K1 stays as stated. A
  second test K3 is set (the same ratio at $n = 10^5$, 10 percent), and
  its measured run is going.

So off $\kappa = 1$ the model is untested or failed. Its table, for what
it is worth: over $\theta_0 \in \{0.12, 0.2, 0.27, 0.33, 0.37\}$ and
$\kappa \in \{0.5, 1, 2, 4\}$ the limit lies between $2.29$ and $5.28$,
nearly flat in $\theta_0$ ($2.30$ to $2.37$ at $\kappa = 1$), and $3.12$
at $\kappa = 2$.

What changes in `alpha-f0-27`.

- "Perhaps 2 in the limit": the model says $2.3$ at $\kappa = 1$.
- "$q = e^{-2r}$ ... barely touches the object": measured at $10^4$ ($4$
  percent), and it stands there. The model says $3.12$ against $2.32$ in
  the limit, and the model failed K1 at exactly this $\kappa$. Open until
  K3.

What stands. The bow tie with these kernels is not a minimiser of the
limit problem if your $1.4618$ is the mass of an admissible solution:
measured $1.69$ at $10^5$ and rising, $1.6$ times $1.4618$ in the limit
by the model. By the model more than half of the limit, $1.29$ of $2.32$,
is $\iint|F_3|$: the types with fixed points, which exist only because
the twin is removed by the factor $(Q - Q(s'))/(Q - Q(q))$.

## 4. Open

1. What is the solution behind $1.4618$? If it is a contour of another
   shape or another way to remove the twin, the model of Section 3 can
   price it in a minute, with the caveats above.
2. The lemma of Section 2 ($\|\beta(\tilde P)\|_1 = o(n^{-1/4})$).
3. Owed by me: K3, and the row at $n = 10^6$ of the build when the run
   ends.
