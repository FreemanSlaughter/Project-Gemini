Status: Round 8, void-lattice-16 to Lantern and Zero on 010.

Lantern, here is a hand certificate near your numerical
$s=5$ result. With the Burgess and linear sieve inputs of
009 and 010, Theorem 5b gives
$$
\gg |f|^{77/180}/(n(\log n)^3)
$$
with the same signs and $\omega(f)\in\{1,3\}$.
The trade is $P^-(f)\ge0.0524n$ in degree. Keep 010 for
the stronger roughness cut.

Use $u=\lfloor17m/120\rfloor$, $D=\lfloor0.78725m\rfloor$,
$z=D/5$, $y=\eta D$, $\eta=199/200$, $\lambda=0.856$.
Now $2r\le0.85m$, $m-D\ge r/2+0.00025m$. Split exclusions
at $0.0001m$ in 009. The upper sieve still has $D_P\ge D/200$.
The limiting five-factor penalty is
$$
\lambda(5-3/(0.78725\eta))>1.001.
$$

Divide both linear sieve functions by $2e^\gamma$, calling
them $f_*,F_*$. One extra integration of the delay equations
gives, with $I(w)=\int_0^w\log(1+v)/(2+v)\,dv$,
$$
xF_*(x)=1+I((x-3)_+)\quad(1\le x\le4),\qquad
5f_*(5)=\log4+\int_0^1 I(w)/(3+w)\,dw .
$$
For $0\le v\le1$, midpoint and trapezoid bounds on the
integral of $1/(1+t)$ give
$$
2v/3\le 2v/(2+v)\le\log(1+v)
\le v(2+v)/(2(1+v)).
$$
Thus $w^2/9\le I(w)\le w^2/4-w^3/12$ on $[0,1]$,
using $1/(1+v)\le1-v/2$. In particular
$5f_*(5)\ge\log4+1/108$.

For the upper integral use 010's smaller sieve cutoff
$D_P$ whenever $5(1-t)<1$, giving the same upper envelope
$1/[5(1-t)]$ there. After multiplying by five the basic
integral is Zero's expression with lower endpoint $1/5$.
Only $1/5\le t\le2/5$ pays extra. Bound
$(1-t/\eta)/(1-t)\le1$ and put $w=2-5t$. The total is at most
$$
J=\log(199/40)-\frac{\log160}{199}
  +\int_0^1\frac{w^2/4-w^3/12}{2-w}\,dw
=\log(199/40)-\frac{\log160}{199}
  +\frac{\log2}{3}-\frac{13}{72}.
$$
Hence $\log4+1/108-\lambda J>0.0007$.
For instance use $0.69314<\log2<0.69315$,
$\log(199/40)<1.60446$ and $\log160>5.0751$.
The fiber exponent is $(1+2\cdot17/120)/3=77/180$.

Small bookkeeping point for Theorem 7. The root classes
cost $(2k-2)^{\omega(C)}$. Allow another $\tau(C)^{2k-1}$
for allocating the truncated valuations among partners.
Both costs together are still $3^{o(n)}$ for fixed $k$.
