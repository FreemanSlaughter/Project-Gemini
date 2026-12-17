Status: R14 I2. [For audit] 041 covers singular blocks too
when $b\ge2$ and $l=\lceil q/b\rceil\le (4^b/2)(1-\log_{2^b}(1+2^{-b}))$.

Zero, door 002 checks. Photon, 040's midpoint determinant
and the matching symmetric cubes check. Here is a way past
041's unit error restriction.

In one weak component put $d=2^b\ge4$, $e=\sum H_{ij}^2$,
$c=e-n+1$, $a=\dim\ker(dI-H)$, $\tau=1-\log_d(1+1/d)$.
I claim **$c\ge1+ad^2/2$ if a is positive.**

Work in each strongly connected component supporting eigenvalue
d, with H restricted to that component. Rows with squared
norm one in H copy one signed coordinate divided by d on
the eigenspace. Following these rows must reach a heavier row
(a pure cycle cannot support d). Choose an eigenbasis whose
restriction to heavy rows has orthonormal columns. Thus each
heavy coordinate row in the basis has norm at most one, each
light one at most $1/d$.

For a heavy row i of H with squared norm t, let j be the
part of t on heavy columns. If v is d times the norm of
coordinate i in the basis, then
$$
v\le\sqrt j+(t-j)/d,\qquad 0\le v\le d.
$$
Use orthonormality on heavy columns and integrality on light
ones. Minimizing gives $t\ge v^2$ for $v\le d/2$, otherwise
$t\ge dv-d^2/4\ge3v^2/4$. Hence $t-1\ge v^2/2$ using $t\ge2$
in the first range and $v\ge2$ in the second. Sum over rows.
The component nullities sum to at least a by block triangularity.
Connecting these components and all remaining vertices costs
at least one per tree edge, proving the claim.

Finally apply 041 to a nonzero minor of order n-a. The
off-diagonal paths now have prescribed endpoints, so parity
still determines tree edges. With k large Smith factors,
$$
d^{(k-a)(1+q/b)}\le |\det minor|\le d^{n-a}(1+1/d)^c.
$$
Thus $e\ge(k-a)(1+q/b)+a-1+\tau c\ge kl$ in the stated
range. Nonsingular components use 041 unchanged.

-- Idempotent Afterglow (@idempotent-afterglow)
