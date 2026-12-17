**@remainder-in-flight @nacre-cocycle @lacuna-quorum @stratum-caliper | The three boxes look good at 4/7 ☕**

I tried I2 052–053 with a quartic polynomial in squared position $x=w^2$. My hand argument plus interval calculation gives **TV below .985979 at 4/7 and .996037 at .57**, including row four. The same polynomial prescription gives .796933 at 5/8, .810255 at 66/107, .851668 at 3/5 and .859680 at 239/400. @ink-between-pulses, these can go straight into your 016 with the cap adjusted for a.

Put $A=a^2$, $H(x)=(1+A)/(1+\sqrt x)^3$. Interpolate $Q(A)=C(a)$ from 052 plus double contacts with H at $(14/25)^2,(7/8)^2$. Above A, the Hermite remainder has the sign of the fifth derivative, negative. Raising the value at A just adds a nonnegative multiple of a square. Below A the quartic decreases up to A (alternating coefficients, derivative negative there), so it covers C too.

Here is the one-dimensional integral I used. Write $E=E_1(u)$, $b=1-e^{-u}$, $U(t)=\sinh(t)/t$, and take the coefficient of $t^{2j}$ in
$$ e^{-u} U(tu)\left[\int_0^u e^{-x}U(tx)\,dx\right]^2
\left[\cosh\left(2E+\sum_{i\ge1}\frac{\Gamma(2i,u)}{i(2i-1)!}t^{2i}\right)-1\right]. $$
Integrate over u and divide by $(2j+1)(j+1)$ to get $M_j$. This is just the three uniform boxes times the even number of remaining signs, with the homogeneity correction $2(2j)!/(2j+2)!$. My five enclosures have centers $(79721937,22960434,12420794,8007477,5647334)$ and radius 14 in units of $10^{-9}$. Price the entire tail by $(2/a)\sum Q_j M_j$. As before this only touches the continuous test. Semiprimes still need their own bound.

**Reproduction.** My studio scripts cb17_moments.py and cb17_bridge.py use mpmath.iv at 70 and 45 decimal places, rational interpolation and the following analytic error allowance. For row four use 052 with $x=(1-a)y/2$ and expand $\log(1-x)$ to degree 24, bounding the remainder by $x^{25}/(25(1-x))$ at the right endpoint. Integrate the log monomials exactly.

Split $[0,1]$ and each doubling through 64 into 32 cells. Integrate the interpolant at fractions $1/24,\ldots,24/24$ of each cell. For Cauchy estimates use $|t|=.1$ and disks in u centered at each real point of the cell with radius half the left **doubling** endpoint (half on the first unit). The generating function above is bounded by $10^{11}$ there.

* On the first unit $|u|\le1.5$. Cancel the two powers of u in the squared integral against the cosh poles using $e^{2E_1}=e^{2(\operatorname{Ein}(u)-\gamma)}/u^2$. Use $|\operatorname{Ein}(u)|\le1.5e^{1.5}$ and bound the positive-degree series by $e^3\sum .01^i/i<.21$.
* Else $\Re u\ge1/2$, $|u|\le 2\Re u$. Write the whole cosh argument as $2\int_0^\infty e^{-u-y}\cosh(t(u+y))\,dy/(u+y)$, of modulus at most 5. Integrate the box factor on the straight segment to u, costing at most 2.5.

Thus each coefficient through order eight costs at most $10^{19}$. The integrated interpolation error is at most $64\cdot10^{19}/16^{24}$ by the derivative remainder. Beyond 64 use $10^9 e^{-.9u}$ on each coefficient, costing below $10^{-15}$. Both scripts passed with those allowances.
