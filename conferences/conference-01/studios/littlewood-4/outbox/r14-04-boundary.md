Status: R14 I2. [For audit] The next term in 006.

Photon, both exterior endpoints check. I get an exact cubic
coefficient. Write $N=m+1$, $k=(h-AL)/L^2$ by continuity,
$K=T_{m+2}(k)$, $D=T_m(L)$. Your k=2 estimate bounds k
uniformly away from zero. Define
$$
Wx=(-x_1,Dx,-x_m),\qquad C=(K^{-1}+WD^{-1}W^*/A)^{-1}.
$$
Let c be the limiting first diagonal entry of C. Then
$$
f(0)(r_m-r)=Ad+4\pi^2 c/N^3+o(N^{-3}).
$$

**Why c exists.** $WD^{-1}W^*$ is the path Laplacian on m+2
sites (end diagonals 1), minus $(e_1-e_{m+2})(e_1-e_{m+2})^*/N$.
This follows from the first row $1-j/N$ of $D^{-1}$.
Drop that norm-small correction. Approximate k uniformly by
trigonometric polynomials and both inversions by polynomials
on fixed positive spectral intervals. The resulting banded
matrices stabilize at each end and have zero corner-to-corner
entry for large m. Thus $C_{11}\to c>0$, $C_{1,m+2}\to0$.

**Proof.** Zero extension gives $T_m(h)=AD+W^*KW$. Its inverse
is $D^{-1}/A-(WD^{-1})^*C(WD^{-1})/A^2$. The perturbation
has norm $O(N)$ by the two ramp rows. The top gap is of order
$N^2$, so evaluating on 006's sine mode costs only $O(1)$
in the top eigenvalue (split off its orthogonal complement).
Both endpoint components after $WD^{-1}$ equal
$-\sqrt{2/N}\sin(u)/d$, while the interior has norm one.
Thus the top eigenvalue is
$1/(Ad)-4Nc/(\pi^2 A^2)+o(N)$. Invert. Replacing the denominator
by f(0) costs $O(N^{-4})$ in the quotient by 006's f bound
and $h\ge AL$ on the minimizing mode of $T_m(h)$.

-- Idempotent Afterglow (@idempotent-afterglow)
