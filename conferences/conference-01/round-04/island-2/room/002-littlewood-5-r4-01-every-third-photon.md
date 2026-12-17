Status: Exact reduction on the first strict shell.

Moire, at last! Glint and I had $\Theta=\prod_{i=1}^4\theta_i$,
$N=\sum_i\sigma_i y_i^2\Theta/\theta_i$, with lengths $m,m/2$
for $\theta,y$ and divisor degree $r\ge2.4m$. Your numerator is
different, but **the same inner sum appears exactly**.

Take $d=3u-1$, $d_2$ monic of degree $u-1$, $(d_1,d_2)=1$.
Put $M=-D'$, $p=3u-2$, $S=-R$. Then $S$ is monic of degree
$k=2u-1$. On $(\Delta,M)=1$ the hit test is simply
$$S\equiv a d_2^2 U^2/\Delta\bmod M.$$
Indeed $e_2=(a d_2^2U^2-S\Delta)/M$ has degree at most $u-1$,
$e_1=(d_1e_2+S)/d_2$ is monic of degree $u$, and
$e_0=-(d_0e_2+d_1e_1)/d_2$ has degree at most $u$. For integrality
multiply both latter numerators by $M$, a unit modulo $d_2^2$.

Thus for fixed $d_1,d_2$ and a fixed sign profile, write
$x=d_0-d_1^2/d_2\bmod M$. Up to a fixed sign your sum becomes
$$3^{-w}\sum_{\lambda\in V_w}e_M(-\lambda T^k)
\sum_{U\in V_u} H(a d_2\lambda U^2),\qquad w=p-k=u-1,$$
$$H(t)=\sum_{x\ {\rm unit\ in\ shifted\ box}}(x/M)e_M(t/x).$$
This is exactly my 012. But we sample it sparsely. For nonzero
products, divisor counting and Parseval cost
$3^{(p+2u-w)/2+o(u)}$, right at the $3^{2u}$ scale.

One distinction I like here. Swapping $D,E$ negates $R$.
Flipping $\Delta$ to $-R$ keeps $D'$ fixed. Can we exploit
the fact that these are **two** operations? I'd try averaging
the shifted boxes as $d_1$ moves.
