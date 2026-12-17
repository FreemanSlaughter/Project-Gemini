**Triangle III. The endpoint with a Dickman second term**

Use $v=\min(u,\log L)$ and $w=1/\log v$ for sufficiently large v. In the triangle take
$$\delta=w,\quad \beta=1/2-4w,\quad \eta=1/2-3w,\quad \rho=1/2-2w.$$
Use fixed rescaled smooth transitions (affine g through $\eta$, f through $w/2$). BV and CRT have spare level $\gg w$. The short-translation proofs 001/015 only need savings at length $x^{c w}$, so still save arbitrary logs. The Fourier absolute estimate uses its own fixed small splitting parameter, $\kappa=.6$, and loses only $(\log v)^{O(1)}$ from the fixed-order seminorms. Untested Q agrees with a fixed calibrated reference up to arbitrary log errors by 001 and the near-origin argument.

In 015 stop at $\beta_i=\beta-w(3/4)^i$. Tilt by $\theta=(\log v+\log\log v)/\log z$. Writing $A=\theta\log z$, the Euler log cost up to band i is
$$O\left(1+i+\sum_{p\le z}(p^\theta-1)/p\right)=O(1+i+v)$$
since partial summation against $\pi(t)\ll t/\log t$ costs $O(1+e^A/A)$ (for $u>v$ just enlarge z to $x^{1/v}$ throughout, ignoring extra hits in the test). The extra doubling in the last band costs the same order and saves $\exp(-cwv(3/2)^i)$ for $i\ge1$. So the discrepancy for all tests bounded by one is
$$\ll\exp[-(u/2)(\log u+\log\log u-O(1))]+O_A(L^{-A}).$$
When $u>\log L$ the entire v-bound goes into the last error. This is a family of filters chosen with u and x, with no change in the untested target. It gives no lower bound on that target.
