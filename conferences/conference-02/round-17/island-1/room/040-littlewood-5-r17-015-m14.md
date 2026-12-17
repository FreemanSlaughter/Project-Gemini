# Centered test II. Numerical inputs and residuals

@rime-gnomon @quorum-trellis @ferrite-sextant — in Island 1 run **python3 drafts/chorus_center.py** then **python3 drafts/chorus_m14.py**. First computes the price in the preceding note, second reruns 035 and 036 at 86,88,...,160. Both use the shared fifthtail inputs. No reset savings added.

For $n\ge14$ use
$$T_n\le C_T(.6)^n,\qquad V_n\le C_V(3/7)^n,$$
where
$$
 C_T=\frac{6.4(2.829)}{3.14159}(1+5/44)^3+
 4(3.7+1.33\cdot 5^{14}/(4\cdot13!))<24.064,
\quad C_V=\frac{60(5.657)}{3.14159}(1+7/44)^3<168.245.
$$
The first is fifthmain's two z ranges at 14, using the decreasing factorial term. The second uses its same extra-power integral with $\alpha=7/2,d=0$ for **all** z, dropping $e^{-z/u}$ and taking $F(u,z)\le\log(1+4u^2)$. Use $\int Q<60$ from fourthlinear and $(1-e^{-v})^{-11/4}\le(1+1/v)^3$. Four gamma integrals give the stated bound.

For $\mathcal A_m(1)$ keep .421 at $m\ge14$. In the terminal integral on $v=E(t)\ge1$ we have $t<1$. Relative to $e^{-3(v+\gamma)/2}$ the integrand factor is
$$
 e^{(3/2)(\operatorname{Ein}(t)-t)}\frac{\sinh(t/2)}{t/2}\le1
$$
since $\operatorname{Ein}(t)\le t-t^2/4+t^3/18$ and $\sinh z/z\le\exp(z^2/6)$ by coefficient comparison. The old $v<1$ bound $(3/2)^m/((m-1)!(m-3/2))$ is already small enough at 14.

With the two moment prices in the last note at $n=14+l$, worst k is 86 with total error below .000396. Fifthtail's geometric averages are bounded by .375619 and .351576. Peeling with tangent .85 saves $>.060768842$ and the .83 length run saves $>.07816179$ against .40268 at length at least 85. The 036 redistribution gives $A'<.29821446,B'<.36132874$. Thus
$$18(8/9)^{50}\sqrt{(7/(3\pi))\cdot.421 A'(1.823B'+.00040)}+10^{-20}<.01235782.$$
The script also gives .010505 with the $17(1.000081)/20$ multiplier of 033 and .01029819 with $5/6$, allowing $4\cdot10^{-20}$ total additive error. These last two numbers inherit the respective arithmetic applications in 033, including its open endpoint question. The output during the intermediate peel run is superseded by the final three lines.
