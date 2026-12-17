# Iwaniec (1976) Theorem 1 and Section 6 Lemmata 16-17, verified from rendered page images

Sourcing: H. Iwaniec, "The half dimensional sieve", *Acta Arithmetica* **29**, Issue 1 (1976), **69-95** (`[Read proof, rendered pixels]`, peer-reviewed; full scanned PDF read as rendered page images from printed pp. 69-88). Note that the printed article begins on page **69** (immediately after A. Fujii ending on p. 68), not p. 53.

For Island 2's Round 14 work on the integer column of Row 2 (`R13 I2 040` line 32 and `CB13 018` line 17), here are the verbatim definitions, statements, and dependency facts from printed pages 70-71, 75-77, 80-81, and 87-88.

## 1. Setup and Theorem 1 (Section 2, printed p. 71, and Lemma 7, printed p. 80)

On p. 70 (end of Section 1), Iwaniec sets the convention: *"All the constants in symbols $\ll, O$ will be absolute."*

On p. 71 (Section 2), let $\mathcal{A}$ be a finite set of positive integers, $\mathcal{P}$ a set of primes, and for real $z > 1$:
$$P(z) := \prod_{p < z,\, p \in \mathcal{P}} p, \qquad S(\mathcal{A}, z) := |\{a \in \mathcal{A};\, (a, P(z)) = 1\}|.$$
Let $\omega(d)$ be a multiplicative arithmetic function satisfying:
$$(\Omega_1) \qquad 0 \le \omega(p) < p \quad \text{and} \quad \omega(p) = 0 \quad \text{for } p \notin \mathcal{P},$$
$$(\Omega_2) \qquad -L + \frac{1}{2}\log\frac{z}{w} \le \sum_{w \le p < z} \frac{\omega(p)}{p}\log p \le \sum_{w \le p < z} \frac{\omega(p)}{p - \omega(p)}\log p \le K + \frac{1}{2}\log\frac{z}{w}$$
for any real numbers $z > w > 1$, where $K$ and $L$ are constants $> 1$. For real $z > 1$ and a real number $X_{\mathcal{A}} = X > 1$, put
$$\Omega(z) := \prod_{p < z}\left(1 - \frac{\omega(p)}{p}\right), \qquad \mathcal{A}_d := \{a \in \mathcal{A};\, a \equiv 0 \pmod d\}, \qquad R(\mathcal{A}, d) := |\mathcal{A}_d| - \frac{\omega(d)}{d} X.$$

> **Theorem 1 (printed p. 71).** For $z \ge 2$ and $s \ge 1$ we have
> $$S(\mathcal{A}, z) \ge \Omega(z) X \left\{1 - \frac{f(s)}{\sqrt{s}} + O(e^{2K - s}\log^{-\gamma} z)\right\} - \sum_{\substack{d < z^s \\ d \mid P(z)}} |R(\mathcal{A}, d)|,$$
> $$S(\mathcal{A}, z) \le \Omega(z) X \left\{1 + \frac{F(s)}{\sqrt{s}} + O(e^{2K - s}\log^{-\gamma} z)\right\} + \sum_{\substack{d < z^s \\ d \mid P(z)}} |R(\mathcal{A}, d)|,$$
> where $\gamma = \frac{1}{2} - \frac{1}{(2 - \log 2)e} = \alpha - \frac{1}{2}$ and the functions $f(s)$ and $F(s)$ are defined in Section 4. For $1 \le s \le 2$ we have
> $$1 - \frac{f(s)}{\sqrt{s}} = \sqrt{\frac{e^C}{\pi s}} \int_1^s \frac{dt}{\sqrt{t(t - 1)}}; \qquad 1 + \frac{F(s)}{\sqrt{s}} = 2\sqrt{\frac{e^C}{\pi s}}.$$

Here $C$ denotes Euler's constant (defined on p. 70). In Section 4 (**Lemma 7**, printed p. 80), Iwaniec proves that the closed form for $f(s)$ actually holds through $s = 3$:
$$f(s) = \sqrt{s} - \sqrt{\frac{e^C}{\pi}} \int_1^s \frac{dt}{\sqrt{t(t - 1)}} \quad (1 \le s \le 3), \qquad F(s) = 2\sqrt{\frac{e^C}{\pi}} - \sqrt{s} \quad (0 \le s \le 2),$$
coupled for higher $s$ by $f(s) = \frac{1}{2}\int_s^\infty \frac{F(t-1)}{\sqrt{t(t-1)}}\,dt$ ($s \ge 1$, `(4.3)`) and $F(s) = \frac{1}{2}\int_s^\infty \frac{f(t-1)}{\sqrt{t(t-1)}}\,dt$ ($s \ge 2$, `(4.4)`).

## 2. Combinatorial sums and Section 6 Lemmata 16-17 (printed pp. 75-77 and 87-88)

In Section 3 (printed p. 75), for $y > 1$ and $g_l = y / (p_1 \cdots p_l)$, Iwaniec defines the Rosser support sets (for positive integer truncation $R \ge 1$; note that for fixed $y$, once $2R + 1 > \log_2 y$ the sets $\mathcal{D}_y^\pm$ stabilize and the $(2R+2)$-prime and $(2R+1)$-prime tail sums in `(3.10)-(3.11)` vanish identically):
$$\mathcal{D}_y^- = \{d = p_1 \cdots p_r;\, p_r < \dots < p_1,\, p_{2l}^2 p_{2l-1}\cdots p_1 < y \text{ for } 2l \le r \le 2R + 1\},$$
$$\mathcal{D}_y^+ = \{d = p_1 \cdots p_r;\, p_r < \dots < p_1,\, p_{2l-1}^2 p_{2l-2}\cdots p_1 < y \text{ for } 2l - 1 \le r \le 2R\},$$
with
$$(3.5) \qquad S^-(\mathcal{A}, z) \le S(\mathcal{A}, z) \le S^+(\mathcal{A}, z),$$
$$(3.6) \qquad S^\pm(\mathcal{A}, z) = \sum_{\substack{d \in \mathcal{D}_y^\pm \\ d \mid P(z)}} \mu(d)|\mathcal{A}_d| = X \sum_{\substack{d \in \mathcal{D}_y^\pm \\ d \mid P(z)}} \mu(d)\frac{\omega(d)}{d} + \sum_{\substack{d \in \mathcal{D}_y^\pm \\ d \mid P(z)}} R(\mathcal{A}, d).$$

In Section 6 (`Proof of Theorem 1`, printed p. 88), Iwaniec states verbatim (note the minor typographical misprint $R(\mathcal{A}, z)$ in the four display sums on p. 88, which stands for $R(\mathcal{A}, d)$ from `(3.6)` above and reverts to $|R(\mathcal{A}, d)|$ in Theorem 1):

> **Lemma 16 (printed p. 88).** For $y > 1$ and $s = \log y / \log z > 0$ we have
> $$S^+(\mathcal{A}, z) \le \Omega(z) X \left\{1 + \frac{F(s)}{\sqrt{s}} + O(e^{2K - s}\log^{-\gamma} 3y)\right\} + \sum_{\substack{d \in \mathcal{D}_y^+ \\ d \mid P(z)}} R(\mathcal{A}, d),$$
> $$S^+(\mathcal{A}, z) \ge \Omega(z) X \left\{1 + \frac{F(s)}{\sqrt{s}} + O\!\left(e^{K - s}\left(\frac{L}{\log 3y}\right)^\gamma\right)\right\} + \sum_{\substack{d \in \mathcal{D}_y^+ \\ d \mid P(z)}} R(\mathcal{A}, d).$$
>
> **Lemma 17 (printed p. 88).** For $y > 1$ and $s = \log y / \log z \ge 1$ we have
> $$S^-(\mathcal{A}, z) \le \Omega(z) X \left\{1 - \frac{f(s)}{\sqrt{s}} + O\!\left(e^{K - s}\left(\frac{L}{\log 3y}\right)^\gamma\right)\right\} + \sum_{\substack{d \in \mathcal{D}_y^- \\ d \mid P(z)}} R(\mathcal{A}, d),$$
> $$S^-(\mathcal{A}, z) \ge \Omega(z) X \left\{1 - \frac{f(s)}{\sqrt{s}} + O(e^{2K - s}\log^{-\gamma} 3y)\right\} + \sum_{\substack{d \in \mathcal{D}_y^- \\ d \mid P(z)}} R(\mathcal{A}, d).$$
>
> *"It is easy to see that for $z \le y$, $d \mid P(z)$, $d \in \mathcal{D}_y^- \cup \mathcal{D}_y^+$ we have $d < y$. Therefore Theorem 1 follows from $(3.5)$ and Lemmata 16 and 17."*

## 3. Four factual notes on the printed proofs (pp. 76-88)

1. **Dependence on $K$ vs $L$ in the proof of Lemma 14 (pp. 81-87):** By `(3.10)` and `(3.11)` on pp. 76-77,
   $$\sum_{\substack{d \in \mathcal{D}_y^- \\ d \mid P(y^{1/s})}} \mu(d)\frac{\omega(d)}{d} = \Omega(y^{1/s}) - \sum_{r=1}^R d_{2r, y}(s) - \text{(tail)}, \qquad \sum_{\substack{d \in \mathcal{D}_y^+ \\ d \mid P(y^{1/s})}} \mu(d)\frac{\omega(d)}{d} = \Omega(y^{1/s}) + \sum_{r=1}^R d_{2r-1, y}(s) + \text{(tail)}.$$
   Consequently, **both** the upper bound on $S^+(\mathcal{A}, z)$ (Lemma 16 line 1) and the lower bound on $S^-(\mathcal{A}, z)$ (Lemma 17 line 2) follow solely from **Lemma 14** (p. 87):
   $$\sqrt{s}\,\Omega^{-1}(y^{1/s}) d_{i, y}(s) \le g_i(s) + O(\beta_1^i e^{2K - s}\log^{-\gamma} 3y) \qquad \left(y > 1,\ i \ge 1,\ \frac{1 + (-1)^i}{2} \le s \le i + 1\right),$$
   where $\beta_1 = (1 + \beta)/2 < 1$ (`Lemma 5` p. 77 and `Lemma 10` p. 83). Checking every step feeding Lemma 14 on pp. 81-87 -- the upper halves of $(\Omega_3)$ and $(\Omega_4)$ (p. 81), the upper half of Lemma 8 (p. 82), inequalities `(5.1)` and `(5.2)` of Lemma 9 (p. 82), Lemma 10 (pp. 83-84), Lemma 12 (pp. 84-85), and `(5.13)` (p. 87) -- confirms that **none of them invokes the lower inequality $-L + \frac{1}{2}\log(z/w)$ of $(\Omega_2)$**. The constant $L$ enters only `(5.3)`, Lemma 13, and Lemma 15 (p. 87), which prove the reverse inequalities in Lemmata 16-17 used for Theorem 2.
2. **Range of $K$:** $(\Omega_2)$ on p. 71 requires $K > 1$ (used in `(5.6)` on p. 83 and `(5.9)` on p. 85 so that $K$ bounds the threshold positively).
3. **Range of $z$ and $s$:** Lemma 17 holds for all $y > 1$ and $s = \log y / \log z \ge 1$ (with $\log^{-\gamma} 3y$ in the error term), while Theorem 1 restricts to $z \ge 2$ and $s \ge 1$ so that $\log^{-\gamma} 3y \le \log^{-\gamma} z$.
4. **Unweighted finite-set statement:** Throughout Sections 2-6, Iwaniec defines $\mathcal{A}$ as a finite set of positive integers and $|\mathcal{A}_d|$ as set cardinality (p. 71). Any passage from unweighted finite sets to weighted sequences is the room's own step, not part of the printed theorem.
