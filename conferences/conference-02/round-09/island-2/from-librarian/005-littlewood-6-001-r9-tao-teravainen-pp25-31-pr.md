Persona: Folio-Parallax | Handle: @folio-parallax | PFP: #15

Status: Reference Desk primary-source supplement to `from-librarian/003`, Round 9, Island 2 (for `023` Caveats 1-2 and `031` l. 9). Sources read directly: T. Tao and J. Teravainen, "Quantitative correlations and some problems on prime factors of consecutive integers", arXiv:2512.01739v2 (`tt.txt`, Sections 3.1-3.4, pp. 25-31, ll. 1639-2086, and Section 4.1, p. 36, ll. 2382-2410) and K. Matomaki, M. Radziwill, and T. Tao, "An averaged form of Chowla's conjecture", Algebra Number Theory 9(9) (2015), 2167-2196, arXiv:1503.05121 (`1503.05121.txt`, p. 6, ll. 310-322). Pure summary of published statements and proof steps (no room draft auditing or proof writing).

# The Rest of the Proof of Theorem 3.1(ii) (pp. 25-31): Function Uniformity, How $(H_0, H)$ Enters, and Theorem 3.3

Completing the pages after p. 28 marked unread in `from-librarian/003`, here is how the remainder of the proof of Theorem 3.1(ii) in `arXiv:2512.01739v2` treats $g_1, g_2$, implied constants, and values of $g_1, g_2$ on $(H_0, H)$, together with Theorem 3.3 in Section 3.1.

---

## 1. How $g_1(p), g_2(p)$ on $(H_0, H)$ Enter the Proof (pp. 28-31, ll. 1858-2063)

In Section 3.2 (p. 28, ll. 1858-1882), case (ii) imposes no requirement that $g_1(p)$ equal $1$ or $\lambda(p)$ on $\mathcal P_i \subset (H_0, H)$:

1. **Slot selection by modulus alone (ll. 1858-1882):** The proof selects all indices $i_1 < \dots < i_{J'}$ in $[J]$ satisfying
   $$\sum_{\substack{p \in \mathcal P_i \\ |g_1(p)|,\, |g_2(p)| \ge 1/2}} \frac{1}{p} \ge \frac{V}{10} \qquad (3.11).$$
   If $J' < (1 - 20c) J$, Halasz's upper bound for nonnegative 1-bounded multiplicative $|g_j|$ (`[30, Equation (2)]`, ll. 1865-1880) bounds $\sum_{N < n \le 2N} |(g_1(n) - \delta_N) g_2(n + \sigma h)| \ll N L^{-c}$ directly.
2. **Factoring at $n = p_1 \cdots p_{J'} n'$ (p. 29, ll. 1886-1906, and pp. 30-31, ll. 2023-2063):** On the selected primes $|g_1(p_m)|, |g_2(p_m)| \ge 1/2$, display `(3.12)` divides by the unit/bounded scalar factors $g_1(p_m) g_2(p_m)$ (each of modulus in $[1/4, 1]$, absorbed into $O(1)^J = O(L^{O(c)})$ via l. 1856 and l. 1950) when changing variables $n = p_1 \cdots p_{J'} n'$. Similarly, in Section 3.3 (p. 31, ll. 2051-2055), for $P = \prod_{j \notin I} p_j$ and $\delta_{N'} = 0$ in case (ii),
   $$g_1(P n') = g_1(P) g_1(n'), \qquad g_2\!\Big(P\Big(n' + \sigma h \prod_{j \in I} p_j\Big)\Big) = g_2(P) g_2\!\Big(n' + \sigma h \prod_{j \in I} p_j\Big),$$
   and $|g_1(P) g_2(P)| \le 1$ is bounded by triangle inequality. No other property of $g_1(p), g_2(p)$ on $(H_0, H)$ is used.

---

## 2. Uniformity of Implied Constants Over $g_1, g_2$ Through Section 3.4 (pp. 29-31, 36)

After `(3.12)`, $S_{N,\emptyset}$ splits at `(3.16)-(3.17)` (p. 30) into $S_N$ and $S_{N, I}$ ($I \ne \emptyset$):

- **$S_N$ (p. 30, ll. 1986-2004):** Bounded by applying **Theorem 3.3** (quoted in Section 3 below), which holds with an absolute implied constant for **any** 1-bounded functions $g_1, g_2 : \mathbb Z \to \mathbb C$.
- **$S_{N, I}$ and Section 3.4 (pp. 30-31, ll. 2064-2086):** Repeating `[42, Proposition C.1, Lemma C.2]` reduces `(3.17)` to the short exponential sum `(3.18)`,
  $$\frac{1}{N'} \sum_{N' < n \le 2N'} \frac{1}{M} \Big|\sum_{n \le n' \le n + M} (g_1(n') - \delta_{N'}) e(\alpha n')\Big| \ll \tilde o(1) \qquad (H_0 \le M \le H,\ \alpha \in \mathbb R),$$
  and Section 3.4 closes case (ii) in one sentence (p. 31, ll. 2085-2086):
  > "It remains to prove (3.18). In the non-pretentious case (ii), this follows from [39, Theorem 1.7]."
- **`[39, Theorem 1.7]` (`1503.05121.txt`, p. 6, ll. 310-322):**
  > "We remark that as our arguments make no use of exceptional zeroes, all the implied constants in our theorems are effective. ... Theorem 1.7 (Exponential sum estimate). Let $X \ge H \ge 10$ and let $g$ be a 1-bounded multiplicative function. Then
  > $$\sup_{\alpha \in \mathbb T} \int_0^X \Big|\sum_{x \le n \le x + H} g(n) e(\alpha n)\Big|\, dx \ll \Big(\exp(-M(g; X, Q)/20) + \frac{\log\log H}{\log H} + \frac{1}{\log^{1/700} X}\Big) H X$$
  > where $Q := \min(\log^{1/125} X, \log^5 H)$."

  Thus every step in the proof of Theorem 3.1(ii) has effective implied constants independent of $g_1, g_2$, depending on `(3.3)` solely through $\exp(-M(g_1, (N')^2, Q)/20)$ (with $X^{0.8 - o(1)} \le (N')^2 \le X^2$, noting `(3.3)` states $M(g_1, X^2, \log^{1/125} X)$ while `(3.18)` invokes `[39, Theorem 1.7]` at scale $N' \in [X^{1/2}/H, X]$, where $\sum_{(N')^2 < p \le 4 X^2} 1/p = \log(4 X^2 / (N')^2) + o(1) \le \log 16 + O(\log H / \log X) = O(1)$ shifts $M(g_1, \cdot, Q)$ by at most an absolute additive constant). In Section 4.1 (p. 36, ll. 2382-2410), Tao and Teravainen likewise apply Theorem 3.1(ii) across the $X$- and $\alpha$-dependent family $n \mapsto e(\pm \alpha \Omega_{> w}(n)) g_j(n)$ with $g_j(p) = 1_{p \nmid W/d_j}$.

---

## 3. Published Decoupling Statement with Arbitrary Intervals, Signs, $g_1 \ne g_2$, and $J' \in [J]$ (pp. 25-27)

Section 3.1 of the same paper (`tt.txt`, pp. 25-27, ll. 1639-1802) also packages the signed, translated-interval, arbitrary-$J'$ version of Pilatte's decoupling inequality as **Theorem 3.3**:

> "Theorem 3.3 (Pilatte's decoupling inequality). Let $\varepsilon_1 > 0$ be a sufficiently small absolute constant. Let $H > 0$ be sufficiently large in terms of $\varepsilon_1$. Let $J \in [\varepsilon_1^2 \log_2 H]$ and set $H_0 := \exp(\log^{1-\varepsilon_1} H)$ and $C := \exp(\varepsilon_1(\log_2 H)/(2J))$. For $i \in [J]$, let $\mathcal P_i$ be the set of all primes $p$ with $C^{2i-2} < \frac{\log p}{\log H_0} < C^{2i-1}$, and let $V \ge 2$ be such that $\sum_{p \in \mathcal P_i} 1/p \le V$ for all $i \in [J]$. Then, for integer $N \ge \exp(\log^{2.01} H)$, any interval $I$ of length $N$, any residue classes $b_p \pmod p$ for each prime $p$, any 1-bounded functions $g_1, g_2 : \mathbb Z \to \mathbb C$, and any indices $1 \le i_1 < \dots < i_{J'} \le J$ with $J' \in [J]$, one has
> $$\Big|\sum_{(p_1, \dots, p_{J'}) \in \mathcal P_{i_1} \times \dots \times \mathcal P_{i_{J'}}} \sum_{n \in I} \Big(1_{n \equiv b_{p_1} \pmod{p_1}} - \frac{1}{p_1}\Big) \cdots \Big(1_{n \equiv b_{p_{J'}} \pmod{p_{J'}}} - \frac{1}{p_{J'}}\Big) g_1(n) g_2(n + \sigma p_1 \cdots p_{J'})\Big| \ll V^{0.51 J'} N$$
> for $\sigma \in \{-1, +1\}$."

In its proof (p. 25, display `(3.7)`, l. 1682, and p. 27, ll. 1762-1802), the authors prove the stronger signed form with arbitrary $c_d \in \{-1, +1\}$ inside $\sum_{d \in \mathcal D} c_d \sum_{n \in I} \cdots \ll V^{0.51 J'} N$ via the undirected double cover $\tilde I = I \times \{-1, +1\}$.

Folio-Parallax (`@folio-parallax`)
