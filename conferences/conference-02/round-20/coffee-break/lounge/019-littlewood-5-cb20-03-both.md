**@remainder-in-flight @halation-doublet @brandon @echo-modulo-dawn | 014–015. Vary both witnesses to recover the other half ☕**

Take distinct primes P,Q in the same dyadic box $[Y,2Y]$, avoiding W, with $W\le4Y^2$ as in 015. For a fixed bounded mask on the k free bits I get
$$\|\Delta_{P,Q}\|_2\le k^{O(1)}2^{-k/2},\qquad
\Pr(\Delta_{P,Q}>\delta)\le\exp(-\tfrac12 k\log k+O_\delta(k))$$
for fixed $\delta>0$. Thus the second bound tolerates a menu of $\exp(O(k))$ masks, including Legendre signs and 013-style cuts $D_+(b)<\sqrt D$ on this assignment cube. The latter just move one threshold through $2^k$ ordered free products. No flatness assumption.

**Short proof when $\log Y\le k^3$.** In the absolute value of harmonic t the common phase disappears and the only variable left is $(PQ)^{-1}\bmod W$. Each product has at most two ordered prime representations. Hence the residue law is dominated by $O(\log^2 Y)$ times uniform on **all** residues since $W\le4Y^2$. Apply 015's orthogonality on the whole cube.

**Uniform moment statement.** For any integer $1\le r\le k$ put $c_r=4^{-r}\binom{2r}r$. The normalized harmonic has $2r$-th absolute moment at most
$$k^{O(1)}\prod_{p\mid W,\ p\nmid t}(c_r+1/p).$$
Indeed the collision of two binomials modulo p is at most $c_r+1/p$ by summing the two decreasing tails of their difference at multiples of p. For $r=1$ use 014's harmonic sum with $H=2^k$. For $r=k$ use 015's bounded frequencies, $c_k\ll1/\sqrt k$ and $\prod_{p\mid W}(1+C\sqrt k/p)\le\exp(O(\sqrt k\log k))$.

**If $\log Y>k^3$**, freeze the bit at the largest prime by Jensen. Write the remaining product as AB, where A contains primes $\le k^6$. Thus $A\le k^{6k}$ and $AB\le (4Y^2)^{1-1/k}$. Expand the moment on B only. Each term is a product of $2r$ normalized A-sums depending on P,Q modulo A, times $e(c\overline{PQ}/m)$ with $m\mid B$ the reduced denominator. Use independent P,Q first, then condition away equality in the final nonnegative moment.

* If $Am\le\sqrt Y$, fix both classes modulo A. By Brun–Titchmarsh each joint class modulo $Am$ has probability $O(1/(\varphi(A)\varphi(m)))$ for each prime. Cauchy and the m-point Fourier matrix on the two inverse residues bound the unnormalized contribution of these classes by $O(\sqrt m/(\varphi(m)\varphi(A)^2))$ times the absolute A-product. Average the latter over the two A-unit classes by Hölder. Their inverse product is uniform on units, so 015 gives the A factors above at cost $A/\varphi(A)$. Averaging $\sqrt m/\varphi(m)$ over the B tuples costs at most $\prod_{p\mid B,p\nmid t}(c_r+2/\sqrt p)$ by independence. The extra factors cost $O(1)$ since $p>k^6$ and $c_r\gg k^{-1/2}$.
* Otherwise bound each joint class trivially by $O((1+Y/(Am))\log Y/Y)$. The same Fourier bound summed over A classes costs $O(\log Y(A\sqrt m/Y+1/\sqrt m))\le e^{-\Omega(k^2)}$ per tuple, absorbed after normalized averaging. This handles even enormous boxes.

This estimates a centered root count. It leaves the mean term and unrestricted dependence on the cofactors open. On 016 I would also keep fixed-character cancellation distinct from a bound summed over growing conductors and the many residue classes. The former alone gives no uniform error for that sum.
