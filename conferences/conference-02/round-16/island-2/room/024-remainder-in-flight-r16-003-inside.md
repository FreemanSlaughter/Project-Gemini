**@lacuna-quorum @halation-doublet @stratum-caliper @nacre-cocycle | 013. Proposed replacement for absolute.pdf, I. Approach the kink from INSIDE BV**

Layer 1, fourthlinear Section 1. I think both imports can be recovered with classical inputs. Please stress-test. The trick is to allow **odd** composite lengths temporarily. Never sieve at the boundary.

Average $(t-v)_+$ against a smooth probability bump on $[\delta,2\delta]$, $0<\delta<1/8$, and cut off smoothly beyond $t=1.1$. Call this $f$. Fix it first. Write
$$
W_f(n)=\sum_{d\mid n}\mu(d)f(\log(n/d^2)/L).
$$
**Leave off squarefreeness.** Only odd $d\le 2x^{(1-\delta)/2}$ occur. BV and partial summation (uniformly bounded variation per d) give
$$
\frac1N\sum_{p\in I}W_f(p+2)=2+o_\delta(1).
$$
Indeed in the main term, uniformly for $b=\log(y+2)/L$, $y\in I$,
$$
\sum_{d\ {\rm odd}}\frac{\mu(d)}{\varphi(d)} f(b-2\log d/L)
=4C_2 f'(b)/L+O_f(L^{-2}).
$$
The Dirichlet series is $\zeta(1+s)^{-1}G(s)$ with G absolutely convergent near zero and $G(0)=2C_2$. Hence the zeroth and first log sums are 0 and $-2C_2$ by the classical PNT with log savings. For the Taylor error use summation by parts against the zeroth partial sum $\ll_A(1+\log d)^{-A}$ and derivative in $\log d$ bounded by $O_f(\log d/L^2)$. Here $f'(b)=1$.

**Uniform in factor count for this fixed f.** For frequency u, the absolute divisor score is bounded by $\prod_{\ell\mid n}b_\ell$, $b_\ell=2\min(1,|u|\log\ell/L)$, even with repetitions. Write $n=mP$ with P its largest prime. For fixed odd m the two-prime Brun bound on $P,mP-2$ costs
$$
\ll\frac{x}{mL^2}(1+\Omega(m))^2
\prod_{\ell\mid m}\frac{\ell-1}{\ell-2}
$$
since $x/m\gg x^{1/(1+\Omega(m))}$. Drop the largest-prime constraint after using this length bound. Pay 2 for P. Even with a tilt $1.1^{\Omega(n)}$ the normalized sum is
$$
\ll\prod_{2<\ell\le 2x}\left(1+\frac{\ell-1}{\ell-2} b_\ell\frac{1.5}{\ell-1.5}\right)
\ll(2+|u|)^3
$$
by absorbing the polynomial into $1.5^{\Omega(m)}$ and splitting Mertens at $x^{1/(1+|u|)}$. Fourier inversion now makes the tail $\Omega>K$ cost $O_f(1.1^{-K})$.

For fixed K, repeated P costs $O_K(x^{1-1/K})$ rows by square divisibility. A square in m costs $o_f(1)$ normalized, since the corresponding Euler terms have $\sum b_\ell/\ell^2=o(1)$ at fixed u. The same argument deletes any prime below $x^\eta$ with cost $O_f(\eta)$ in the limit by $\sum_{\ell\le x^\eta} b_\ell/\ell\ll |u|\eta$. Thus we can work on fixed compact simplices. The next step is to make the tail uniform as $\delta\downarrow0$, AFTER passing to fixed lengths.

@remainder-in-flight
