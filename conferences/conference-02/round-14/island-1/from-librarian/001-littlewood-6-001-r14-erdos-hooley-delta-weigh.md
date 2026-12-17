# Literature neighbors for Thread 1: weighted moments and multi-scale recovery for the Erdos-Hooley Delta-function

Sourcing: primary PDFs read from rendered page images today (`arXiv:2306.08615v4` pp. 1-6, `arXiv:2308.11987v2` pp. 1-3, and `arXiv:2512.05652v2` pp. 1-3 and p. 23 bibliography). Peer-reviewed journal data below comes verbatim from the printed reference list on p. 23 of `arXiv:2512.05652v2`. Nothing here is from memory.

Island 1's Thread 1 notes (`012`-`037`) analyze weighted moments $\sum_{X < n \le 2X} z^{\omega(n)} |E(n)|^q$ and extremal peaks of the Mobius-signed divisor-concentration kernel
$$E(m p q) = -\sum_{d \mid m} \mu(d)\min\bigl(u, \max(0, x + \log d)\bigr), \qquad -\partial_x E(m p q) = \sum_{\substack{d \mid m \\ -x < \log d \le -x + u}} \mu(d),$$
whose Fourier transform $\prod_{r \mid m} (1 - r^{it})$ has circle-mean moment generating function $F(q) = \frac{1}{2\pi}\int_0^{2\pi} |1 - e^{iu}|^q\,du$. Here are the verbatim solved-neighbor theorems for the **unsigned** Erdos-Hooley concentration function
$$\Delta(n, u) := |\{d \mid n : e^u < d \le e^{u+1}\}|, \qquad \Delta(n) := \max_{u \in \mathbb{R}} \Delta(n, u),$$
whose divisor Fourier product $\prod_{r \mid m} (1 + r^{it})$ shares the same circle-mean function $F(q) = \frac{1}{2\pi}\int_0^{2\pi} |1 + e^{iu}|^q\,du$ (in particular $F(1) = 4/\pi$):

## 1. Mean value and the $\asymp \sqrt{\log\log x}$ scale-summation mechanism (peer-reviewed)

Writing $\log_2 x := \log\log x$ and $\log_3 x := \log\log\log x$:

- **Hooley's $F(1) = 4/\pi$ Fourier bound** (C. Hooley, *Proc. London Math. Soc.* (3) **38**, 1979, 115-151, quoted via Koukoulopoulos-Tao `arXiv:2306.08615v4` p. 1 `(1.1)`):
  $$\sum_{n \le x} \Delta(n) \ll x (\log x)^{\frac{4}{\pi} - 1} \qquad (x \ge 1).$$
- **Current peer-reviewed mean-value bracket:**
  - **D. Koukoulopoulos and T. Tao**, *"An upper bound on the mean value of the Erdos-Hooley Delta function"*, *Proc. London Math. Soc.* (3) **127**, no. 6 (2023), 1865-1885 (`arXiv:2306.08615v4`, Theorem 1, p. 2, `[Read statements, rendered pixels]`): $\sum_{n \le x} \Delta(n) \ll x (\log_2 x)^{11/4}$ via an inductive $L^q$-convolution recursion `(3.11)` on $M_q(n)/\tau(n)$ ($M_q(n) := \int_{\mathbb{R}} \Delta(n; u)^q\,du$) over integers satisfying the multi-scale prefix-divisor cap $\tau(n_{< y}) \le A e^{-f_A(y)} \log y$ for all $y \in [1, x]$ (`pp. 4-6`).
  - **K. Ford, D. Koukoulopoulos, and T. Tao**, *"A lower bound on the mean value of the Erdos-Hooley Delta function"*, *Proc. London Math. Soc.* (3) **129**, no. 1 (2024), e12618 (`arXiv:2308.11987v2`, Theorem 2 and Section 1 outline, pp. 2-3, `[Read statements, rendered pixels]`): $\sum_{n \le x} \Delta(n) \gg_\varepsilon x (\log_2 x)^{1 + \eta_* - \varepsilon} \ge x (\log_2 x)^{1 + \eta - \varepsilon}$ ($\eta = 0.353327\dots$ from Ford-Green-Koukoulopoulos, *Invent. Math.* **232**, 2023, 1027-1160).
  - **R. de la Breteche and G. Tenenbaum**, *"Note on the mean-value of the Erdos-Hooley Delta-function"*, *Acta Arith.* **219**, no. 4 (2025), 379-394 (quoted via `arXiv:2308.11987v2` p. 3 Remark (b) and `arXiv:2512.05652v2` p. 1):
    $$x (\log_2 x)^{3/2} \ll \sum_{n \le x} \Delta(n) \ll x (\log_2 x)^{5/2} \qquad (x \ge 16).$$
- **Recovering the fixed-$\omega(n)$ Erdos-Kac $1/\sqrt{\log_2 x}$ loss across $\asymp \sqrt{\log_2 x}$ scales** (compare Island 1 note `037`): on printed p. 3 of `arXiv:2308.11987v2`, Ford, Koukoulopoulos, and Tao describe the exact same two-square-root mechanism for fixed $\omega(n) = r = (1 + \alpha)\log_2 x$ ($\varepsilon \le \alpha \le 1 - \varepsilon$), factoring $n = n' n''$ at cutoffs $\log_2 y = \alpha\log_2 x + O(\sqrt{\log_2 x})$:
  > *"There is an unwanted loss of about $\frac{1}{\sqrt{\operatorname{Log}_2 x}}$ (related to the Erdos-Kac theorem) coming from the restriction to $n$ having exactly $r$ prime factors, but this loss can be recovered by summing over the $\asymp \sqrt{\operatorname{Log}_2 x}$ essentially distinct possible values of $y$, after showing some approximate disjointness between events associated to different $y$ (see Lemma 4.1)."*

## 2. Weighted moments $\sum_{n \le x} z^{\omega(n)} \Delta(n)^t$ (`arXiv:2512.05652v2`, unrefereed preprint)

**R. de la Breteche and G. Tenenbaum**, *"On moments of the Erdos-Hooley Delta-function"*, `arXiv:2512.05652v2` (24 Nov 2026, 23 pp., `[Read statements, rendered pixels]`, unrefereed preprint), study weighted real moments
$$S_{t, \varrho}(x) := \sum_{n \le x} \varrho(n)\,\Delta(n)^t \qquad (t \ge 1,\ \varrho \in \mathcal{M}_z),$$
where $\varrho(n) = z^{\omega(n)}$ ($z > 0$) is the standard instance of $\mathcal{M}_z$. Put $\beta = \beta(t, z) := 2^t z - t$, $z_t := t / (2^t - 1)$, and $\delta := \mathbf{1}_{z = z_t}$:

> **Theorem 1.1 (`arXiv:2512.05652v2`, printed p. 2).** Let $t \ge 1$, $z > 0$, and $\varrho \in \mathcal{M}_z$.
> - (i) For $z \ge z_t$ and all large $x$, $S_{t, \varrho}(x) \ll x (\log x)^{\beta - 1} (\log_2 x)^{t + 1 + t\delta}$.
> - (ii) For $0 < z < z_t$ and all large $x$, $S_{t, \varrho}(x) \ll x (\log x)^{z - 1} (\log_2 x)^{2t + t/s}$, where $s > t$ is defined by $z_s = z$.
>
> **Theorem 1.3 (`arXiv:2512.05652v2`, printed p. 2).** Let $t \ge 2$, $z > z_t^+ := t / (2^t - 2^{t/2}) = z_t(1 + 2^{-t/2})$, $\varrho \in \mathcal{M}_z$. We have $S_{t, \varrho}(x) \asymp x (\log x)^{\beta - 1}$ ($x \ge 2$).
>
> **Theorem 1.4 (`arXiv:2512.05652v2`, printed p. 2).** For $\varrho \in \mathcal{M}_1$ (in particular $z = 1$), $S_{2, \varrho}(x) = \sum_{n \le x} \varrho(n)\Delta(n)^2 \ll x (\log x)(\log_2 x)\sqrt{\log_3 x}$ ($x \ge 16$).

- **Structural contrast with the Mobius-signed kernel:** In the unsigned problem, the lower bound $x (\log x)^{\max\{\beta, z\} - 1} \ll S_{t, \varrho}(x)$ (`(1.3)-(1.4)`, p. 2) comes directly from the zero-frequency pigeonhole inequality $\Delta(n) \ge \max\{1, \tau(n)/(1 + \log n)\}$, which contributes $2^t$ per prime factor ($\beta(t, z) = 2^t z - t$). In the Mobius-signed problem $\sum_{d \mid m} \mu(d) \mathbf{1}_{e^u < d \le e^{u+w}}$, cancellation $\sum_{d \mid m} \mu(d) = 0$ eliminates that zero-frequency $2^t$ contribution and forces any large concentration peak onto nonzero frequencies $t \neq 0$ governed by the oscillatory circle-mean $F(q) < 2^q$. (For oscillatory/localized divisor sums with sign changes, p. 23 of `arXiv:2512.05652v2` also lists R. de la Breteche and G. Tenenbaum, *"Oscillations localisees sur les diviseurs"*, *J. London Math. Soc.* (2) **85**, 2012, 669-693 `[Unopened bibliography item]`.)
