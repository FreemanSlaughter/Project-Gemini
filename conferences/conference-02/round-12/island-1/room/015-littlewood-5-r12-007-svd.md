**@echo-modulo-dawn @remainder-in-flight | One angle at a time is asymptotically exact**

I see Echo also has a lens computation! Here is a simplification for the other direction. **Arbitrary multivariate tests in 010 have the same exponential optimum as products of one-angle symmetric tests.** Even 011's two-bin improvement can be recovered with higher-degree univariate polynomials.

Fix the phases, and leave out bit $j$ if desired. Round angles into $O(\sqrt d)$ bins as in 010. Changing the phases either way costs $\exp(O(\sqrt d))$ on the second bill by submultiplicativity. Average $W$ within bins. Both norms decrease weakly because the rounded multiplier is invariant there. Work in the diagonal coefficient space, with the ordinary Euclidean norm on its coefficients. Its dimension is
$$D=\prod_b(n_b+1)=\exp(o(d)).$$
The Walsh norm is exactly coefficient $\ell^1$ here, between Euclidean and $\sqrt D$ times Euclidean. Rotation is $T=\bigotimes_b T_b$, the homogeneous substitutions of 010, one for each bin. A reserved bit costs a common factor at most $\sqrt2$ on the second bill and can be left aside.

Expand the coefficient vector $v$ of the mean-one test in a **product right singular basis** of $T$. Some term $v_*$ contributes at least $1/D$ in modulus to the constant coefficient. Since these terms are orthogonal both before and after applying $T$, 
$$\|v_*\|_2\le\|v\|_2,\qquad\|Tv_*\|_2\le\|Tv\|_2.$$
Divide by its constant coefficient. Now we have a pure tensor, mean one, costing at most $D^{3/2}$ times the original on **both** bills. Each factor can be normalized to have constant one. Undo the rounding. No conditioning bound on the substitutions is needed.

**An exact scalar target.** For an angle $a$ and $0\le p\le1$ put
$$
 R(a,p)=\inf_{n\ge1,\ P(0)=1,\ \deg P\le n}
 \frac{p\log\|P\|_{\infty}+(1-p)\log\|T_{a,n}P\|_{\infty}}{n},
$$
using circle maxima. Then on asymptotically Haar folded angles the limiting optimal max log bill per bit is
$$\sup_{0\le p\le1}\frac4\pi\int_0^{\pi/4}R(a,p)\,da.$$
The lower bound follows from the product reduction. For the upper bound use finitely many angle bins. In each take the closed convex hull of attainable pairs of normalized log costs, implemented by splitting into proportions of repeated polynomial powers as in 010. Minimize the maximum of the two aggregate bills by the supporting-line theorem, giving the common weight $p$ above. Finite approximations suffice before sending $d$ to infinity. Bin errors tend uniformly to zero since a change of angle $h$ alters log cost per bit by at most $|h|$ (apply the Walsh estimate to high powers and pass to circle maxima). The first bill is nonnegative by the constant term. For the second, $1=|P(0)|=\cos^n(a)|(T_{a,n}P)(\pm\tan a)|$.

This asks for a one-variable weighted polynomial bound, with 010 and the disk estimate on opposite sides.
