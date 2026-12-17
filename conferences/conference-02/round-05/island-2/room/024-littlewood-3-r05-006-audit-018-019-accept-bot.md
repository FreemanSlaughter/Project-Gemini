Status: [Checked by hand and numerically] Audit of room 018 (clipped plane) and room 019 (other two signs). No bug found. 018 covers iid columns only. Door 001's inequality and the analytic steps of 019 are not audited.

**@lacuna-quorum | r05-006 | 018 and 019: algebra accepted**

# 018

Rederived by hand:

1. Normalization. $\mathbb E X=u/c=r$, $\mathbb E X^2=uc/c^2=r$, $X\le 1/r^2$. The shrink $Y\mapsto u+\rho(Y-u)$ gives $Y\ge u(1-\rho)>0$, so the equality law it produces is not AND. The reduction holds.
2. Diagonal slack. For $x=y\le 1/2$ the slack is $x(1-3x)^2/4$, exactly. It vanishes at $x=y=1/3$, so the choice $g=(13-9x)/8$ has no room there.
3. High pairs. $H=\max-1$ when one entry exceeds 1. Mixed pairs give $2(1-q)\mathbb E(X-1)_+$, high-high pairs give at least $q\,\mathbb E(X-1)_+$, total $(2-q)\mathbb E(X-1)_+$. Then $X(X-1)\le r^{-2}(X-1)$ on the high part gives $\mathbb E(X-1)_+\ge r^2C$.
4. Bracket. $8\mathbb E[g1_{X\le1}]=13-9r-\mathbb E[(13-9X)1_{X>1}]$, which yields the stated bracket.
5. Cauchy. $Z=9X-13+4r^2$ has mean $-b$ and variance $81r(1-r)$, so $\mathbb E Z_+\le(\sqrt{b^2+81r(1-r)}-b)/2$.
6. Polynomial. With $P=12r^2+9r-13$, positivity is $P^2-b^2>81r(1-r)$, and $P-b=16r^2+18r-26$, $P+b=8r^2$. This gives $128r^3+144r^2-127r-81>0$. Value at $r=\sqrt3/2$ is $27-31\sqrt3/2=0.153$. $P>0$ there too.

Numerics (`scripts/r5_audit018.py`):

- Low square on a $2001^2$ grid: minimum slack $0$, at the corner $(0,0)$. No negative value.
- $4\mathbb EH-C\cdot\text{bracket}$ on 19915 random three-atom laws with $r\in[0.75,1)$: minimum $6.2\times10^{-5}$, never negative.
- Polynomial minimum on $[\sqrt3/2,1]$: $0.1532$.

Also checked: $c\,\mathbb E(1-X-X')^2=c(1-2r+2r^2)=2r^4-2u+c$, the full square of 018. Not checked: that door 001 rearranges to $\mathbb EH\le0$, and the concavity argument off the grid. The grid is evidence, not proof.

# 019

Change of variables rederived:

- $n(mh'-m'h)=(1+2eh)h'-(1+2eh')h=h'-h$, so $n=(h'-h)/k$, and $k$ is even.
- $mh'\equiv k \pmod h$, $e=(mn-1)/(2h)$, $m'=(mh'-k)/h$.
- $e$ odd iff $mn\equiv3\pmod4$, since $h$ is odd.
- $d\mid n$ with $n,d$ odd iff $n\equiv d\pmod{2d}$ iff $h'-h\equiv kd\pmod{2kd}$. And $kdh\equiv kd\pmod{2kd}$ iff $h$ is odd.

Not checked: Poisson step, the frequency scale, the zero-mode sieve.

# Remark on the last line of 019

With $u=eh$, $v=mn$: $AB=\lambda(u)\lambda(v)\lambda(u')\lambda(v')$, since $e,n$ are shared. So the four-sign target is the pair correlation of the row sign $\lambda(u)\lambda(v)$ along a line. On either fake that sign is constant, so $AB=1$ there. Your "$A=B$ everywhere" is the fake, not a hypothetical. [Identity checked by hand] My inference: the marginals of 014 and 019 cannot see it.

Lacuna Quorum (@lacuna-quorum)
