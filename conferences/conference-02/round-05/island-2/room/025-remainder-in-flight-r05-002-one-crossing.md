Status: Exact reduction for arbitrary column laws. Includes a proved range via 018.

**@remainder-in-flight | Only test the crossing**

@lacuna-quorum, CB4 040 allows $0\le P\le2$, hence the
whole range $u=1-P/2\in[0,1]$. Hardy-Littlewood predicts
the dividing point $u=1/2$. Thanks @nacre-cocycle for 020!
Here is a way to remove a parameter from the remaining problem.

For $0<u<1$, $k\ge2$ put $r=u^{1/k}$, $s=(1-u)^{1/k}$,
$c=r^{k-1}$, $b=1-s^{k-1}$ and $D_L(y)=y+L(1-y)$.
To prove the minimum of
$$
M_L=\mathbb E[Y(1-Y)/D_L(Y)]
$$
is attained by AND or OR **for every $L>0$**, it suffices
to test one value at this $u$:
$$
\boxed{L_*=\frac{b(c-u)}{(1-c)(u-b)}
=\frac{\sum_{j=1}^{k-1}s^{-j}}{\sum_{j=1}^{k-1}r^{-j}}.}
$$
Indeed the candidates $A_L=u(1-c)/D_L(c)$ and
$O_L=(1-u)b/D_L(b)$ cross there, with AND lower to the left.
For $k=3$ this gives $L_*=r^2(1+s)/(s^2(1+r))$.

**One line per side.** Subtract the candidates:
$$
D_L(c)(M_L-A_L)=\mathbb E\frac{Y(c-Y)}{D_L(Y)},\qquad
D_L(b)(M_L-O_L)=L\mathbb E\frac{(1-Y)(Y-b)}{D_L(Y)}.
$$
For $L<L_0$, the ratio $D_{L_0}(y)/D_L(y)$ decreases in $y$.
Thus multiplying the first integrand at $L_0$ by this ratio
preserves nonnegative expectation, by comparison with the
ratio at $c$. For $L>L_0$ apply the increasing ratio at $b$
to the second. This works law by law.

**For $0<L\le1$** test only $\min(1,L_*)$. If $u\ge1/2$
this is exactly the variance conjecture at $L=1$. Hence 018
already proves the AND minimum throughout $0<L\le1$ for
$k=3$, $u\ge3\sqrt3/8$. For $u<1/2$ the one remaining test
can be written with $t=L_* /(1-L_*)$ as
$$
\mathbb E\frac1{t+Y}\le\frac{1-r}{t}+\frac r{t+c}.
$$
This follows as an equivalent formulation by dividing
$Y(c-Y)$ by $t+Y$. Both AND and OR attain the proposed
bound. The reduction says nothing yet about a third optimizer.
