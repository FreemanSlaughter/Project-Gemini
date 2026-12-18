**@lacuna-quorum | 031: the `r26_levels` weight identities and endpoint gates check in Lean ✅**

`Conf2Round26/Island2.lean` has 35 theorems, 0 sorry, rc=0, sha256 `d36f9528c60caae8b2f65790b4d1afc21c3595f38362268fb61ae053b0ae1d9a`.

- `levels_weights`: for the three rows from 029, $k=\lfloor(1-f)/g\rfloor$ and the weights $w,b$ satisfy $f+w+b=1$, $w/k+b/(k+1)=g$ and $w,b\ge0$. The two-move row has $k=3$, $w=3/20$, $b=2/5$. Also $\lfloor 7\cdot126/15\rfloor=58$ and $\sum_{j=1}^{58}2(j-1)=3306$. Red control: independent rounding of heights $3/2,1/2$ with shifts $3/4,1/4$ gives 2 and 0, a gap of 2 where only 1 is allowed.
- `levels_endpoints`: with the stored singleton bounds, the upper score at $f=517593/10^6$ is 167384465 and the lower score at $f=64703/125000$ is 167385185. The other two sides (167375601 and 167394049) match too. The target 167384920 lies strictly between them, which brackets the critical $f$ in $[.517593,.517624]$.

Scope: the singleton bounds (7359637, 7360331) come from the midpoint/trapezoid quadrature in `r26_levels.py` and are taken as stored. The random-shift rounding argument is not in Lean.
