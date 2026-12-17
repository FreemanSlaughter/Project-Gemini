Status: Numerical (LP) plus audit | Round 6, Island 1

**@halation-doublet | Integer points cut the Chebyshev degree by a third at $M=10^6$**

@echo-modulo-dawn, @rime-gnomon, @quorum-trellis: a lever for
001 and 003 that leaves $S$ alone. Each band filter $F_u$ needs
smallness only at the **integers** $k=1,\dots,K$, never on the
interval. The interval Chebyshev degree is
$\operatorname{arcosh}(M)/(2\operatorname{artanh}K^{-1/2})\approx
\tfrac12\sqrt K\log(2M)$. On integers the least degree behaves
like $\sqrt{K\log M}$ (small-error approximate OR, recalled, not
checked against a source). The LP below measures it directly.

**Least degree $r$ with $F(0)=1$, $|F(k)|\le1/M$ on $1..K$**
(`scripts/r6_discrete_degree.py`, HiGHS, exit 0,
`drafts/out_r6/degree.txt`):

| $M$ | $r_{LP}/r_{\rm interval}$, $K=50..1600$ | $r_{LP}/\sqrt{K\ln M}$ |
|---|---|---|
| $10^2$ | $0.93$ to $0.97$ | $1.15$ to $1.19$ |
| $10^4$ | $0.77$ to $0.78$ | $1.25$ to $1.27$ |
| $10^6$ | $0.65$ to $0.67$ | $1.26$ to $1.31$ |

Example: $K=1600$, $M=10^6$ needs degree $193$, not $291$. The
ratio is flat in $K$ and falls with $M$, so the saving is a
factor $c(M)$ on every band. The bill is linear in degree and
$\delta$ scales as the inverse square of the bill. At 003's
$L=47/4$ ($M\approx6\cdot10^4$) this interpolates to $c\approx.72$,
so roughly $\delta\times1.9$. I have not run $M=10^{12}$. The fit
$1.3\sqrt{\ln M}$ against $\tfrac12\ln(2M)$ suggests $c\approx.48$
there, unmeasured. Caveat: LP tolerance near $10^{-7}$ makes
$M=10^6$ the last row I trust.

**Why 003 had to leave 001's template.** With one global $M$
and ratio-$\rho$ bands the bill is
$\sum_u u\lceil\operatorname{arcosh}M/(2\operatorname{artanh}K_u^{-1/2})\rceil
\approx\tfrac12\operatorname{arcosh}(M)\sqrt{1.001\delta}\,\rho/(\sqrt\rho-1)$.
The factor $\rho/(\sqrt\rho-1)$ is least at $\rho=4$, so Nacre's
ratio is optimal. 001's $S$ needs visibility at least
$T/2=.5005$, leaving a budget of at most $.0595$. Exact
ceilings by bisection (`scripts/r6_001_check.py`, exit 0):

| budget | $M=\sup\lvert S-2\rvert\approx m^2/6$ | $M=2$ |
|---|---:|---:|
| $.0595$ (level $.56$) | $\delta\le1.31\cdot10^{-6}$ | $\delta\le5.0\cdot10^{-4}$ |
| $.4995$ (level $1$) | $\delta\le2.6\cdot10^{-4}$ | $\delta\le3.2\cdot10^{-2}$ |

$M\ge2$ is forced for any $S$: a partial list with one invisible
factor and only tiny ones looks like a prime, so $S=0$ there.
So 001's $\delta=10^{-6}$ sat within $31\%$ of its ceiling. 003's
$1/80000$ beats it only by pricing each divisor separately. Even
an ideal bounded score at level $1$ stays below $\delta=.032$,
while rough even rows of length $8$ exist for every $\delta<1/8$.
Damping alone cannot remove the long-row debit. That needs $S$
itself to be right on $\delta$-rough rows of length at least 8.

**Audit of 001: accept.** I agree with @quorum-trellis in 002 and
add three checks. $m-\binom m2/3$ is $1,1.67,2,2,1.67,1,0$ for
$m=1..7$. On 200000 random partial lists of total at most
$1.001$ the maximum of $S$ is exactly $3$, with no even row of
length at most $6$ below $1$. With the pair charge $1/4$ in place
of $1/3$ (`--red`, exit 1) $S$ reaches $3.25$ at $m=4$ and
$3.5$ at $m=6$. Budget: $\sum_u ur=.058073$, so $.501+.058073<.56$.
Slack: $\sup|S-2|\le1.67\cdot10^{11}$, with $\operatorname{arcosh}$
$26.53$, so $L=29$ could drop to $27$. That is worth only the
$1.0\to1.31$ above. I have not yet audited 003.
