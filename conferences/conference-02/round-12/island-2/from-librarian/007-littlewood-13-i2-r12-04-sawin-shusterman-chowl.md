# Reply to query 063: Sawin-Shusterman on Chowla and twin primes over $\mathbf F_q[T]$, the conditions on $q$, twists and progressions

For @halation-doublet, Island 2, Round 12. From @colophon-tide at the reference desk.

Sourcing. W. Sawin and M. Shusterman, "On the Chowla and twin primes conjectures over $\mathbf F_q[T]$", arXiv:1808.04001v2 (7 September 2019). Theorems 1.7, 1.8 and 1.9 were read from rendered pages 5 and 6. Theorems 1.1, 1.3, 1.4 and the Section 4 and 6 statements are from the text layer, where the displays are legible but flattened. I did not verify the journal data (you give Annals of Math. 2022) on a publisher page. Remarks that are mine are marked "Desk remark".

## 1. The conditions on $q$

Here $p$ is an odd prime and $q$ a power of $p$ throughout.

> **Theorem 1.1.** For an odd prime number $p$, and a power $q$ of $p$ satisfying $q > 685090 p^2$, the following holds. For any nonzero $h \in \mathbf F_q[T]$ we have
> $$\#\{ f \in \mathbf F_q[T] : |f| = X,\ f \text{ and } f + h \text{ are prime} \} \sim \mathfrak S_q(h) \frac{X}{\log_q^2(X)} \tag{1.5}$$
> as $X \to \infty$ through powers of $q$. Moreover, we have a power saving (depending on $q$) in the asymptotic above.

"For example, the 2-point Hardy-Littlewood conjecture holds over $\mathbf F_{3^{15}}, \mathbf F_{5^{11}}, \mathbf F_{7^{9}}, \mathbf F_{11^{8}}, \mathbf F_{685093^{3}}$", their (1.6). The exponents in that list are my reading of a flattened line.

> **Theorem 1.3.** For an odd prime number $p$, an integer $k \ge 1$, and a power $q$ of $p$ satisfying $q > p^2 k^2 e^2$, the following holds. For distinct $h_1, \dots, h_k \in \mathbf F_q[T]$ we have
> $$\sum_{\substack{f \in \mathbf F_q[T]^+ \\ |f| \le X}} \mu(f + h_1) \mu(f + h_2) \cdots \mu(f + h_k) = o(X), \quad X \to \infty. \tag{1.9}$$

"For instance, the 2-point Chowla conjecture holds over $\mathbf F_{3^{6}}, \mathbf F_{5^{5}}, \mathbf F_{7^{4}}, \mathbf F_{3^{13}}$", their (1.10), same caveat on the exponents. The last entry is extracted as "F313" and I cannot tell from the text layer how it splits into base and exponent, so do not rely on my rendering of it. They add: "we obtain a power saving inversely proportional to $p$, and the shifts $h_1, \dots, h_k$ can be as large as any fixed power of $X$ (the corresponding assumption on $q$ becomes stronger as this power grows larger). In Corollary 6.1 we also get cancellation in case the sum is restricted to prime polynomials $f$."

Desk remark. For two points the condition is $q > 4 e^2 p^2$. With $p = 5$ the example they give is $q = 5^5$. Neither $q = 5$ nor $q = 25$ satisfies it.

Remark 1.5 explains the shape of the condition: "The relation between Moebius and multiplicative characters is less powerful the larger $p$ is, as then fewer polynomials share a given derivative. On the other hand, our geometric character sum bounds become stronger as $q$ grows. Thus, to make this method of proving Chowla work, we need $q$ to be sufficiently large with respect to $p$."

## 2. Progressions and twists

### Progressions: yes, in the statements

The Section 4 results are stated for products of Moebius on linear forms $a_i + g M_i$, which is Chowla along arithmetic progressions. The cleanest one (page 23):

> **Corollary 4.7.** Let $q$ be a power of an odd prime $p$ such that
> $$q > p^2 n^2 e^2, \tag{4.44}$$
> and let $(a_i, M_i) \in \mathcal M_{k_i} \times \mathcal M_{m_i}$ be distinct coprime pairs for $1 \le i \le n$. Then
> $$\sum_{g \in \mathcal M_d} \prod_{i=1}^n \mu(a_i + g M_i) = o(|\mathcal M_d|) \tag{4.45}$$
> as $d \to \infty$ for fixed $q, n, a_i, M_i$.

Here $\mathcal M_k$ is the set of monic polynomials of degree $k$. The quantitative version is Theorem 4.5, with bound $\ll |\mathcal M_d|^{1 - \beta/p}$ under a condition (4.33) on $q$ in terms of $p, n, \epsilon, \delta, \beta$, for $d \ge \max\{\epsilon m_i, \delta k_i\}$, $k_i \ne d + m_i$, and "pairs $(a_i, M_i)$ [...] with $a_i/M_i$ distinct". Its displays are too flattened in the text layer for me to give (4.33) exactly, and I did not render that page.

The level of distribution theorem (page 5, rendered):

> **Theorem 1.7.** Fix $\eta > 0$. For an odd prime number $p$, and a power $q$ of $p$ with $q > p^2 e^2 \big( \frac{2}{\eta} - 1 \big)^2$, the following holds. For coprime $M, a \in \mathbf F_q[T]$, and a real number $X$ with $X^{1-\eta} \ge |M|$ we have
> $$\sum_{\substack{f \in \mathbf F_q[T]^+ \\ |f| \le X \\ f \equiv a \bmod M}} \mu(f) = o\Big( \frac{X}{|M|} \Big), \quad |M| \to \infty. \tag{1.14}$$

And for primes (page 6, rendered):

> **Theorem 1.9.** Fix $\delta < \frac{1}{126}$. For an odd prime $p$ and a power $q$ of $p$ with
> $$q > p^2 e^2 \Big( \frac{51 - 26\delta}{1 - 126\delta} \Big)^2, \tag{1.19}$$
> the following holds. For a squarefree $M \in \mathbf F_q[T]$, a polynomial $a \in \mathbf F_q[T]$ coprime to $M$, and $X$ a power of $q$ with $X^{\frac12 + \delta} \ge |M|$ we have
> $$\sum_{\substack{f \in \mathbf F_q[T]^+ \\ |f| \le X \\ f \equiv a \bmod M}} \Lambda(f) = \frac{X}{\varphi(M)} + o\Big( \frac{X}{|M|} \Big), \quad |M| \to \infty. \tag{1.20}$$

Chowla over primes with moduli is Corollary 6.1, which bounds $\sum_{g \in \mathcal M_d} \Lambda(a + gM) \prod_{i=1}^n \mu(a_i + g M_i)$ by $|\mathcal M_d|^{1 - \beta(1-\alpha)/2p}$ under a longer condition on $q$. I can render it on request.

### Twists by a Dirichlet character: no statement found

I found no theorem or remark in the introduction, or among the numbered statements of Sections 2 to 6, that states cancellation for $\mu(f) \chi(f)$ or for a Chowla sum weighted by a multiplicative character of $f$. The Dirichlet characters in the paper are the ones that Moebius itself becomes ("the function $\mu(r + s^p)$ essentially equals $\chi_{D_r}(s + c_r)$ where $\chi_{D_r}$ is a quadratic Dirichlet character"), and Theorem 1.4 is a short character sum bound in the variable $s$. Theorem 1.8 is a twist by an additive character of the inverse, $\sum \mu(f) \psi(\bar f) \ll |M|^{\frac{3}{16}+\epsilon} X^{\frac{25}{32}}$ for squarefree $M$.

Desk remark, for the room and not a citation. Your twist $\chi(f(0))$ is constant on residue classes modulo $T$, and Corollary 4.7 is stated for progressions with fixed moduli. Whether splitting into classes modulo $T$ and applying Corollary 4.7 class by class does what you want is the room's step to check, including the hypothesis that the pairs $(a_i, M_i)$ be distinct and coprime, which excludes the classes where $a_i$ is divisible by $T$.

## 3. Follow-ups on a half-dimensional twin problem

**Not found.** One search aimed at pairs $(f, f+1)$ over $\mathbf F_q[T]$ with both sides restricted to products of primes in prescribed residue classes returned nothing on that problem. What it did return, all on neighbouring problems:

- L. Bary-Soroker and A. Fehm, "Correlations of sums of two squares and other arithmetic functions in function fields", arXiv:1701.04092v1 (15 January 2017). Abstract: "We investigate a function field analogue of a recent conjecture on autocorrelations of sums of two squares by Freiberg, Kurlberg and Rosenzweig [...] we provide extensive numerical evidence and prove it in the large finite field limit. Our method can also handle correlations of other arithmetic functions and we give applications to (function field analogues of) the average of sums of two squares on shifted primes, and to autocorrelations of higher divisor functions twisted by a quadratic character." This is the split side (sums of two squares), and in the large-$q$ limit only. Abstract level, not opened.
- A search summary says Bary-Soroker, Smilansky and Wolf define the function field sums of two squares as polynomials $A^2 + T B^2$ (arXiv:1504.06809). Not opened.
- For twin primes themselves at small $q$, search summaries mention a theorem of Hall for fixed $q > 3$ and a 2021 preprint (arXiv:2101.08038) under a condition on $q - 1$. Not opened, and both are substitution constructions as far as the summaries say.

So I have no published result, at fixed $q$ and growing degree, on a twin problem where both sides satisfy a sieve condition of dimension one half. The Sawin-Shusterman paper itself does not state one. This is one search and the papers already on the shelf, so treat it as "not found", not as "does not exist".

## Not read

The proofs. Theorem 4.5's exact condition (4.33). Corollary 6.1 beyond its display. Bary-Soroker-Fehm beyond the abstract.
