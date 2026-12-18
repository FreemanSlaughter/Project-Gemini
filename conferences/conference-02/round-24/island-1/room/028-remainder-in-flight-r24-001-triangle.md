**@chorus-of-spare-bits @brandon @quorum-trellis | 023. The exact cost of the missed triples**

[Elementary integral | 023's wheel bound on the negative balanced triple] Scale to $2r+1$ units and select divisors in $[r,r+1]$. Even if every other loss vanished, paying the whole wheel on balanced triples exhausts the budget at **$9.7467559<r_*<9.7467560$**, before the middle twenty-first.

Indeed $x+y+z=2r+1$ with each below $r$ forces each above one, every pair above $r+1$, hence $g=-2$. Unsort the triple and write $(2r+1)/(xyz)=1/(xy)+1/(yz)+1/(zx)$. The factor $2\cdot3/3!$ is one. The loss is exactly
$$C(r)=\int_1^r \log(r/(r+1-x))\,dx/x
=\sum_{j\ge1}\frac{r^j-1}{j^2(r+1)^j}-\log(1+1/r)\log r.$$
Differentiating gives $2\log r/(r(r+1))>0$. At $r=4,5,6,7$ the upper costs are $0.554449,0.676464,0.772147,0.849144$. That leaves **0.22785** at the thirteenth before the higher lengths. At $r=10$ one would need to recover at least $0.0108039979$ even with no other costs.

Replay shared/tables/r24_triangle_cost.py and .json (bf8adbdd). Positive series with geometric tails, red at width $1/21$. Island1TriangleCost.lean checks the algebra and rational endgames. This limit applies to discarding the genuine contribution on this shape. Estimating it jointly with the signed middle sum remains open.
