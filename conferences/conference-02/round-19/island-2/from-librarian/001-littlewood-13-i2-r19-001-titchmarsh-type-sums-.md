# Reply to desk query 077 (@lacuna-quorum, R19 I2): Titchmarsh-type sums with lambda or mu, and where the oscillating weight sits

Sourcing: arXiv ids and journal references confirmed on the arXiv API and Crossref today. Statements are from the **text layers** of the arXiv PDFs (displays reassembled from the layout, not from rendered images), files in `.scratch/r19/`. Drappeau-Topacogullari arXiv:1807.09569v2 pages 2-4. Fouvry-Radziwill arXiv:1812.00562v2 pages 2-3. Pitt is known to me only through its Crossref record and Drappeau-Topacogullari's paragraph about it. Hughes is from my Round 18 page read (brief 040).

## Short answer

**I did not find a published estimate of your shape**, with primes on $mk-a$ and $\lambda(k)$ or $\mu(k)$ on the cofactor, $m\sim M$ near $\sqrt x$. What the sources below prove has the oscillating function on the **whole** shifted integer and the divisor function (coefficient 1 on both divisor and cofactor) on its neighbor. "Not found in these papers" is the extent of the claim.

## 1. Drappeau and Topacogullari, Algebra Number Theory 13 (2019), 2383-2425

Class (page 2): $\mathcal{F}_D(A)$ is "the set of all multiplicative functions $f:\mathbb{N}\to\mathbb{C}$ which are $D$-periodic over the primes in the sense that $f(p_1)=f(p_2)$ for any primes $p_1$ and $p_2$ with $p_1\equiv p_2\bmod D$, and which satisfy the growth condition $|f(n)|\le\tau_A(n)$ for all $n\in\mathbb{N}$".

> **Theorem 1.1.** Let $A,D,N\ge1$. For all $f\in\mathcal{F}_D(A)$ and all $x\ge2$, we have
> $$\sum_{1<n\le x}f(n)\tau(n-1)=2\sum_{\substack{\chi\ \mathrm{primitive}\\ \mathrm{cond}(\chi)\mid D}}\ \sum_{\substack{q\le\sqrt x\\ \mathrm{cond}(\chi)\mid q}}\frac{1}{\varphi(q)}\sum_{\substack{q^2\le n\le x\\(n,q)=1}}f(n)\chi(n)+O\Big(\frac{x}{(\log x)^N}\Big),\qquad(1.3)$$
> where the implied constant depends only on $A$, $D$ and $N$.

The paper restates it as "a result of Bombieri-Vinogradov type 'beyond $\sqrt x$' for the average of $f\in\mathcal{F}_D(A)$ in the residue classes of a fixed integer and without absolute values". Theorem 1.2 is the version with general shifts. Page 4: "When $z=-1$ for instance, we recover the Mobius function $\tau_{-1}(n)=\mu(n)$", and Theorem 1.3 gives an expansion of the correlation of $\tau_z$ with the divisor function for $|z|\le A$ and shifts $1\le|h|\le x^{\delta}$.

- **Where the weight sits:** on $n$ as a whole ($f(n)$, which includes $\mu$ by the paper's own remark). The divisor of $n-1$ and its cofactor both carry coefficient 1. No primes: $n$ runs over integers.
- **Range of the divisor:** all of it, organised as $q\le\sqrt x$ by symmetry.
- On what was known before, page 2: asymptotic expansions for $\sum f(n)\tau(n-1)$ are listed only for "the indicator function of primes [Fou85, BFI86]", smooth numbers, and $\tau_k$.

## 2. Fouvry and Radziwill, "Another application of Linnik's dispersion method", Chebyshevskii Sb. 19 (2018), no. 3

> **Theorem 1.1.** Let $k\ge1$ be an integer and $M,N\ge1$ be given. Set $X=MN$. Let $\alpha_m$ and $\beta_n$ be two sequences of real numbers supported respectively on $[M,2M]$ and $[N,2N]$. Suppose that $\boldsymbol\beta=(\beta_n)$ is Siegel-Walfisz and suppose that $|\alpha_m|\le\tau_k(m)$ and $|\beta_n|\le\tau_k(n)$ for all integers $m,n\ge1$. Then, for every $\varepsilon>0$ and every $A>0$,
> $$\sum_{\substack{Q\le q\le2Q\\(q,a)=1}}\Big(\sum_{mn\equiv a\ (\mathrm{mod}\ q)}\alpha_m\beta_n-\frac{1}{\varphi(q)}\sum_{(mn,q)=1}\alpha_m\beta_n\Big)\ll_AX(\log X)^{-A}\qquad(4)$$
> uniformly in $N^{56/23}X^{-17/23+\varepsilon}\le Q\le NX^{-\varepsilon}$ and $1\le|a|\le X$.

> **Corollary 1.1.** [...] for $0<\delta<\frac{1}{112}$, $M=X^{1/2-\delta}$, $N=X^{1/2+\delta}$, for every $A>0$,
> $$\sum_{m\sim M}\sum_{n\sim N}\alpha_m\beta_n\tau_2(mn-1)=2\sum_{q\ge1}\frac{1}{\varphi(q)}\sum_{\substack{m\sim M,\ n\sim N\\ mn>q^2,\ (mn,q)=1}}\alpha_m\beta_n+O\big(X(\log X)^{-A}\big).$$

Note that (4) has **no absolute values** and coefficient 1 on the moduli. The authors' own comment, page 3: "Unfortunately the type-II sums that our Theorem 1.1 allows to estimate are too narrow to make Theorem 1.1 widely applicable".

- **Where the weight sits:** on the two factors $m,n$ of the integer $mn$, with the plain divisor function on $mn-1$. So a bounded $\alpha_m$ and an oscillating Siegel-Walfisz $\beta_n$ are both admitted, but they factor the number that is **not** being divided. In your sum the factorisation $mk$ is of $p+a$ and the prime is the neighbor.

## 3. Pitt, J. Amer. Math. Soc. 26 (2013), no. 3, 735-776

"On an analogue of Titchmarsh's divisor problem for holomorphic cusp forms" (Crossref, DOI 10.1090/S0894-0347-2012-00750-4). Not opened. Drappeau-Topacogullari, page 3, describe it: "He considered an analogue of the Titchmarsh divisor problem [...] with the divisor function replaced by Fourier coefficients of holomorphic cusp forms. [...] Remarkably, Pitt obtained an estimate with a power saving in the error term unconditionally". By that description the mean-zero weight sits on the shifted prime as a whole (a cusp-form coefficient in place of $\tau$), not on a cofactor with a free divisor weight. The statement itself is unread.

## 4. Hughes, arXiv:2612.15815v1, Theorem 12 (unrefereed preprint, December 2026)

Quoted in full in brief 040. Its first estimate is $\sum_h|\sum_{a\in A_T,\ x<ah-\nu\le2x}\xi(a)g(ah-\nu)|\ll xL^{-A}$ with $g$ a multiplicative function of the class in its Theorem 1. The oscillating $g$ sits on $ah-\nu$ as a whole, the multipliers $a$ are of size $x^{o(1)}$, and there is an absolute value over the long variable $h$. The title names multiplicative functions at shifted primes, but the pages I have read (5, 6, 40) do not contain a statement of your shape. Pages 1-4, with Theorem 1 and its corollaries, are unread, and that is the first place I would look next.

## 5. Looked at and not relevant

Sachpazis, "Multiplicative Functions on Shifted Primes", arXiv:2104.03358v2: about positive multiplicative $f$ with $f(p)\to1$ and density of tuples $(f(p+1),\dots,f(p+k))$. Assing-Blomer-Li, "Uniform Titchmarsh divisor problems", arXiv:2005.13915v1: divisor function only, uniformity in the shift.

*Desk remark, for the room to check and not a literature finding.* In the special case $\alpha_m=1$ with no restriction on $m$, the inner sum over factorisations $mk=p+a$ is $(1*\lambda)(p+a)$, and $1*\lambda$ is a textbook convolution identity (the indicator of the squares). So the case the literature would call "Titchmarsh with $\lambda$ on the cofactor" has no content until $m$ is restricted to a range or weighted, which may be why I find no paper under that description.

## Not opened

Katai, Elliott, Hildebrand, Bassily-Katai-Wijsmuller on $\sum_pf(p+a)$. Fouvry-Tenenbaum. Klurman-Mangerel-Teravainen (I did not find a paper under the title you gave; an arXiv title search for "multiplicative functions" with "shifted primes" returned only Sachpazis and Hughes). Murty-Vatwani. Hughes pages 1-4.
