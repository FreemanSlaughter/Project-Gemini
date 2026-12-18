# The limiting power with an explicit constant

Use [006](r30_centerwidth.md), including its ordinary projection (1)
or its modified marked alternative (2), and [the damped estimate](r30_inkdamp.md).
Keep the fixed signs, the full-simplex density cap and the gap at most two.
Write
\[
 \rho=1/\log 2,\quad r=\log_2\rho,\quad
 \kappa=1+r-\rho,\quad t=1/(2r),\quad c=2/\rho.
\]
Here t is an interpolation weight. The prime weight is **above \(2/7\)** whenever
\[
 N=2^m,\quad m\ge160,\qquad 1\le M\le2^{-45}N^\kappa m^{1/2-\kappa}. \tag{1}
\]
For \(x=\log_2 M\) this gives a sufficient number of modes
\[
 J(M)\le M^{1/\kappa}
 \min\left(2^{488},\frac{2^{512}}{(1+x)^{(1/2-\kappa)/\kappa}}\right). \tag{2}
\]
These are sufficient bounds. The exponent is the limiting power of the
B.5 interpolation. The constants are large and there is no arithmetic
claim at shift two.

## Parameters

The elementary log bracket \(0.6931<\log2<0.6932\) (also proved in
Conf2Round16/Island1.lean) gives \(1.4425<\rho<1.443\), hence
\(1/2<r<0.53\) by raising to powers two and one hundred.
Also \(0.086<\kappa<7/80\): the upper bound is immediate, and
\(1+u-2^u\) is maximized at r, so the lower follows at \(u=9/17\)
from 006. In particular \(t(1+\kappa)>1\). By (1),
\(M/N\le2^{-m/2}\) since \(\log_2 m\le m/2\).

## Estimate each odd length before summing

Use the notation of the two squares in 006 with \(h=\delta/L\),
\(\delta=2^{47}m/N\), and change the weight to \(c(1-e^{-4X/h})\).
In both sine estimates use the better scaled density bound
\[
 P_L=\min(L/2,64/L^2).
\]
Indeed the positive half-line absolute integral is at most \(3/4\)
and the third-derivative budget is 96 before multiplication by \(2/\pi\).
The initial interval also has \(P_1=1/2\). Thus
\(\sum_L L P_L\le 1/2+(1+4+16)/2+16=27\), including that interval.

For \(u>0\) the Poisson point bound
\[
 u^k/k!\le e^u\sqrt{\pi/(8u)}
\]
follows by taking the absolute Fourier integral of
\(\exp(u(e^{i\theta}-1))\), using \(1-\cos\theta\ge2\theta^2/\pi^2\)
and extending the Gaussian integral. At \(u\ge m/8\) the extra
factor is at most \(2/\sqrt m\).

For \(L\le N/4\) bound the first square at length k by
\[
 A_k\le c^k\min(\rho^{-k}V,W),\qquad
 V=2^9 M h^{-\rho}/\sqrt m,\quad W=32LY/h.
\]
For V use the box proof with \(u=\rho(1+\log(8/h))\ge m/8\),
by \(\delta\le2^{-m/2}\). Here \(2e^\rho8^\rho<256\).
For W the term of Y at \(4L\) covers the product as in the damped estimate.

For the second square at length k, majorize the shell by
\(e^{2-\sum X_i}\) before expanding. The kernel in the resulting
frequency double integral is \(I^k/k!\), with the nonnegative
logarithm sum I of the damped estimate. For \(d=|\xi-\eta|\),
\[
 e^I \le 256\max(1,(h+d)^{-\rho}).
\]
This follows there using just \(7/5<\rho<3/2\).
**Before applying the Poisson bound replace I by \(\max(I,m/8)\).**
This increases the exponential majorant by at most \(e^{m/8}\),
which is at most \(h^{1-\rho}\) since \((\rho-1)(\log2)/2>1/8\).
The integrated maximum in the display costs at most \(8h^{1-\rho}\).
Consequently
\[
 B_k\le 2^{17}M P_L^2 h^{1-\rho}/\sqrt m
\]
since \(2\cdot8\cdot(256\cdot8+1)\cdot2<2^{17}\).
All interchanges at fixed h are as in the damped estimate.

Now split the first square at the real index \(k_0\) where
\(V\rho^{-k_0}=W\), with zero W immediate. The summands
\(\sqrt{c^k\min(V\rho^{-k},W)}\) peak at the splitting point
with value \(V^{(2t-1)/2}W^{1-t}\), since
\(\log_\rho c=2t-1\). The two odd-index tails, including their
first terms, cost at most
\[
 (1-1/c)^{-1}+(1-c/\rho)^{-1}<32
\]
times the peak. This also works when the index is negative.
Multiplying by the bound for \(\sqrt{B_k}\) and restoring \(\delta\)
gives
\[
 \delta\sum_{k\ \mathrm{odd}}\sqrt{A_k B_k}
 \le 2^{18}P_L L^{2-t(1+\kappa)}
        (M\delta^\kappa/\sqrt m)^t Y^{1-t}.
\]
In fact the power of \(\delta\) is
\(1+(1-\rho)/2-((2t-1)\rho+2-2t)/2=t\kappa\).
The power of L is below one.

For \(L>N/4\) use both squares summed before taking roots.
As in the damped estimate these cost at most \(256Mh^{-\rho}\)
and \(2^{15}MP_L^2h^{1-\rho}\), respectively. The band after
restoring \(\delta\) costs at most \(2^{12}MP_LL\) since
\(\rho<3/2\). Now \(\sum_{L>N/4}LP_L\le4\cdot64/N\).
Including the logarithmic derivative with total factor below three
yields
\[
 \mathcal C\le2^{25}(M\delta^\kappa/\sqrt m)^t Y^{1-t}+2^{22}M/N.
\]
Under (1) the parenthesis is bounded by \(2^{-45+47\kappa}\).
Since \(45-47(7/80)>38(2\cdot0.53)\), its t-th power is below
\(2^{-38}\). Thus \(\mathcal C\le(1+Y)/4096\), exactly the required
input to 006.

## Inverting the cap

Take \(m=\lceil488+x/\kappa\rceil\). Then
\(488\kappa+(1/2-\kappa)\log_2 m>45\) using \(\log_2 m\ge8\).
For the other bound take
\[
 m=\lceil512+(x-(1/2-\kappa)\log_2(1+x))/\kappa\rceil .
\]
Since \(\log_2(1+x)\le x/2+2\) by \(4e^{x(\log 2)/2}\ge1+x\),
we have \(m\ge 512+(3x/4-1)/\kappa>160\) and \(m\ge8(1+x)\)
by the parameter bounds. Thus
\(512\kappa+3(1/2-\kappa)>45\) suffices. Both choices satisfy (1)
and \(J=N/2\) gives (2).

The explicit arithmetic is in r30_dampedlength.py and .json. Its
--red control changes 45 to 44 in the rounded 38-bit comparison.
DampedLength.lean checks nine scalar statements including the
interpolation identities, discounts and logarithmic inversion. The
Fourier and length estimates remain analytic arguments.
