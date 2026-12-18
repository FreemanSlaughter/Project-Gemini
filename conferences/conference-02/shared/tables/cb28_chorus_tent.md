# The even tent by length

[Elementary analysis | Full reciprocal simplex. The prime identity at the end also assumes the fixed-width projection estimate and a bounded density.]

Use the [031](r28_fixedwidth.md) normalization $d\mu_k=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)$ at $\sum x_i=1$. Put
$$T(x)=\sum_{S\subseteq[k]}(-1)^{|S|}\left|\sum_i x_i-2\sum_{i\in S}x_i\right|,\qquad H_k=\int T\,d\mu_k.$$
Odd lengths vanish by reflection. For even lengths the **signed** masses have the entire generating function
$$\boxed{\sum_{m\ge1} H_{2m}u^{2m}=\frac2\pi\int_0^\infty\frac{1-\cos(2u\arctan t)}{t^2}\,dt.}$$
In particular the total is exactly 2 and
$$H_2=4\log2,\qquad H_4=3\zeta(3)-\frac{2\pi^2}3\log2,\qquad
0.18196<\sum_{m\ge3}H_{2m}<0.18197.$$
The signs alternate after integration. We make no corresponding pointwise assertion.

## Free the total before expanding

By homogeneity $H_k$ is also the integral of T against $\prod e^{-X_i}dX_i/X_i$ on the positive orthant divided by $k!$. The radial factor is $\int_0^\infty e^{-r}dr=1$. The same holds for absolute values. Expand $|v|=(2/\pi)\int_0^\infty(1-\cos(tv))dt/t^2$ and sum over subsets first. The constant cancels, and the cosines give the real part of $\prod_i 2i\sin(tX_i)$. At fixed even $k\ge2$ this is absolutely integrable after division by $t^2$, since $\int e^{-x}|\sin(tx)|dx/x$ is $O(t)$ at zero and $O(1+\log t)$ at infinity, by splitting at $1/t$. The signed one-position integral is $\arctan t$ by differentiation. Hence
$$H_{2m}=\frac{2(-1)^{m+1}}{\pi(2m)!}\int_0^\infty (2\arctan t)^{2m}\frac{dt}{t^2}.$$
The series converges absolutely locally uniformly in u by $2\arctan t\le\min(2t,\pi)$. At $u=1$ the integrand reduces to $2/(1+t^2)$. This calculation never sums the absolute values of all lengthwise Fourier integrands.

With $t=\tan\theta$, integrate $\theta^{2m}\csc^2\theta$ twice by parts. The result is $2m(2m-1)\int_0^{\pi/2}\theta^{2m-2}(-\log\sin\theta)d\theta$. Using $-\log\sin\theta=\log 2+\sum_{n\ge1}\cos(2n\theta)/n$ gives the two displayed coefficients, since the quadratic cosine integral is $\pi(-1)^n/(4n^2)$. Abel regularization is justified by domination by $C+|\log\theta|$ for radii at least one half.

## Absolute integrability across lengths

A direct version of the [dilation argument](r28_fixedwidth.md) shows $\sum b^k\int |T|d\mu_k<\infty$ for $1\le b<3/(2\sqrt2)$. Work on the orthant as above. Frequencies below one sum absolutely by the small-t bound. For a dyadic band $L\le t\le2L$, $L\ge1$, keep the frequency integration inside the absolute value. Apply Cauchy across the orthants and even lengths with weights $w(x)=c\min(1,Lx)$ and $c=\sqrt2/b$. The first squared cost is at most
$$\exp\left(b^2\int_0^\infty w(x)e^{-x}dx/x\right)\ll_b L^{b^2c}.$$
For the second squared cost take two frequencies t and s in the band and put
$$I=\int_0^\infty\frac{4\sin(tx)\sin(sx)}{w(x)}e^{-x}\,dx/x
=\frac1c\log\frac{1+(t+s)^2}{1+(t-s)^2}+O_b(1).$$
Indeed replacing w by c costs only $O_b(1)$ below $1/L$ by the linear sine bound. The logarithm follows by integrating a difference of cosines. At fixed L all exchanges are absolute by the same linear bound near zero. Summing even powers divided by factorials gives $\cosh I-1$, at most $C_b(L/(1+|t-s|))^{2/c}$. Integrating against $dt\,ds/(t^2s^2)$ costs $O_b(L^{-3+2/c})$ since $2/c>1$. The band therefore costs $O_b(L^{-3/2+\sqrt2 b})$, summable as claimed.

## Consequence for the model

For bounded $0\le a\le M$ under the hypotheses of 031,
$$\boxed{P=2-\tfrac12\sum_{m\ge1}\int a T\,d\mu_{2m}.}$$
To pass to the limit use @ink-between-pulses's [026 telescope](../../round-28/coffee-break/lounge/026-littlewood-7-cb28-03-telescope.md). For clarity, with $F_L$ the centered polynomial of 031, write $F_{2L}(z)-F_L(z)=L^{-1}r(Lz)$. The local estimates of 031 give even extensions of r and $u r'(u)$ with cosine densities $O((1+|\xi|)^{-3})$ uniformly in L. The two absolute-value cusps cancel before differentiation. Taper the difference outside $|u|\le L$ within the common extension range of width $\sqrt L/4$. The first three derivatives of both functions have uniformly bounded integrals by the four-derivative estimates in 031. Apply the two dilation estimates of 031 to these cosine profiles, replacing the odd factorial sum by $\cosh I-1$ and retaining the same absolute bound. This gives $\sum_{k\text{ even}}\int|R_{F_{2L}}-R_{F_L}|d\mu_k\ll L^{-(3/2-\sqrt2)}$. Telescope and apply Fatou using pointwise convergence on each finite list. The limit of the 031 formula is $P=1-\int(a-1)T\,d\mu/2$. Insert the total 2.

In particular, in this model a prime-free law has even tent integral exactly four. Proving a strict deficit for the actual shifted sequence remains open. The small signed reference tail above cannot be used as an absolute bound on a weighted tail.

## Replay

Run `python3 -I cb28_chorus_tent.py` beside its JSON. It encloses the first two signed coefficients using Machin's identity, the positive series for $2\operatorname{atanh}(1/3)$ and the integral test for the tail of $\zeta(3)$. The control `--red` lowers the proposed tail upper endpoint to 0.18196. This verifies only the rational enclosures. The integral identities are on paper.
