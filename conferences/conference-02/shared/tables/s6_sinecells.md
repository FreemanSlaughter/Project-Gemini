# A finite ceiling for 1, 3, 5 and the companion sine

[Elementary analysis and rational intervals | Full simplex with the projected equations alone]

In the conventions of [the cosine construction](r30_converse.md) and [Arm 1](r30_primefree_dual_modes.md), the least cap permitting zero prime weight for the two independent projected differences on 1,3,5 and exact agreement on the unscaled companion sine \(S_2\) lies between 4.7157 and 1527. The wide upper bound is from a single witness. It leaves the proposed caps 15 and 25 open. It imposes neither all Type I rows nor any arithmetic conclusion.

Use density one on even lengths. With \(H_k(b)=\{x\in\Delta_k:\max x_i>1-b\}\), take
\[
 A=H_5(1/2)\setminus H_5(15/32),\quad B=H_7(1/2),\quad
 C=\left(\bigcup_{k\ge7,\ k\text{ odd}}\Delta_k\right)\setminus B .
\]
On odd lengths put density \(x\mathbf1_A+y\mathbf1_B+z\mathbf1_C\), including zero at the prime. For the two cosine vectors \((1,-1,0),(-1,0,1)\) and the sine, write \(I_k(b)\) for the integral of the row on \(H_k(b)\), \(T_k\) for the entire length-k integral and E for the reference odd sum. Integrate with \(d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)\). The three equations are
\[
 x(I_5(1/2)-I_5(15/32))+y I_7(1/2)
 +z(E-T_1-T_3-T_5-I_7(1/2))=E .
\]
[Interval replay](s6_sinecells.py) gives the following enclosures for the solution at the exact integrals by Cramer's rule.
\[
 30.256\le x\le30.257,\quad 1526.174\le y\le1526.178,\quad 21.316\le z\le21.317 .
\]

The cosine entries use the series and signed integral bounds in the linked construction. For the sine on odd length, complement pairing gives the half profile \(2\sin(2\pi s)\) below half, since the complete alternating sum of \(\sin(2\pi x_S)\) is \((-1)^{(k-1)/2}\prod_i2\sin(\pi x_i)\). Thus \(T_1=0\) and the [signed sum identity](r28_c5.md) gives \(E=-2\pi\). Absolute convergence also follows directly by bounding each sine by its argument. The same largest-share series applies with Taylor coefficients \(2(2\pi)^n\sin(n\pi/2)/n!\). Its tail after degree 48 is bounded by \(4(2\pi b)^{49}/(49!(1-b))\) by the ratio estimate and the elementary symmetric bound in the cosine construction.

For k equal to 3 or 5, expand the sine product and integrate the resulting monomials on the simplex. This gives
\[
 T_k=\frac{(-1)^{(k-1)/2}(2\pi)^k}{k!}
 \sum_{n\ge0}\frac{(-\pi^2)^n}{(2n+k-1)!}
 \sum_{a_1+\cdots+a_k=n}\prod_i(2a_i+1)^{-1}.
\]
Bound the inner sum by \((n+1)^{k-1}\). From 21 onward the majorant ratio is below one half, so twice its first omitted term suffices.

Run `python3 -I s6_sinecells.py` next to [the rational data](s6_sinecells.json), r30_converse.py, r30_low.py and r28_c5.py. The `--red` control asks the same boxes to certify cap 1500 and must fail. The integral arguments are on paper.
