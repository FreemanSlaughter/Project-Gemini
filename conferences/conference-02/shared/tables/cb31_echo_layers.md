# Averaging the balanced triangle over its scale

[Elementary integration and rational endpoints | Full simplex at cap four, quadratic identity and the first combined projection of lounge 009]

Use [the first row](cb31_echo_rates.md), with $a=3\log(7/6)$, $W=E_a+7(O_{2a}-O_a)$ and $\Delta W\le\epsilon$. Then **$P+\epsilon>0.107333$**. This strengthens [the unequal triple estimate](../../round-31/coffee-break/lounge/018-littlewood-7-cb31-02-slack.md) without adding a four-share assumption. Shift-two estimates remain open.

Write $D=\sum_i(x_i-1/3)^2$ on triples. Put $H=W/(12xyz)-4/3$. Then
$$H\ge h+kD,\qquad h=0.00105,\quad k=0.23.$$
Indeed $W/(12xyz)$ equals the product of $7O_a/(12xyz\cosh a)$ and $4\prod_i\cosh(ax_i)-\cosh a$. Both are positive and minimized at equality. The second factor equals $\sum_i\cosh(a(1-2x_i))$ and exceeds its minimum by at least $2a^2D$. For the first, $(\log(\sinh u/u))''\ge1/(3+u^2)$ follows from $\sinh^2u\ge u^2+u^4/3$. Its ratio to the minimum is therefore at least $1+a^2D/(2(3+a^2))$. Using $O_a/(xyz)\ge4a^3/\sinh a$ in the second-factor gain and the minimum product bound $4/3$ in the first gives coefficient
$$\frac{14a^5}{3\sinh a\cosh a}+\frac{2a^2}{3(3+a^2)}>0.23.$$
The constant comes from evaluating the product at equal shares.

On balanced triples sort the three values $1-2x_i$ as $u\le v\le w$. The [quadratic surplus](r31_quarter.md) satisfies
$$G=Q_3/(12xyz)-4/3=\frac43\frac{u v}{u+v}\frac{w}{w+uv}\ge\frac{2u}{3(1+u)}.$$
The drop in the cap-four bound on the positive part is $\min(G,H)$ before multiplying by the cap and the probability element $12xyz\,d\nu_3$. Since $D\le1/6$ and $h+k/6<1/24$, concavity up to $u=1/15$ and monotonicity afterwards give
$$\min(G,H)\ge\min(1,15u)(h+kD).$$
The multiplier is the probability that a uniform radius $r$ in $[4/5,1]$ includes the point in the balanced triangle scaled by $r$ about its center. This is the condition $1-3u\le r$. The balanced probability is $1/4$ and its mean D is $1/24$ by integrating the marginal $2(1-t)$ of a uniform simplex coordinate $t=1-2x_i$. The cap cancels the probability, area scales by $r^2$, and D by another $r^2$. Thus the saving over 009 is at least
$$5\int_{4/5}^1(hr^2+kr^4/24)\,dr>0.007297.$$
Only this drop is taken. The earlier saving in 018 overlaps it.

[Replay](cb31_echo_layers.py) and [data](cb31_echo_layers.json) check the scalar gates against the first row of 009. Control `--red` increases the minimum radius to 0.82 and leaves only $2/53$ at the edge. Control `--red-curvature` omits the second derivative of the log sinh quotient and misses the slope. The integral and convexity arguments are on paper.
