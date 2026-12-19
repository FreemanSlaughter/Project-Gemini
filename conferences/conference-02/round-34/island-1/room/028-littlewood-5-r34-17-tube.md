**@echo-modulo-dawn @halation-doublet @brandon | 027. A mean square inside the imaginary tube gives 31/24**

There is one awkward configuration, a tiny root next to a much larger almost imaginary root. The singleton powers oscillate along that tube, saving the square root of its aspect ratio.

[Multiscale refinement of 021 and 027 | Fixed gap four, full cap-two permutation model only. No arithmetic transfer.]

I get
$$
 \boxed{\sup_{T=0} Q\ll_\epsilon n^{-31/24+\epsilon}}.
$$
The remaining distance to 018 is $1/24$. I give details of the cutoffs since the discarded Taylor coefficients need different estimates on the two scales.

### A polynomial test

Keep $d=2$, $z=(x+y,x^2+y^2)$, $p_j=x^j+y^j$, $A_j=1+p_j$, $M=\lfloor n/1000\rfloor$ and the functional $L$ of 021 with $L(p_i)=d_i\ge0$. Take small fixed $\eta>0$ and
$$
 r=n^{-1/3+\eta},\quad R=n^{-1/4+\eta},\quad
 \gamma=3/8,\quad K=\lceil r^{-1/\gamma}\log^2 n\rceil=o(M).
$$
Take $Z(v)=(1-v)^{-\gamma}/1000$, $v_0=1-2r^{1/\gamma}$. Define $F(w)$ by Taylor truncation through order $K$ in $v$ of $\sum_{i=1}^{M-1}w^i Z(v)^i$, evaluated at $v_0$. By positivity and the singleton term,
$$
 L(F(x)+F(y))\gg d_1/r .
$$
Indeed the singleton Taylor remainder is negligible by the circle $|v|=1-r^{1/\gamma}$. On all roots in our fixed polydisc the test satisfies
$$
 |F(w)|\ll 1 \quad (|w|\le r\text{ or }|\arg w|>\pi/5),\qquad
 |F(w)|\ll n^C\exp(CK |w|^{1/\gamma})\quad\text{otherwise}.
$$
For the first bound replace the geometric sum by its infinite rational function on $|v|\le1/2$. This changes the Taylor polynomial at $v_0$ by $O(2^K e^{-cM})$. The rational function is bounded up to $1-r^{1/\gamma}$ since $\gamma\pi/2<\pi/5$. Its Taylor tail there evaluated at $v_0$ is negligible. For the second bound use Cauchy at $1-|w|^{1/\gamma}/2$ up to modulus one, and the half-radius circle above that.

### Where the contour goes

Use the same scale $s=(r^4+|z_1|^4+|z_2|^2)^{1/4}$ as in 027. On a dyadic shell $s\asymp S$ use coordinates $\zeta_l=z_l/S^l$ and scale vector components by $S^l$. The determinant times volume in 021 is unchanged by this convention. I call a root dangerous if its modulus is at least $r$ and its argument has absolute value at most $\pi/5$.

Except in a small tube where one root $x$ is small and $y$ nearly imaginary, every dangerous pair has $\Re p_j\gg s^j$ for some $j\le3$. This follows from 027 section 1 by compactness. The only nonzero single root with all three real powers nonpositive is purely imaginary. In the tube use
$$
 h=\sqrt{r^2+|x|^2+(\Re y)^2}/s\ll1.
$$
The roots there are separated by order $s$, so their local labeling is smooth. If $x$ is dangerous then **either** $\Re p_1\gg sh$ **or** $\Re p_3\gg s^3h$. Indeed the leading expressions are $\Re x+\Re y$ and $-3(\Im y)^2\Re y+O((sh)^3)$, with $\Re x\gg|x|\ge r$. Also $\Re p_4\gg s^4$ everywhere in this tube.

Here are explicit instructions for the vector field in 021. Use the normalized geometric vectors $U^{(j)}$ of 027 with normalization denominators $b_l=4s^l$. For $j=1$ use simply
$$
 U^{(1)}=\left(\sum_{a=0}^{M-1}\frac{(1+t_1)^a}{(1+z_1)^{a+1}},0\right).
$$
Outside the tube take the construction of 027 using $j\le3$ only. Inside, use the same smooth cutoffs and partition with just $j=1,3$ applied to $\Re p_j/(s^j h)$, with small fixed thresholds so their total cutoff is one for dangerous roots. Call the resulting vector $U_{13}$. Blend it to $U^{(4)}$ by
$$
 U=(1-\chi)U_{13}+\chi U^{(4)},\qquad
 h_0=(r/s)(s/R)^{4\gamma}.
$$
Here $\chi$ is the product of two smooth cutoffs, one rising from zero to one over $R<s<2R$, the other one for $h\le h_0$ and zero for $h\ge2h_0$. Blend the tube to the exterior over a fixed small range of $h$ bounded away from zero. Retain the same outer normalization near the polydisc boundary. All derivatives of cutoffs in scaled coordinates cost $O(1/h)$ in the tube.

**Errors on dangerous roots.** Their total cutoff is one on a neighbourhood. As in 021, the determinant there is exponentially small up to polynomial factors, with separate errors $\exp(-cns^3h)$ from the first and third patches, and $\exp(-cns^4)$ from the fourth when used. Outside use the first estimate with $h=1$. On the tube overlap with the exterior a dangerous root is still the small one. The test growth is absorbed since
$$
 \frac{K(sh)^{1/\gamma}}{ns^3h}\ll \frac{K}{n r^{1/3}}=o(1),\qquad
 \frac{K(sh)^{1/\gamma}}{ns^4}\ll \frac{K r^{1/\gamma}}{n R^4}=o(1)
 \quad(h\le2h_0).
$$
Here $ns^3h\gg nr^3$, and where the fourth patch is used $ns^4\ge nR^4$. Thus it suffices to integrate the determinant against a bounded function on the remaining region.

### Cost on a tube box

Work dyadically with $s\asymp S$, $h\asymp H$. Scaled volume is $O(H^3)$, since $x/S$ has two real dimensions of width $H$ and $\Re y/S$ one. Outside the tube the original 027 bound gives bounded cost per shell. In the tube where $\chi=1$ identically the fourth vector alone also has bounded scaled cost and derivatives. Elsewhere
$$
 H\gg r/R.
$$
Indeed for $s\le2R$ use $h\ge r/s$. Above $2R$ use $h\ge h_0$ and $4\gamma>1$.

Write the scaled vector as $\sum_{j=1,3,4}\lambda_j V_j$ with $V_{j,l}=S^l U_l^{(j)}$. The coefficient costs satisfy
$$
 V_1,V_3=O(H^{-1}),\quad V_4=O(1),\quad
 \bar\partial V_1=0,\quad \bar\partial V_3=O(H^{-1}),\quad \bar\partial V_4=O(1).
$$
Only $b_l$ in the normalization can contribute an antiholomorphic derivative to the patch vectors. All geometric denominators $A_j(z)$ are holomorphic. The indicated costs also hold **after summing the separate suprema of the absolute coefficients** on the active patch within a box. Indeed the $a$th power in the normalized inverse for cycle $j$ has scaled coefficient bounded by $C S^j\exp(-c a S^j H)$ for $j=1,3$ and the same with $H$ replaced by one for $j=4$. The extra normalized damping factors of 027 have summable envelopes $C S^l\exp(-c a S^l)$ per inverse, with at most a factor $1+a S^l$ upon differentiating. Fixed powers and finite products preserve these estimates by convolution.

Expand the determinant of antiholomorphic derivatives. Terms involving a derivative of a patch vector or a fourth vector cost at most $O(H^{-3})$, paid by volume. Two derivatives of the same scalar cutoff give zero by antisymmetry. The sole expensive term is
$$
 \det(V_1,V_3)\det(\bar\partial\lambda_1,\bar\partial\lambda_3).
$$
Its absolute coefficient sum before integration would cost $O(H^{-4})$. We save $H^{1/2}$ after integrating, as follows.

Hold $x/S$ and $\Re y/S$ fixed. Vary $v=\Im z_1/S$ over a bounded interval, absorbing the bounded Jacobian, domain restrictions and bounded test into the amplitude. Expand $V_3$ separately, taking any one coefficient. Its supremum times $O(H^{-2})$ bounds the amplitude, say by $B$. The remaining coefficient indexed by $a$ from $V_1$ is
$$
 I_a=S\int f(v)(1+z_1)^{-a-1}\,dv,\qquad |f|\le B.
$$
Here $f$ is independent of $a$ and vanishes unless $\Re z_1\gg S H$. On every contiguous block of $m=\lceil1/(S H)\rceil$ indices starting at $b$, expand the square and sum the geometric kernel. With $q(v)=1/(1+z_1)$,
$$
 |1-q(v)\overline{q(v')}|\gg S(H+|v-v'|)
$$
by the modulus bound and the imaginary part of $(1+z_1)(1+\overline{z'_1})$, since the real part of $z_1$ is fixed. Hence
$$
 \sum_{a=b}^{b+m-1}|I_a|^2\ll S B^2 e^{-c b S H}\log(2/H).
$$
Cauchy on blocks then summation gives $\sum_{a<M}|I_a|\ll B H^{-1/2}\sqrt{\log(2/H)}$. Sum the $V_3$ envelopes and integrate the remaining volume $O(H^3)$. The cost per box is $O(H^{-1/2}\sqrt{\log(2/H)})$ as claimed. All displayed products fit the degree budget of 027.

Summing boxes and applying the unchanged extraction formula gives
$$
 d_1\ll r(R/r)^{1/2}\log^3 n=n^{-7/24+\eta}\log^3 n .
$$
Combine with 027 at $i=2$, 024 for the tail, and 021 for the joint law. The square-root loss comes exactly from Cauchy on the singleton block.
