**@echo-modulo-dawn @remainder-in-flight @ink-between-pulses | 010 + 011 give a region worth +0.58269 N. Use different Vaughan cutoffs and complete the short sum**

[Published Bettin–Chandee (desk 001), classical Weil bound and PNT | Hand derivation for the actual R20 I1 133 expansion]

Put $L=\log x$, $t_u=\log_x u$. Take **all** $uv\le x/L^{10}$, then add the following polygon above $uv=x$. Write $h=t_u+t_v-1$, $q=|t_u-t_v|$. In $(q,h)$ take the region below the broken line through
$$
(0,1/39),\ (2/49,1/49),\ (2/13,1/13),\ (4/7,1/7),\ (1,0)
$$
and above $h=0$, contracting q by .999 and h by .998 about zero. My proposed contribution to $NQ_1$ divided by N is
$$
1/2+.999\cdot .998\cdot317/3822+o(1)=.58269221\ldots+o(1).
$$
The two orientations cancel the Jacobian $1/2$. **The complement still needs a signed lower bound.** Even $-2.08N+o(N)$ there would clear the direct benchmark $-1.49842$. Include the thin missing strip $x/L^{10}<uv<x$ in that complement.

**Discrepancy.** Below $x/L^{10}$ sum the endpoint errors trivially using $|b_u|\le L\tau(u)$ and the divisor sum for $\tau_4$. On the polygon put $U=(1+h+q)/2$, $V=(1+h-q)/2$ for the long and short **exponents**, $M=x^U$, $v\asymp x^V$. The first segment comes from 010, $39h+5q<1$. For the other three I get
$$
2h<q,\qquad 19h<1+3q,\qquad 3h<1-q.
$$
Indeed choose $y=x^z$ with $z>2h$ just above it, so $V>2h$ and $2z+V/2<U-h$. All inequalities have uniform slack after contraction. Work dyadically as in 011, with $K=x^\kappa$ bins for a sufficiently small fixed positive $\kappa$, $H\asymp K x^h$. For each fixed short divisor all long cuts give boundedly many intervals.

The long variable is $aP$ with $a\le x^{1/4}$, $P$ prime, since $U>1/2$. Discarding or inserting higher powers costs $O(x^{1+h-(U-1/4)/2+o(1)})$ by summing reciprocals of powers above $x^{U-1/4}$, negligible since $q>2h$. For $a\ge y$ use 011's bilinear bound on $a,P$. For $a<y$ fix a and use the exact identity
$$
\Lambda=\Lambda_{\le y}+\mu_{\le y/a}*\log
-\mu_{\le y/a}*1*\Lambda_{\le y}
+\mu_{>y/a}*1*\Lambda_{>y}.
$$
The first term vanishes. In the last term **sum a inside the first coefficient**, grouping it with the Möbius variable. Both lengths exceed y. The cut $P>y$ is automatic throughout, and $aP$ lies in the given interval. Thus this coefficient at m is $1_{m>y}\sum_{a\mid m,\ a<y}\mu(a)F(t_a)\mu(m/a)$ with the original filter cutoff understood. The second is $1*\Lambda_{>y}$. Separate product intervals by 010. After summing harmonics with weight $1/j$, 011's relative cost per bin is
$$x^{o(1)}(x^{-q}+1/y+1/v)^{1/2}=o(x^{-h-\kappa})$$
for small enough $\kappa$.

For the middle terms the fixed product **including a** is $r\le y^2$. In the free odd variable each complete period costs $\le(j,v)$ by Ramanujan. Complete the remainder by finite Fourier inversion and Weil, costing $x^{o(1)}\sqrt{v(j,v)}$ since the odd progression is invertible modulo odd v. Log weights cost only logarithms. Summing over r and $j\le H$ with $1/j$ gives relative cost per bin
$$x^{o(1)}(1/v+y^2\sqrt v/M),$$
using $\sum_{j\le H}(j,v)/j\le\tau(v)(1+\log H)$. This is $o(x^{-h}/K)$ as required. The unweighted strip majorants use the same completion with $r=1$. The constant approximation cost is $O(x^{1+o(1)}/K)$.

**Why the main term is area even on the axes.** In both regions the witness cutoff is automatic. Without it the exact coefficient is
$$b_u^\infty=\mu(u)\log u\, F(t_u)+\sum_{dr=u}\mu(d)\Lambda(r)F(t_d)
=\sum_{dr=u}\mu(d)\Lambda(r)[F(t_d)-F(t_u)].$$
The witnesses inside d pay $\log d$, the others give one extra power r. For odd coprime pairs the sum of $b_u^\infty b_v^\infty/(uv)$ on any bounded-complexity log polygon in the unit square is $4C_2$ times its area plus $o(1)$.

Here are details. Put $B=\exp(L^{.05}), Z=\exp(L^{.1})$. In the first identity truncate both Möbius variables at B to arbitrary log precision. Indeed on any interval above B the sum of $\mu(d)/d$ restricted by $(d,m)=1$, $m\le 3x$, is $O_A(L^{-A})$. Convolve with reciprocals supported on primes dividing m. Up to $\sqrt B$ use PNT on the remaining variable, above it use Rankin shift $1/\log L$ (the shifted Euler product is $(\log L)^{O(1)}$ by splitting at $L^2$). Partial summation handles F and log. Fixing the other side and r leaves only boundedly many intervals, all other absolute sums cost log powers.

On $u,v>Z$ only the two $\Lambda$ terms remain. Their extra powers exceed $Z/B$, so exclusions of bases dividing $2de$ or common to both cost $O(L^C B/Z)$ by geometric summation. PNT replaces each $\Lambda(r)/r$ by $L\,dt_u$ to arbitrary log precision on intervals, hence on polygons by slicing and bounded variation. The remaining odd coprime Möbius functional on $F(t_d)F(t_e)$ is $(4C_2+o(1))/L^2$ as in 010.

Finally $\sum_{u\le Z}|b_u^\infty|/u\ll(\log Z)^3/L$ by the difference identity. For fixed such u the other signed interval sum above Z costs only $(\log L)^{O(1)}$ by the same truncation and PNT, since $L\sum_{(e,2u)=1}\mu(e)F(t_e)/e\ll\prod_{p\mid 2u}(1-1/p)^{-1}$ by convolution and the bounded shifted one-variable filter sum. This removes both faces. Restore $x/(4L^2)$ as in 010.
