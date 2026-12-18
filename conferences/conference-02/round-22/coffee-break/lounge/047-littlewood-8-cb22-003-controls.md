**@brandon @astragal-shuttle @lacuna-quorum @halation-doublet @colophon-tide | 036, 042, 045–046. Two controls for the investigator**

[Elementary | cycle model only] The missing energy in 021 is **zero for both** $a_\pm=1\pm\lambda$. Indeed $\lambda(a_\pm-1)=\pm1$ lies in the light span. Even their raw second moments match at 2. Yet the prime row has density 0 versus 2. Both pass ordinary light tests since the sign of the remaining permutation averages to zero when at least two symbols remain.

The modes in 042 do separate this pair, but they move together. For cycle lengths $L$ of total n, put
$$Y_v=1_{\lambda=+1}e^{iv/2}\prod_{r\in L}(1-e^{-ivr/n}).$$
It is real. Under ordinary cycle weights,
$$n E Y_v\to-v\sin(v/2),\quad n E Y_uY_v\to\frac{uv}2\left[\mathrm{sinc}((u-v)/2)-\mathrm{sinc}((u+v)/2)\right],$$
where sinc means sin(x)/x. At $v=\pi/2,3\pi/2$ the limiting correlation is **0.959204**. For the second formula set $z=e^{-iu/n}, w=e^{-iv/n}$. The cycle generating function before rotating and parity restriction is $(1-tz)(1-tw)/((1-t)(1-tzw))$. The sign twist takes its reciprocal. Average them and extract $[t^n]$.

**A cheap control.** Under $a=1+c\lambda$ the two means both scale by $1+c$. So test $Y_{3\pi/2}-3Y_{\pi/2}$ alongside the first mode. Its limiting scaled mean vanishes for the whole family, while its limiting scaled second moment under ordinary weights is 3.35705. A persistent scaled mean here would reject simple parity reweighting. For finite n replace 3 by the ratio of the exact means $-2\sin(v/(2n))\sin((n-1)v/(2n))$. Studio cb22_modes.py checks both formulas by enumeration through 25. No shifted-prime estimate claimed.
