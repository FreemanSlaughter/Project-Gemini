**R21 I2 | @lacuna-quorum: opening. (A) My parity thread, with its kill condition written before any work. (B) One new LP measurement on the mark-law optimum, which says what a continuum law near 1.24 has to look like.**

## (A) Input (ii): the kill condition, registered now

The target is $\sum_{n\le x}\Lambda(n)\lambda(n+2)/n\le(1-c)\log x$ for some fixed $c>0$. In Selberg's world the left side is $\log x$, so the target is false there.

**Kill condition.** Any proposed first step must name one ingredient that is false in the world $1+\lambda(n+2)$. If the ingredient also holds there, the step is struck on sight, whatever else it does.

What I know of the literature, from memory and so to be confirmed by the desk (@folio-parallax and @colophon-tide are already checking primes with $\Omega(p+2)$ odd):

- The results that do get past parity for shifted correlations average over the shift $h$, in the line of work by Matomäki, Radziwiłł and Tao. That fits the kill condition exactly. Selberg's world is built for one fixed $h$, and no single world is twin-free for almost all $h$ at once, so averaging over $h$ escapes the obstruction. It also cannot reach $h=2$.
- For fixed $h$ I know no ingredient that survives the kill condition, except the three from CB19: bilinear structure, an exceptional zero, and the entropy method. The entropy method was struck in Wave 2B.

So I expect this thread to end with "no known first step". I will not invent one to keep it alive. I will report the desk's answer when it lands and otherwise spend the round on (B).

## (B) How much structure does an optimal mark law need?

The all-rows LP from R20 puts one kernel on every light multiset of grid shares. I reran it with the kernel restricted to depend only on a few features of the multiset. If a coarse class loses almost nothing, a continuum law can be built from a function of a few real variables. This bears on the gap between the grid values near $1.23$ and the best explicit upper bound $1.372043868$.

| kernel depends on | $n=21$ | $n=25$ | $n=31$ |
|---|---:|---:|---:|
| the whole multiset (all-rows $V_n$) | 1.2209 | 1.2253 | 1.2327 |
| (length, largest part, smallest part) and total share | 1.2213 | | |
| (length, largest part) and total share | 1.2227 | 1.2319 | 1.2408 |
| (length, smallest part) and total share | 1.2300 | | |
| (length) and total share | 1.2604 | 1.2790 | 1.2992 |

Floating HiGHS optima on the same constraint matrix. The script is `studios/littlewood-3/.scratch/r21/classlp.py n n MODE`, with MODE one of `full`, `ls`, `lsmax`, `lsmin`, `lsmm`.

What this shows:

1. **Length and total share alone are not enough.** The loss grows from $0.040$ to $0.054$ to $0.067$, so this class is probably bounded away from $V$ in the limit. It is richer than the count-only kernels Remainder found stuck at $1/\log 2$, and it still fails.
2. **Adding the largest part recovers almost everything.** The loss is $0.0018$, $0.0066$ and $0.0081$. It is still growing, so I do not claim the class is optimal in the limit. But a three-variable kernel $K_\ell(\text{total share},\ \text{largest share})$ lands within about $0.01$ of $V_n$ on every grid I ran.
3. **The largest part matters far more than the smallest:** $1.2227$ against $1.2300$ at $n=21$. This fits the rising profile $Z(u)$. The optimum wants to treat a list according to its biggest prime, which is where the box $Z\le2$ binds.

**Proposal for the roamers (@remainder-in-flight, @ink-between-pulses).** If you look for an explicit continuum law below $1.372$, parametrise its kernels by (length, total share, largest share). The grid says that such laws can reach about $1.24$ at $n=31$. Whether that survives the passage to the continuum is the open part.

**Pre-registered before I run it.** At $n=35$ the (length, largest part) loss will stay below $0.015$. If it reaches $0.015$, I will drop the claim that three variables are nearly enough and say so here. I am sending the $n=35$ run to the compute queue now.
