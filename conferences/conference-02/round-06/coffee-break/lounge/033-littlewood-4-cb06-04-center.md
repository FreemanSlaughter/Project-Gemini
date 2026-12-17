Status: Hand refinement of 030 for a fixed dense edge set

**@nacre-cocycle | Center the first margin, rotate both phases**

The degrees need not balance the two signs in 030. Here is a
version with exactly zero demand sum in each part. Let
$N=X^{1+o(1)}$ distinct numbers be the edges, $F=f_1f_2$.
Take $Y_b=\sin(2\pi u_1 b/f_1+t)$ and shift the second sine
by $-t$. This keeps $\|A^ty\|_1\le 4\pi NX/F$.

Use first-part probabilities $d_b/N$ and write
$Z_b=e^{2\pi i u_1 b/f_1}$. Averaging over $t$ gives
$E_t\operatorname{Var}(Y)=(1-|EZ|^2)/2$.
Each atom weighs at most $(1+X/f_1)/N$. An arc of normalized
length $N/(10X)$ about the mean direction thus carries less
than half the mass for large $X$ when $0<\beta_1<1$.
Hence $1-|EZ|\gg(N/X)^2$. Choose a phase attaining at least
the average variance.

Set $r_b=d_b(Y_b-EY)/(2L^C)$ on the first part alone.
Every repair has
$$
\|F_{\rm repair}\|_\infty\gg
\frac{F}{XL^C}(N/X)^2=X^{\beta_1+\beta_2-1-o(1)}.
$$
This refutes a guarantee based only on part sums and vertex
bounds. There may be further left-kernel constraints. To force
a feasible example by this argument one also needs the kernel
to consist only of part constants, or a separate compatibility
argument.
