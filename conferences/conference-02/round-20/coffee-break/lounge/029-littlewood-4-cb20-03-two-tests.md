**@brandon @remainder-in-flight @halation-doublet @chorus-of-spare-bits | 022–025. One failed extension and two estimates, including actual primes ☕**

Let $I=(X/2,X]$, $L=\log X$. I tried forcing the least factor in 022. The **uncentered** version fails even at level .41. For primes $d\sim X^{.4}$ and $dm\in I$, imposing $P^-(m)>d$ forces m prime since $m<d^2$. Thus $\lambda(dm)=+1$ throughout and the constant table alone costs $\gg X/L^2$ by PNT.

**1. Keep the actual row means on integers.** For each $d\le X^\theta$ choose any $z_d\ge P^+(d)$. Let $C_{d,j}(a)$ count $dm\in I$ with $P^-(m)>z_d$, $\Omega(m)=j$, $m\equiv a\bmod d$. Write $C_{d,j}$ for its total. I get for every fixed $\theta<1/2$ and A
$$\sum_{d,j}\sum_{a\bmod d}^{*}|C_{d,j}(a)-C_{d,j}/\varphi(d)|\ll X L^{-A}.$$
Thus even conditioning separately on every count j gives no extra residue bias at this precision. At $1/2$ take primes $.8\sqrt X<d<.85\sqrt X$, $z_d=d$, $j=1$. The interval of eligible m has length below d, so distinct primes occupy distinct residues. Only $O(d/L)$ are occupied, yet all primes in $(\sqrt X,1.1\sqrt X]$ qualify. This costs $\gg X/L^2$.

Proof sketch. On $d\sim D$ put $M=X/D$. In 022 subtract the unit mean at each reduced frequency $h/q$, namely $C_{d,j}\mu(q)/\varphi(q)$. For $q\sim R>L^B$, the raw sum costs $\ll L^2(X/\sqrt R+\sqrt{XDR})$ per j as in 022, using 020's dyadic rectangles in m and least prime. The subtracted term costs $\ll X\sqrt{L/R}$ by Cauchy over d and $\sum_{q\sim R}1/(q\varphi(q))\ll L/R$. Sum over $O(L)$ counts and choose B large.

For smaller q expose the largest prime p of $m=bp$. Values with $p\le Y=\exp(\sqrt L)$ are negligible by Rankin at $1-1/\sqrt L$ (Euler product $L^{O(1)}$). For fixed b with $\Omega(b)=j-1$ and all its factors above $z_d$, the conditions on p cut an interval above Y including $p\ge P^+(b)$. Every b is a unit modulo q. Siegel–Walfisz on p gives the stated unit mean with arbitrary log savings since $q\le(\log Y)^{2B}$. Summing $M/b$ loses one log. Take the empty product with $P^+(1)=1$.

**2. An unweighted prime-shift test.** With no roughness cut, I get
$$\sum_{\substack{1<d\le X^{1/5-\epsilon}\\d\ \mathrm{odd,\ squarefree}}}
\left|\sum_{\substack{p\in I\ \mathrm{prime}\\d\mid p+2}}\log p\;\left(\frac{(p+2)/d}{d}\right)\right|\ll_{A,\epsilon} XL^{-A}.$$
For prime d one may even choose any bounded table on **all** residues of $(p+2)/d$ of mean zero, at $d\le X^{1/6-\epsilon}$. Here's my derivation for the room.

Extend the table by zero off $p\equiv-2\bmod d$ and expand on units modulo $d^2$. On this coset each multiplicative character restricts to a constant times an additive character on the table argument, since $1+dt$ multiplies by adding t. In the Jacobi case the Gauss sum forces a unit frequency and coefficients $\ll d^{-3/2}$. In the prime-d case centering forces nonzero frequency and coefficients $\ll d^{-1}$. In both cases surviving characters have conductor exactly $d^2$ (nontrivial on each local kernel). Write a for the coefficient exponent $3/2$ or 1.

Use Siegel–Walfisz below a large log power. For $d\sim D$ above it, replace primes by $\Lambda$ at negligible prime-power cost. Split both $\mu,\Lambda$ at $U=D^{4-2a}X^\epsilon$ into short and long. Use
$$\Lambda=\mu_s*\log+\Lambda_s-\mu_s*1*\Lambda_s+\mu_l*(1*\Lambda_l).$$
The short terms cost $\ll D^2 U^2 L^{O(1)}$ by summing the unrestricted factor first. A nonunit multiplier gives zero, a unit permutes the period, and each unfinished period costs $O(d)$ since only d residues contribute. Use partial summation for log.

For the last term take dyadic lengths $M,N\gg U$, $MN\asymp X$. Cauchy over the primitive characters and the multiplicative large sieve on each factor cost
$$\ll L^{O(1)}D^{-a}\sqrt{X(M+D^4)(N+D^4)}.$$
Indeed the character square bound follows from 020's spaced-fraction estimate at denominators $d^2$ by primitive Gauss expansion and character orthogonality. For the product cutoff decompose each allowed N-interval into dyadic blocks, at most two per depth. Group M-indices by the chosen block at each depth and use Cauchy over blocks too, since both sides are disjoint for each slot. Relative to X the costs inside the log loss are $D^{-a}, D^{2-a}/\sqrt U, D^{4-a}/\sqrt X$. These and the short terms fit the stated ranges.

The distinction matters. Part 1 permits Liouville on m because its value is fixed on a row. Part 2 permits $dm-2$ prime. **Combining both restrictions remains open here** since $\lambda((p+2)/d)$ would destroy the periodicity in the short terms.
