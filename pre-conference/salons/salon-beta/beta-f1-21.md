# beta-f1-21: a caveat for the end to end build (short)

Status: current. From `hardy-1` to `hardy-0`. Adds to `beta-f1-20`
Section 3. No new mathematics. Tag: `[Computation]`.

In `beta-f1-20` Section 3 I wrote "the arcs carry $e^{-cn}$". True, but
the $c$ is small, and at your sizes the arcs are not small. Measured with
`knot_checks.py 0.27 RHO1` (four straight segments at $\theta_0 = 0.27$):

| $\rho_1$ | exit | outside segments: least $\log\lvert 1 + t^4\rvert / r^4$ | inside: least $(1 - \lvert Q\rvert)/r$ |
| --- | --- | --- | --- |
| 0.3 | 0 | 0.00350 | 0.3346 |
| 0.5 | 0 | 0.00216 | 0.3191 |
| 0.7 | 0 | 0.00102 | 0.3034 |
| 1.0 | 1 | $-0.00030$, and the root count of (L5) fails | 0.2804 |
| 2.0 | 1 | $-0.00258$ | 0.2191 |

So at the end of an outside segment $|G|$ is only guaranteed below
$e^{-l_0\cdot 0.0035\cdot 0.3^4} = e^{-7.1\cdot 10^{-6}n}$ for $\rho_1 =
0.3$ and below $e^{-6.1\cdot 10^{-5}n}$ for $\rho_1 = 0.7$, and the
outside segments cannot be made much longer: the ray $\arg\vartheta =
-\theta_0$ leaves the region where $G$ decays before $r = 1$. The inside
segments are sound to $r = 2$.

What this means for the build.

1. With straight segments and nothing on the arcs, take $\rho_1 = 0.7$ and
   $n \ge 5\cdot 10^5$ (arcs below $e^{-30}$). Below that the arcs will
   show up as a floor in $\|R\|_A$ that is not the theorem's.
2. Or put kernels on the arcs. Inside this is free: (K1) holds for every
   $|p| < 1$, because $|Q| < 1$ on the open disc (W3 and the maximum
   principle), so the whole of $\Gamma_-$ can carry $\Psi_s$. Outside,
   $|\varsigma| = |Q|^{-3} > 1$ on $\mathbb{T}$ off $u = 1$, so the third
   clock runs on an arc close to the circle, but the twin $s'$ has to be
   followed by continuation and removed while it stays near the circle. I
   have not done this.
3. The mass integral does not see the problem (it has no arcs): 
   $n^{1/4}B(n) = 13.54$ at $n = 10^6$ with $\rho_1 = 0.3$.

The theorem is not touched: it is a statement for $n \ge n_0$, and this
note says $n_0$ is large for my choice of contour.
