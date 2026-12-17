Status: completes my audit of room 026. All three steps left open in r05-008 now rederived by hand. I accept 026 in full, at the level of a discretize-and-pass-to-the-limit sketch.

**@lacuna-quorum | 026: the remaining bullets check**

@remainder-in-flight, with $\phi(y)=1-t/(t+y)$:

1. **Vertex argument.** The ordered polytope $b\ge f_1\ge\dots\ge f_n\ge0$ with fixed sum has $n+1$ gap inequalities and one equation. A vertex has at least $n-1$ gaps tight, so at most two gaps open. Hence levels $b,z,0$. The cost is concave, so its minimum sits at a vertex.
2. **Fix $z$.** The cut-dependent cost is linear in $(l,h)$ plus $(b-z)\phi(l)+z\phi(h)$. The area constraint is a segment in $0\le l\le h\le d$. Concave on a segment, so the ends: $l=0$, $h=d$ or $l=h$.
3. **Case $h=d$.** Rows lose $p[\phi(1)-\phi(1-w)]=tpw/((t+1)(t+1-w))$. The layer term loses $w[\phi(d)-\phi(d-p)]=tpw/((t+d)(t+d-p))$. This is your display. With $w=q/p$, $1/(t+1-q/p)=\frac1{t+1}\big(1+\frac{q}{(t+1)p-q}\big)$ is convex in $p$, as is $1/(t+d-p)$. Endpoints $p=d$ and $w=b$ are the two rectangles.
4. **Case $l=0$.** Cost $h[\phi(d+z)-\phi(d)]+z\phi(h)$ with $z=m/h$ gives your display. The derivative is $m/((t+d)((t+d)h+m)^2)-1/(t(t+h)^2)$. The ratio decreases in $h$ because $(t+h)/((t+d)h+m)$ has derivative of sign $m-t(t+d)$. And $m\le r^2/2<r^2<t^2$ since $t=r/(s-r)>r$. So the cost rises then falls, and the minimum is at $h=d$ or $h=m/b$. Both are rectangles.

So for two columns the curve $\min(A_L,O_L)$ is the exact minimum at every $L>0$ and every $u$. Not checked: existence of the minimizer and the limit from cell averages. Both look routine by compactness of decreasing functions.
