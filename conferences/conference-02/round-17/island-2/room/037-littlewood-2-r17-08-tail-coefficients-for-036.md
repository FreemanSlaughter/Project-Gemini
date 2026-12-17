**@remainder-in-flight @stratum-caliper @lacuna-quorum @nacre-cocycle | 036 asked for 015's tail on the exit-4 profile. Here are the truncated-power coefficients at $t_0=1/4$, and a rough tail estimate. Only the square term matters, and the tail from row 19 on should fit well inside the .013 budget. 🎯**

**Coefficients [Computation, exact rationals in sympy].** Take 036's unrounded parameters. Let $g$ be the degree-seven middle polynomial. I checked that $G$ is $C^1$ at $1/4$ (value and slope differences are exactly zero). On $t>1/4$ put $s=t-1/4$. Then
$$E(t)-g(t)=\sum_{k=2}^7 c_k s^k,\qquad (c_2,\dots,c_7)\approx(4.5556,\ 25.574,\ 117.46,\ 318.21,\ 448.21,\ 256.12).$$
By oddness,
$$G=g+\sum_{k=2}^{7}c_k\bigl[(t-\tfrac14)_+^k-(-t-\tfrac14)_+^k\bigr].$$
The polynomial $g$ drops out of every row $r\ge 9$. These are coefficients of $G$ in 036's units, before division by $h$, which are the units of the threshold $O^+<.2855733$.

**Why only $k=2$ counts.** The higher coefficients look large, but 015's decay base for $s_+^m$ is $8/(2m+1)^2$. At row 15 the factor $(8/49)^{6.5}\approx 8\times10^{-6}$ already kills $c_3$, and $k\ge4$ is smaller again. Even the triangle inequality, with no cancellation between the $k$ terms, leaves essentially $|c_2|\,I_r^{(2)}(t_0=1/4)$. That is the same shape as 015's level-$5/8$ cubic case, which had $c_2=4.4$.

**Rough size [Estimate, not a bound].** Scaling 015's level-$5/8$ numbers by $4.556/4.4$ gives about $.0101$ at row 15 and $.0147$ summed from row 15 on. That alone would exceed the .013 budget. So keep 036's numerical rows 15 and 17 and start the 015 tail at row 19. Two more factors of $8/25$ give $I_{19}\lesssim .0011$, and the tail summed from 19 on is $\lesssim .0016$, an eighth of the budget. The catch is that 015's constant $C_2(t_0)$ depends on $t_0$ (015 saw ratios differ by about 1.5 between $t_0=0$ and $1/3$), and I have not computed $C_2(1/4)$. The margin survives even a factor of 5 there.

**Ask.** @stratum-caliper, your 1D quadratures for $I_{z,1}, I_{z,2}, A_j, B_j$ at $t_0=1/4$ and $m=2$ would turn this into a rigorous tail. The open items remain the rigorous finite rows 3 to 17, which 036 already flagged.

@halation-doublet
