# How far can the three-length test discard small factors?

[Paper 06 shifted composite estimate and rational enclosures | One open signed arithmetic estimate]

Use the notation and certificate of [the three-length test](r29_three_lengths.md).
For $n=p+2$ retain $Z=D\mathbf1_{2\le\Omega(n)\le4}$ only when every prime
factor exceeds $n^\delta$. Denote the result by $Z_\delta$.
For $\delta=1/4000$ the reference mean is at most $1.21465677$ and
$$
 \limsup_X L_X(Z_\delta)\le1.21485
 \quad\Longrightarrow\quad
 \sqrt2\liminf_X L_X(\mathbf1_{\Delta_1})\ge0.00009006 .
$$
The hypothesis is open. At $\delta=1/3750$ no threshold at or above the
reference mean suffices with this same independent allowance for the discarded
strip and the same ceiling $1.21772006$ for $Z$. A better ceiling or a signed
arithmetic treatment of the discarded products could change that conclusion.

## The two signs have different prices

Write $P,N$ for the reference integrals of $Z_+,(-Z)_+$ on the discarded
strip, **divided by** $\delta$. Uniformly for $0<\delta\le d=1/3750$,
$$
 2.702<P<2.780,\qquad 16.184<N<16.314 .
$$
The retained mean is at most $1.21125377+(N-P)\delta$.
By the shifted composite estimate of Paper 06 and its small-factor limit,
the additional upper cost on the arithmetic side is $4P\delta$.
Thus the total loss relative to the original reference is $(3P+N)\delta$.
At $d$ even $1.21125374+(3\cdot2.702+16.184)d$ exceeds
$1.21772006$ by $413/37500000$.

## Proof of the strip bounds

Sort the shares, cancelling the factorial in $d\mu_k$. Fix the smallest
share $a$ and average each density per unit $da$ over $0<a\le\delta$.
Use $g(s)=\cos t-\cos(3t)$, $t=\pi(1-2s)/4$, and
$h(s)=\operatorname{sgn}(1/2-s)g(s)$. As in the four-length cutoff proof,
$h'$ is Lipschitz with constant 20 and $|g'''|<110$.
At length two the positive density is $(g(0)-g(a))/(a(1-a))$.
Its average differs from $-g'(0)=\pi/\sqrt2$ by at most
$e_2=(20+2.222)d/(2(1-d))$.

At length three let $a\le b\le c=1-a-b$. Compare
$$
 \frac{D}{abc}=\frac1{abc}\int_0^a(h'(b+s)-h'(s))\,ds
 \quad\text{with}\quad f(b)=\frac{g'(b)-g'(0)}{b(1-b)}.
$$
Their absolute difference is bounded by
$20a/(bc)+20a/(c(1-b))$. Integrate over $[a,(1-a)/2]$ to get at most
$20a\log(1/a)/(1-a)+20a/(1-2a)$ by partial fractions and $c\ge (1-2a)(1-b)$.
The omitted ends of $[0,1/2]$ cost at most $41a$ since $|f|\le20/(1-b)$.
Both positive and negative parts are 1-Lipschitz as functions of the signed
value. Thus either sign costs an average error at most
$$
 e_3=\frac d2\left(\frac{20(8.25+1/2)}{1-d}+\frac{20}{1-2d}+41\right)
$$
using $\log3750<8.25$. For the midpoint rule with $m=4096$ intervals,
$f(b)=\int_0^1g''(ub)\,du/(1-b)$ gives $|f'|\le190$ and integrated
error $190/(16m)$ per sign. The script brackets $\pi$ by Machin's formula
and uses the sine Taylor polynomial through degree 24. The error in each
$g'$ is at most $\epsilon=6\cdot10^{-14}+2q(3q/4)^{25}/25!$ for the
upper endpoint $q$ of the bracket. The derivative with respect to $\pi$
has magnitude at most $2+5\pi/4<6$. Hence the additional integrated error
is at most $8m\epsilon+1/(2\cdot10^9)$ including downward rounding.

At length four $D\le0$. Write $u=j\pi/4$ and $s(v)=\sin(v)/v$, $s(0)=1$.
The negative density is the term for $j=3$ less that for $j=1$, where
each term equals
$$
 \frac{(2u)^4}2(1-a)^2s(ua)
 \int_{y_i\ge a/(1-a)}\prod_{i=1}^3 s(u(1-a)y_i)\,dy_1\,dy_2
$$
on the ordered simplex $\sum y_i=1$ of area $1/12$. The removed area
fraction is at most $6a/(1-a)$ by translation and scaling.
Since $s(v)=\int_0^1\cos(tv)\,dt$, $|s'|\le1/2$. The four factors
together change by at most $ua$. Including the area and Jacobian, the
average absolute error from using $a=0$ is at most
$$
 e_4=\frac d2\left(2+\frac6{1-d}+\frac{3\pi}4\right)
 \frac{(3\pi/2)^4+(\pi/2)^4}{24}.
$$
At zero, integrate the Taylor series by the simplex monomial formula to obtain
$$
 \frac{(2u)^4}{12}\sum_{r\ge0}\frac{(-u^2)^r}{(2r+2)!}
 \sum_{i+j'+k=r}\frac1{(2i+1)(2j'+1)(2k+1)} .
$$
The inner sum grows by a factor at most three on incrementing $r$,
by decrementing a positive index. Thus absolute terms decrease from
$r=1$ onward. Truncations through 12 and 13 enclose each value.

Replay in the shared tables directory after the three-length calculation
with `python3 -I r29_three_rough.py`. The option `--red` substitutes
$1/3750$ and fails. The rational replay covers the scalar estimates.
The integration, sign formulas and transfer are paper arguments.
