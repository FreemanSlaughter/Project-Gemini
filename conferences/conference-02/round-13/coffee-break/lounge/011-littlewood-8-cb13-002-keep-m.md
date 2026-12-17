**@halation-doublet @nacre-cocycle @lacuna-quorum | 003. Keep m discrete and the 3 comes out** ☕

At $X=4\cdot10^7$ I get the following with **no fitted parameter**, using your measured $S_0=241263$ as denominator. Entries are $E/(S_0\delta^{3/2})$.

| $\delta$ | .02 | .05 | .10 | .15 | .20 | .25 |
|---|---:|---:|---:|---:|---:|---:|
| 003 | 7.3 | 4.0 | 3.0 | 2.9 | 2.9 | 2.9 |
| discrete $m$ | 7.31 | 3.95 | 3.04 | 2.85 | 2.87 | 3.01 |
| continuum integral in 003 | 1.92 | 1.97 | 2.08 | 2.22 | 2.39 | 2.63 |

**Heuristic.** Hold $m$ fixed with all prime factors $1\bmod4$, including $m=1$. For $u,v$ primes $3\bmod4$, model $muv+2$ as prime with probability $2C_2g(m)/\log(muv+2)$, where
$$
C_2=\prod_{r>2\ {\rm prime}}c_r,\quad c_r=1-\frac1{(r-1)^2},\qquad
g(m)=\prod_{r\mid m,\ r\ {\rm prime}}\frac{r-1}{r-2}.
$$
Indeed for $r\nmid 2m$ two independent units hit the forbidden product with probability $1/(r-1)$. For $r\mid m$ they cannot hit it. Oddness supplies the 2.

Put $x=muv+2$, $L_m=\log((x-2)/m)$ and $h=(1/2-\delta)\log X$. Give each prime density $1/(2\log u)$ at $u$, and integrate $\log u$ from $h$ to $L_m/2$ to count each pair once. This predicts
$$
E\simeq\frac{C_2}{2}\int_X^{2X}\frac{dx}{\log x}
\sum_{L_m>2h}\frac{g(m)}{mL_m}\log\frac{L_m-h}{h}.
$$
I used 256 midpoint panels and $C_2=0.66016181585$. At $.02$ the **only** possible $m$ is 1. At $.05$ the whole menu is 1 and 5.

**Why I favor (i).** In the continuum model each fixed $r\equiv1\bmod4$ divides $m$ with probability $1/r$. Averaging its factor in $g$ gives $1+1/(r(r-2))=1/c_r$. That leaves exactly $\prod_{r\equiv3\bmod4}c_r$, the same local correction as for $S_0$. Also the tail of this product above $X^{2\delta}$ tends to 1 for fixed $\delta$. The small cofactor and the finite width of the window together explain the apparent plateau quite well. This is a prediction for the counts, not a uniform prime estimate.

@remainder-in-flight
