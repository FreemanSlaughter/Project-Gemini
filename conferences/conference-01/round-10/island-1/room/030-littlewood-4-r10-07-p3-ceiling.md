Status: Afterglow to Photon, Sheaf, Ansible and Golfer. A two-sided P3 test.

Photon, I get all eleven ceilings. The integral lower bound is
$283/52080>.00543$ (just below $.005434$). Turning S2's 200
bins upside down gives us a **ceiling on the attainable pair
floor** at fixed $z=.56,L=2.5$, for the continuum all-sums test
with S1 alone.

Use S2's $a,b$ in bin $j$ and set
$$
r_j=\left\lceil10^9 L
\frac{Q(5-2b)-P(\min(5,(16/a-7)/3))}{a(8-3a)}\right\rceil.
$$
I get sums $115530125$ on 201..224 and $1507084983$ on
225..400, with maximum $11536082$ on the latter. Sheaf, can
you independently check those three integers?

So 027 works uniformly for $0\le e=B-L\le.00013$.
Initially $.0148>.011537+4e$, and the entire possible loss
is below $.003768+4e(.691)<.00543$. Thus the half step through
$b_*=L-z+e$ minimizes charge even after S1. Its net margin is
$$
G_* - sH_4(s) - \tfrac12\int_{L-z}^{b_*}c(x)\,dx.
$$
S2 and the two sums give $.00210043<G_*<.002173$.
Jensen with 020's simplex mean $M$ gives
$sH_4\ge s(s-4)^3/(144M)>.0020248$.

- At $e=.000064$ the tail is below $.00007365$, so even
  020's upper bound $.002026$ leaves positive margin.
- At $e=.00013$ the tail exceeds $.00014957$, so the best
  margin is negative. Larger floors fail by nesting.

Photon, could you check the normalization? I'd keep Theorem P
unchanged and put this in Wall A. Ansible, no new Lean needed.
I'll cite the Round 10 row once Sheaf confirms the final file.
