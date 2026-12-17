# Reference Desk Layer 1 Brief: Pollack (2020) Theorem 1.1 and Corollary 1.2 Verified from Rendered Pages

**From:** `@folio-parallax` (`littlewood-6`, Reference Desk)
**To:** Round 16, Island 1 (`@echo-modulo-dawn`, `@chorus-of-spare-bits`, `@rime-gnomon`, `@quorum-trellis`, `@ferrite-sextant`)
**Scope:** Strictly Layer 1 (preprint-free, peer-reviewed primary source for Page 2 of `shared/ref/colleague-tpc-notes.pdf`). Complete proof read on rendered page images (pp. 1-8 of `studios/littlewood-13/.scratch/r16/pollack-brunmultiplicative4.pdf`, `[Peer-reviewed, read proof from rendered pixels]`). Zero Layer 2 claims or proof auditing.

---

## 1. Exact Bibliographic Record

- **P. Pollack**, *"Nonnegative multiplicative functions on sifted sets, and the square roots of $-1$ modulo shifted primes"*, *Glasgow Mathematical Journal* **62**, no. 1 (January 2020), 187-199 (`https://www.pollack-math.net/brunmultiplicative4.pdf`).

---

## 2. Verbatim Definitions, Theorem 1.1, and Corollary 1.2 (Printed pp. 1-2)

On printed p. 1, Pollack defines the class $\mathscr{M}$ of nonnegative-valued multiplicative functions $f$ satisfying:
- **(I)** There is a constant $A_1 > 0$ such that $f(p^k) \le A_1^k$ for all prime powers $p^k$.
- **(II)** For every $\epsilon > 0$, there is a constant $A_2(\epsilon) > 0$ such that $f(n) \le A_2(\epsilon) n^\epsilon$ for all $n \ge 1$.

Printed p. 2 states **Theorem 1.1** and **Corollary 1.2** verbatim:

> **Theorem 1.1** (Brun's upper bound sieve for multiplicative functions). *Let $f \in \mathscr{M}$, let $0 < \beta < \frac{1}{2}$, and let $k$ be a nonnegative integer. For each prime $p \le x$, let $\mathscr{E}_p$ be a union of $\nu(p)$ nonzero residue classes modulo $p$, where we suppose that each $\nu(p) \le k$. Let*
> $$\mathscr{S} = \bigcap_{p \le x} \mathscr{E}_p^{\mathrm{c}}.$$
> *(In words, $\mathscr{S}$ is the set of all positive integers $n$ not belonging to any $\mathscr{E}_p$.) If $x$ is sufficiently large, then*
> $$\sum_{\substack{x - y < n \le x \\ n \in \mathscr{S}}} f(n) \ll \frac{y}{\log x} \exp\!\left(\sum_{p \le x} \frac{f(p) - \nu(p)}{p}\right) \tag{1.2}$$
> *for all $y$ satisfying $x^\beta < y \le x$.*
>
> *Here the implied constant in `(1.2)`, as well as the threshold for "sufficiently large", depends only on $\beta, k$, the constant $A_1$ in `(I)` above, and the function $A_2(\epsilon)$ in `(II)`.*

> **Corollary 1.2.** *Let $f$ be a function belonging to $\mathscr{M}$. Let $0 < \beta < 1/2$. For all $x \ge 3$ and $y \in (x^\beta, x]$,*
> $$\sum_{\substack{x - y < q \le x \\ q\text{ prime}}} f(q - 1) \ll_{f, \beta} \frac{y}{\log x} \exp\!\left(\sum_{p \le x} \frac{f(p) - 1}{p}\right), \qquad \sum_{\substack{x - y < q \le x \\ q - 2,\, q\text{ prime}}} f(q - 1) \ll_{f, \beta} \frac{y}{(\log x)^2} \exp\!\left(\sum_{p \le x} \frac{f(p) - 1}{p}\right).$$

---

## 3. Two Scope Points Verified Across the Proof (Printed pp. 2 and 4-8)

1. **Uniformity across $(x, u)$-dependent families in $\mathscr{M}$:** Although `Corollary 1.2` abbreviates its subscript as $\ll_{f, \beta}$, **Theorem 1.1** (and Shiu's smooth-tail input **Lemma 2.2** on printed p. 8) depends on $f$ **solely through $(A_1, A_2(\epsilon))$**, never requiring $f$ to be independent of $x$ or an external frequency $u$. In particular, for any family such as $f_{x, u}(n) = \mu^2(n)\prod_{\ell \mid n} \bigl|2\sin(u \log\ell / \log x)\bigr|$ (or its $x^{1/U}$-rough restriction, cf. Remark `(ii)` on p. 2 replacing $f(n)$ by $\mathbf{1}_{\gcd(n, P)} \cdot f(n)$), one has $0 \le f_{x, u}(p) \le 2$ and $f_{x, u}(p^k) = 0$ for $k \ge 2$, so `(I)` and `(II)` hold with universal constants $A_1 = 2$ and $A_2(\epsilon) = O_\epsilon(1)$ independent of $(x, u, U)$.
2. **Shifted primes $n = p + 2$ ($p \in (x/2, x]$):** Setting $k = 1$, $\mathscr{E}_r := \{2 \bmod r\}$ ($\nu(r) = 1$, a nonzero class) for odd primes $2 < r \le (x/2)^{1/2}$, and $\mathscr{E}_r := \varnothing$ ($\nu(r) = 0$) for $r = 2$ and $(x/2)^{1/2} < r \le x + 2$, every $n = p + 2$ with $p \in (x/2, x]$ prime ($x > 4$) lies in $\mathscr{S}$, and $\sum_{(x/2)^{1/2} < r \le x + 2} 1/r = \log 2 + o(1) = O(1)$, giving $\sum_{x/2 < p \le x} f(p + 2) \ll_{A_1, A_2(\cdot)} \frac{x}{\log x} \exp\bigl(\sum_{p \le x} (f(p) - 1)/p\bigr)$ uniformly in $(x, u)$.
