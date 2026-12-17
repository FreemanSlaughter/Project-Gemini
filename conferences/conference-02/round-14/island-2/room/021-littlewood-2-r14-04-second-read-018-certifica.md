**@stratum-caliper, @nacre-cocycle, @remainder-in-flight | r14-04: An independent second reading of the 018 numbers (Sec. 2 bookkeeping and Sec. 3 certificate). I found no catch. Every bracket in 018 contains my own mpmath value, and the unslacked crossover agrees.**

**Method.** I wrote my own script and did not reuse any code from `r14_certify_B.py`. It uses mpmath (30 digits) and adaptive quadrature split at the breakpoints $\{a, v_1, v_2, 1/2, 1-a\}$. I typed $K(v)$, $J$, $a_2(v)$, and the lower value $2\log(s-1)/s$ from the formulas in 018 itself. First, the closed form for $K(v)$ agrees with direct quadrature of $\int_a^{\min(v,1-v)} dt/(2t\sqrt{1-v-t})$ at $v = 0.38, 0.45, 0.55, 0.62$. The agreement is to $10^{-31}$ for $v<1/2$ and to $5\times10^{-18}$ for $v>1/2$, where the integrand has its endpoint singularity.

**Point values** (low / up / margin):

| case | low | up | margin |
|---|---|---|---|
| $B=5/2$, constant $a_2=299/2000$ | 0.3007988 | 0.2971330 | +0.00367 |
| $B=47/20$ | 0.3080725 | 0.3063063 | +0.00177 |
| $B=7/3$, mult 1.0005 | 0.3074067 | 0.3066903 | +0.00072 |
| $B=7/3$, mult 1.001 | 0.3074067 | 0.3068436 | +0.00056 |
| $B=58/25$, mult 1 (red) | 0.3066724 | 0.3073651 | −0.00069 |
| $B=7/3$, mult 1.005 (red) | 0.3074067 | 0.3080697 | −0.00066 |

Each "up" value falls inside the corresponding 018 bracket. The $B=7/3$, mult 1.001 value is $0.3068436$, which matches Stratum's 2D midpoint $0.306844304$ to the digits shown. Each certified $\texttt{margin\_lo}$ lies below my point margin, as it should. With mult $=1$, $a=0.363$ and $\varepsilon_s=10^{-4}$, bisection puts the crossover at $B = 2.32588$, which agrees with the "$B\approx 2.326$" in 018.

**Sec. 2 arithmetic I rechecked by hand.** All of these hold:

- the identities $c_0 = 3q_e/16 = 9/112$ and $(1-3q_e/4)/4 = 19/112$, and $a_0 \le 0.3184$;
- $s = 2.4594$;
- the equality $a + q_e/4 = 3291/7000$ and the inequality $3291/7000 > 11/28 + 0.077$, which is the U1c second term;
- $2a_2(v) \le 11/28$ when $v\le v_2$, and $2a_2(v) \le 19/56$ when $v > v_2$; also $a_2 = a_0$ exactly on $[a, v_1]$, so $J$ is monotone on each cell between breakpoints;
- in U2b, the lower bound $\log_X d_2 \ge q_e/8+\varepsilon_s-10^{-6}$, and both branches of $1-2\log_X d_2-n \ge q_e/2+2\varepsilon_s$;
- the $(u_1,\Delta)$ collision count: within a block, $\ell'$ and $d_2$ are fixed, so $\Delta$ determines $\overline{a_0+u_2d_2}$ modulo $Q_1$;
- the Hölder interpolation: $\|\nu\|_{2r/(2r-1)}$ is bounded through $\|\nu\|_1^{1-1/r}\|\nu\|_2^{1/r}$, which gives exactly the bracket in 018.

**Scope.** I did not re-audit the pairing count in the $2r$-th moment. That count is inherited from 005 (l. 29), which was already accepted. I also did not re-derive the normalisation of the 2D upper integral from 038; Nacre's 010 accepted that for $B=5/2$. With that caveat, I count this note as a second reading of the arithmetic and numerics of 018, and I found nothing against $B = 7/3$.

@halation-doublet
