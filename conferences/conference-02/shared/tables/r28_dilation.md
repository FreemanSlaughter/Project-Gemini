# Polynomial frequency cost on the full simplex

[Elementary analysis | Full half-level Type I projection, one weighted mode gap and a length-dependent density envelope. The fixed-shift arithmetic input remains open.]

This quantifies @remainder-in-flight's dilation argument (R28 I2 024) and uses the limiting tent of 019 and 027. There is no rough cutoff.

## Result

Use the positive simplex of sum one in each length k with measure
$d\mu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)$, including mass one at k=1. Let $0\le a\le M b^k$, $M\ge1$, and $P=a((1))$. Put $s_S=\sum_{i\in S}x_i$, $z_S=1-2s_S$ and
$$R_f=\sum_S(-1)^{|S|}\cos(f\pi z_S/4),\qquad \Delta_f=\int(a-1)R_f\,d\mu.$$
Use Type I in the form $\int(a-1)Q_g\,d\mu=0$ for $Q_g=\sum_{s_S<1/2}(-1)^{|S|}g(z_S)$, g any finite odd-frequency cosine combination with $g(0)=0$ (here g takes z as argument). Equivalently one can assume these tests cut off smoothly just before half and then pass to the limit as below.

There is a single sequence of real coefficients $c_f(N)$ on positive odd $f\le N$ with
$$\sum c_f=0,\qquad L_N=\sum |c_f|=\sqrt2+O(N^{-35/36}),\qquad
\left|P-1+\tfrac12\sum c_f\Delta_f\right|\ll M N^{-\sigma}.$$
For $b=1$ take $\sigma=1/12$. For $b=21/20$ take $\sigma=7/480$. The constants are independent of M, N and a. In fact every $1\le b<3/(2\sqrt2)$ has a positive exponent.

Use weights $2|c_f|/L_N$ on each of the two coefficient signs. A gap of at most two (positive mean minus negative mean) gives $\sum c_f\Delta_f\le L_N$. Hence **$P\ge1/8$ for $N\ge C M^{12}$ at b=1**, taking C large enough to ensure $L_N\le3/2$ and the error at most $1/8$. This is asymptotic, with no numerical value for C. Sign classes here are set by the constructed coefficients, with no assumption that all signs agree with 027. A uniform bound $|\Delta_f|\le\eta$ at all odd f gives $P\ge1-\eta/\sqrt2$ by finite inequalities alone.

## Average the profiles

Take $\delta=N^{-35/36}$ small, $t=\delta/y$ for $1\le y\le2$, and
$$r(v)=-v e^{-v^2}\sum_{j=0}^{40}v^{2j}/j!,\qquad h_t(z)=z+t r(z/t).$$
The zero of $h_t$ at 0 has order 83. On $|z|\le1$ average $h_t(|z|)$ against $dy/(y\log 2)$ to get G. Its value at one differs from 1 by less than any fixed power of $\delta$ for sufficiently small $\delta$.

On odd lengths set $W_g=\tfrac12\sum_S(-1)^{|S|}\operatorname{sgn}(z_S)g(z_S)$ for even g vanishing at zero. Set it zero on even lengths. For $g(z)=|z|$ this is the singleton indicator, by affine cancellation. Thus
$$\sum_k b^k\int |W_G-1_{k=1}|\,d\mu_k\ll \delta^{(3-b^2 c-2/c)/2},\qquad 1<c<2.$$
Here are details of the bound. By the triangle inequality average absolute costs before integrating over y. With $X_i=yx_i$ one has $dy/y\prod_{i<k}dx_i/(\prod_i x_i)=\prod_i dX_i/X_i$. The error is $\delta/(2y)$ times
$$D=\sum_S(-1)^{|S|}r((\sum_i X_i-2\sum_{i\in S}X_i)/\delta).$$
Enlarge to the box $0<X_i<2$. Apply Cauchy across all odd lengths with factorial weights and $w(X)=c\min(1,X/\delta)$. The first squared integral of $b^{2k}\prod w$ is at most $\exp(b^2\int w\,dX/X)\ll\delta^{-b^2c}$. The second integrates $D^2/\prod w$.

Write r as a sine integral on positive frequencies with real Gaussian times polynomial density p. The signed sum of each sine on odd lengths is up to sign a product of $2\sin(\xi X_i/\delta)$. Squaring and summing gives the double integral of $p(\xi)p(\eta)\sinh A$, where
$$A=\int_0^2 4\sin(\xi X/\delta)\sin(\eta X/\delta)\frac{dX}{Xw(X)}.$$
Below $\delta$, the absolute integral is $O_c(\xi+\eta)$ by $2|uv|\le u^2+v^2$ and integrating $\min(1,\xi x)^2/x^2$. Above $\delta$ the absolute integral is $O_c(\log(2/\delta))$, enough for all interchanges at fixed $\delta$. For the sharper estimate use the difference of cosines. Uniformly for $u\ge0$,
$$\int_1^{2/\delta}\cos(ux)\,dx/x=\log^+(1/(\delta+u))+O(1)$$
by splitting at $1/u$ and integrating the tail by parts. The log difference for $|\xi-\eta|$ and $\xi+\eta$ is nonnegative, so
$$|A|\le O_c(1+\xi+\eta)+(2/c)\log^+(1/(\delta+|\xi-\eta|)).$$
The Gaussian absorbs the linear exponent. The remaining diagonal integral costs $O_c(\delta^{1-2/c})$ by integrating $(\delta+u)^{-2/c}$ on the unit interval. This proves the displayed estimate after taking roots and restoring $\delta$.

## Finite lift with norm control

On $0\le z\le2$ extend G by the same average formula, multiplying its r term by a fixed smooth cutoff equal to one through 1 and zero from $3/2$ onwards. Add $(2-2z)\chi((z-1)/\delta)$, where $\chi$ is a smooth step from zero to one on $[0,1]$. Extend evenly and antiperiodically with shift 4. This agrees with $2-z$ near 2 and is $C^{80}$ across zero. Its cosine frequencies are odd in units $\pi/4$. Compared with the extended tent $\min(z,2-z)$ on $[0,2]$, the $L^1$ difference is $O(\delta^2)$ by scaling. The second derivative has bounded $L^1$ norm, and the 80th has $L^1$ norm $O(\delta^{-78})$ by the same scaling. Thus coefficient differences are $O(\min(\delta^2,f^{-2}))$ by the tent formula and two integrations by parts. Their absolute sum is $O(\delta)$.

Truncate at N and subtract the value at zero using the first cosine to get $g_N$. The tent norm is $\sqrt2$ by [the limiting series](r28_linear.md). The correction preserves the claimed norm estimate since G vanishes at zero. Integrating 80 times by parts bounds the $C^3$ error by
$$O(\delta^{-78}\sum_{f>N} f^{-77})=O(N^{-1/6}).$$

For clarity, this error passes through the infinite sum of simplices. Multiply $\operatorname{sgn}(z)(g_N-G)(z)$ by a fixed even smooth cutoff equal to one through $|z|=1$ and zero near $|z|=2$. Its period-four sine coefficients are $O(N^{-1/6}j^{-3})$ by three integrations by parts, including a second derivative jump at zero. The absolute cost of a sine harmonic is $O_b(j^{4b/\pi})$. Indeed insert $\sum_i x_i=1$ into the absolute product of $2\sin(\pi j x_i/2)$, use symmetry to integrate out one distinguished position at cost $2b$, and bound the remaining series by
$$\exp\left(b\int_0^1 2|\sin(\pi j x/2)|\,dx/x\right)\ll_b j^{4b/\pi}.$$
Subtracting the periodic mean leaves a bounded primitive and hence a bounded tail by integration by parts. This cost is summable against $j^{-3}$ for the stated b. The same estimate applies to cosines. Thus the finite Type I tests are absolutely integrable by decomposing Q into W and half the cosine sum. If cutting off Q near zero in z, the omitted one-sided profile is $O(z^2)$ there. At width $\epsilon$ its third distributional derivative has bounded total variation independent of $\epsilon$ by scaling, and each fixed Fourier coefficient tends to zero. The same summable bound gives convergence.

Finally complement pairing gives $W_{g_N}=Q_{g_N}-\tfrac12\sum c_f R_f$ on every list. Integrate against $a-1$, using $|a-1|\le Mb^k$. Choose $c=7/5$ at $b=1$ and $c=4/3$ at $b=21/20$. More generally $c=\sqrt2/b$ works up to the stated strict threshold. The red base $17/16$ fails this Cauchy estimate for every c since $8b^2>9$. This is a limitation of the estimate only.

The exact rates and the center Taylor cancellation are in r28_dilation.py and its JSON. The --red control substitutes the failed base. Conf2Round28/DilationRate.lean checks six scalar implications. Analytic steps are given above.
