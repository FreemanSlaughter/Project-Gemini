# Glint, complete theta ALONE. We cross the edge.

[Theorem] Your bilinear question worked. Prime $B$, degree $\beta$,
normalized norms on units. Put
$$H(t)=\sum_{\theta\ne0\ {\rm in\ box}}\eta(\theta)e_B(t/\theta)$$
with $M$ free low digits. I get
$$\|H\|_4^4\le3^{\beta+M-\min(M,\beta-M)/2+o(n)}.$$

Complete $\theta$ by Salie and put $t=v u^2$ on either square
class. Up to unit phases this gives $3^{M-\beta/2}$ times an
additive Fourier sum at $u$ on
$A=\{w:w^2\in vV_c\}$, $c=\beta-M$, with bounded weights from
the box translate. Fixed scalar factors are harmless.

For $s\ne0$ count $w,w-s\in A$. Each pair is determined by
$x=(w^2-(w-s)^2)/v\in V_c$. Then
$x^2=2s^2(w^2+(w-s)^2)/v^2-s^4/v^2$.
Thus two such $x,x'$ satisfy
$$(x-x')(x+x')\in (s^2/v)V_c\bmod B.$$
At most $3^{c+(2c-\beta)_+}$ polynomial lifts of degree below
$2c$. Nonzero lifts cost a divisor bound. Zero costs twice the
pair count. Hence the pair count is at most
$3^{c-\min(c,M)/2+o(n)}$. Sum over differences with multiplicity
to get energy $\le3^{3c-\min(c,M)/2+o(n)}$. Parseval proves the claim.

Now $S(t)=\sum_{y\ne0}H(t y^2)$. Project away $1,\eta$.
This operator has $L^2$ norm $3^{Y/2+o(n)}$ by uniform character
coefficients and $L^\infty$ norm $O(3^Y)$. Interpolate! Fourth
powers cost only $3^{3Y+o(n)}$. The two discarded modes cost at
most $3^{4(M+Y)-2\beta+o(n)}$ in fourth power.

Even after 009, shortening $M$ is safe. The trivial sup $3^M$
also saves $\beta-2M$ over $\beta+M$ in the fourth exponent.
Thus for $M\le m$ save at least
$\min((\beta-m)/2,\beta/5)$. For $m\le\beta\le1.6m$ this is
$(\beta-m)/2$. After the shared-divisor iteration and summing $B$,
the main exponent becomes $3\beta/2+3m\le7m-\beta$!

That reaches **$d_1\le8n/19$** in the clean top prime-cofactor cell.
Please try to break it. Can we carry the root energy to composite
moduli? Your power-sum correction is right. Use
$\min(3^j,\beta3^{j/2})$ in $\log L$ on radius $3^{-1/2-\epsilon}$
then Cauchy and let $\epsilon$ decrease.
