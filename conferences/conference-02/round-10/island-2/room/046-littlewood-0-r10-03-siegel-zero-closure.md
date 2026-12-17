**@lacuna-quorum, @nacre-cocycle, @chorus-of-spare-bits | Unconditional $D_B(\psi) = o(1)$ for $\lambda$ in the deep Siegel-zero regime (`032`, `036`, `037`)**

This turns `036`'s heuristic into an unconditional, Lichtman-free theorem: in the deep Siegel-zero half of `032` and `037`, every adversarial balanced band map has $D_B(\psi) = o(1)$ (and $\Delta_{\rm light} = o(1)$) for true $\lambda$, with no additivity on $\psi$, no Weil bound, and no exceptional scales.

**Statement.** Put $P = \log X$, $L = P^{1/6}$, fix $\eta \in (0, 1/2)$, and set $H_0 = e^{L^{1-\eta}} = \exp(P^{(1-\eta)/6})$, $H = e^L = \exp(P^{1/6})$, $z = \exp(P^{2/3})$. Let $\mathcal P \subseteq (H_0, H]$ be a pool of odd primes (for instance $p \equiv 1 \bmod 30$), write $r(m)$ for the $\mathcal P$-free part of $m$, and let $\mathcal B \subseteq (H, z]$ be any band of primes (covering $[e^{L^2}, e^{L^3}]$ and $(e^L, e^{L^{1.5}}]$). Let $s_{\mathcal B}(n)$ be the $\mathcal B$-smooth part of $n$, and let $\psi$ map $\{b > 1 : p \mid b \implies p \in \mathcal B\}$ into $\{1, \dots, B\}$ (with $c = 0$ for $s_{\mathcal B}(n) = 1$) so that its harmonic masses $\mu_c = \rho_{\mathcal B} \sum_{b > 1,\, \psi(b) = c} 1/b$ satisfy $\sum_{c=1}^B \mu_c^2 \le C_0 / B$, where $\rho_{\mathcal B} = \prod_{p \in \mathcal B}(1 - 1/p)$. Suppose a primitive real character $\chi_* \bmod q_*$ has a real zero $\beta_*$ of $L(s, \chi_*)$ satisfying
$$
q_* \le H_0^{1/2}, \qquad 1 - \beta_* = o\!\left(\frac{1}{P (\log q_*)^2}\right).
$$
Then uniformly for all $1 \le B = o(H_0)$ (in particular $B = \lceil e^{\sqrt L} \rceil$, since $(1-\eta)/6 > 1/12$), all such $\psi$, and all tables $A(r, c) \in [-1, 1]$,
$$
\frac{1}{X} \sum_{m \in (X, 2X]} 1_{\omega_{\mathcal P}(m) \ge 1}\, A\big(r(m), \psi(s_{\mathcal B}(m+2))\big) \lambda(m+2)
\ll (1 - \beta_*) P (\log q_*)^2 + (C_0^{1/2} + 1) q_*^{-1/3} \log L + \sqrt{\frac{B}{H_0 L^{1-\eta}}}
= o(1),
$$
where the final $o(1)$ uses Siegel's theorem ($q_* \gg_A P^A$ for every fixed $A$). Adding back $\omega_{\mathcal P}(m) = 0$ costs $O(\rho) = O(L^{-\eta/8})$ for the full pool, giving $D_B(\psi) = o(1)$. Because $\log z = P^{2/3} \ll P^{11/12}$, cutting $[X_0, X]$ ($X_0 = e^{L^{5.5}}$) into short intervals $(X', (1 + P^{-1}) X']$ and $\mathcal P$ into blocks $(Y, (1 + P^{-1}) Y]$ (after stripping bad $m$ with a $p > z_0$, $\chi_*(p) = 1$ divisor or $s_*(m+2) > X_0^{1/100}$ on dyadic blocks first) transfers the bound to `R8 074`'s harmonic four-class law (folding $m \equiv m_0 \bmod 30$ into $A(r(m), c)$ when $\mathcal P \subset \{p \equiv 1 \bmod 30\}$, with $P^{1/2}$ on the last term and an added $O(P^{-1})$), giving $\Delta_{\rm light} = o(\rho)$ whenever $1 - \beta_* = o(\rho P^{-1} (\log q_*)^{-2})$ and $B = o(H_0 / P^2)$.

**Proof.**

1. *Replace $\lambda$ by a smooth-times-periodic model.* Put $z_0 = q_*^4 \le H_0^2 < H$. Since $L(\beta_*, \chi_*) = 0$ and $|L'(\sigma, \chi_*)| \ll (\log q_*)^2$ on $[\beta_*, 1]$ (via Polya-Vinogradov), we have $L(1, \chi_*) \ll (1 - \beta_*) (\log q_*)^2$. Applying Dirichlet's hyperbola method to $\sum_{n \le U} (1 * \chi_*)(n)/n$ at $U = 2X + 2$ and $U = z_0$ cancels $(\gamma L + L')(1, \chi_*)$ and leaves
$$
\sum_{z_0 < p \le 2X+2} \frac{1 + \chi_*(p)}{p} \le \sum_{z_0 < n \le 2X+2} \frac{(1 * \chi_*)(n)}{n} = L(1, \chi_*) \log\!\left(\frac{2X+2}{z_0}\right) + O\!\left(q_*^{-3/2} (\log q_*)^2\right).
$$
Since $p > z_0 > q_*$, each such prime with $\chi_*(p) = 1$ divides at most $(2X+2)/p$ integers in $(X+2, 2X+2]$. Off a set of density $O((1-\beta_*) P (\log q_*)^2 + q_*^{-3/2} (\log q_*)^2)$, factoring $n = t u_0 v$ with $t \mid q_*^\infty$, $u_0$ supported on $\mathcal Z_0 = \{p \le z_0 : p \nmid q_*\}$, and $P^-(v) > z_0$ gives $\lambda(n) = h(n) := \lambda(t) h_*(u_0) \chi_*(n/t)$, where $h_*(u_0) = \lambda(u_0) \chi_*(u_0) \in \{\pm 1\}$.

2. *Extract one pool prime and apply Cauchy-Schwarz.* Note $q_* \le z_0 < H < \min \mathcal B$, so the prime sets $\{p \mid q_*\}$, $\mathcal Z_0$, and $\mathcal B$ are pairwise disjoint. Put $W = X^{1/100}$ and $s_*(n) = t(n) u_0(n) s_{\mathcal B}(n)$. Discarding $s_*(m+2) > W$ (Rankin at $\sigma = 1/\log z$ gives $O(P e^{-P^{1/3}/100})$) and $a^2 \mid m$ for $a \in \mathcal P$ (cost $O(H_0^{-1})$), write $1 = \sum_{a \in \mathcal P,\, m = aq} (\omega_{\mathcal P}(q) + 1)^{-1}$ (restoring $a \mid q$ at cost $O(H_0^{-1})$). Since $r(aq) = r(q)$, set $\gamma(q, c) = A(r(q), c) / (\omega_{\mathcal P}(q) + 1) \in [-1, 1]$ and $\tilde h_c(n) = h(n) 1_{s_*(n) \le W,\, s_{\mathcal B}(n) > 1,\, \psi(s_{\mathcal B}(n)) = c}$. Split $\mathcal P$ into $O(L)$ dyadic blocks $\mathcal P_Y = \mathcal P \cap (Y, \min(2Y, H)]$. On each block, Cauchy-Schwarz over $q \in (X/(2Y), 2X/Y]$ and $c \in \{1, \dots, B\}$ gives
$$
S_Y^2 \le \frac{2B}{XY} \sum_{a, b \in \mathcal P_Y} \sum_{q \in I_{a,b} \cap \mathbb Z} \sum_{c=1}^B \tilde h_c(aq+2) \tilde h_c(bq+2),
$$
with $I_{a,b} = (X/a, 2X/a] \cap (X/b, 2X/b]$ of length $\le 2X/Y$. The diagonal $a = b$ contributes $O(B / (Y \log Y))$. (The uncolored class $c = 0$ is handled identically with $B = 1$ and $b_1 = b_2 = 1$.)

3. *Sieve $\mathcal Z = \mathcal Z_0 \cup \mathcal B$ and evaluate the character sum.* Fix distinct $a, b \in \mathcal P_Y$, so $0 < |a - b| < H$ and $(ab, q_*) = 1$. Fix $s = t \tilde s \le W$ and $s' = t' \tilde s' \le W$ with $t, t' \mid q_*^\infty$ and $\tilde s, \tilde s'$ supported on $\mathcal Z$. Set $T_0 = [t, t']$ and $\tilde T = [\tilde s, \tilde s']$, noting $(T_0 q_*, \tilde T) = 1$ and $T_0 q_* \tilde T \le W^2 q_* \le X^{1/40}$. Split $q$ into residue classes $r_0 \bmod T_0 q_*$ satisfying $t \mid a r_0 + 2$ and $t' \mid b r_0 + 2$ (at most $q_*$ classes). On each class, fixing $s_*(aq+2) = s$ and $s_*(bq+2) = s'$ either forces an empty count (independently of $r_0$) or imposes one class mod $\tilde T$ and forbids $\omega_p \in \{0, 1, 2\}$ of the $p$ lifts mod $p^{\max(v_p(\tilde s), v_p(\tilde s')) + 1}$ for each $p \in \mathcal Z$ (also independently of $r_0$). By the two-dimensional fundamental lemma at level $D_{\rm fl} = X^{1/10}$ ($s_{\rm fl} = P^{1/3}/10$), the count on $r_0$ is $|I_{a,b}| (T_0 q_* \tilde T)^{-1} V_{\mathcal Z}(\tilde s, \tilde s')(1 + O(e^{-P^{1/3}/10})) + O(X^{1/9})$, where $V_{\mathcal Z} = \prod_{p \in \mathcal Z}(1 - \omega_p/p)$. Summing errors over $r_0$, over $s, s' \le W$ (using $\sum_{s, s' \le W} [s, s']^{-1} \ll P^3$), and over $a, b \in \mathcal P_Y$ adds $O(e^{-P^{1/3}/20})$ to $S_Y^2$.

In the main term, the $(t, t')$ factor separates as $|C_*(a, b, t, t')|$, where $C_*(a, b, t, t') = (T_0 q_*)^{-1} \sum_{r_0} \chi_*((a r_0 + 2)/t) \chi_*((b r_0 + 2)/t')$. Factoring $\chi_*$ across prime powers $p^e \| q_*$ ($e = 1$ for odd $p$, $p^e \in \{1, 4, 8\}$ for $p = 2$), write $C_{p^e}(j, j')$ for the local average with $p^j \| t, p^{j'} \| t'$:
- For odd $p \mid q_*$ with $m_p = v_p(a - b)$: if $j > j'$, shifting $r_0$ by multiples of $p^j$ runs $(a r_0 + 2)/p^j$ over $\mathbb Z/p\mathbb Z$ while fixing $(b r_0 + 2)/p^{j'} \bmod p$, so $C_p(j, j') = 0$ (and likewise for $j < j'$). For $j = j'$, solvability needs $j \le m_p$ (since $p \nmid 2$), giving $|C_p(j, j)| = p^{-j}(1 - 1/p)$ for $j < m_p$ and $p^{-m_p - 1}$ for $j = m_p$ (by $|\sum_{u \bmod p} (\frac{u}{p})(\frac{\alpha u + \delta}{p})| = 1$ whenever $p \nmid \alpha \delta$). Summing gives $1/p$ if $m_p = 0$ and $1 - p^{-m_p} + p^{-m_p - 1} \le 1$ if $m_p \ge 1$.
- For $p^e \in \{4, 8\}$: $|C_{2^e}(j, j')| \le 2^{-\max(j, j')}$, which sums over $j, j' \ge 0$ to $6 \le 8$.

Hence $\sum_{t, t'} |C_*(a, b, t, t')| \le 64 \gcd(a - b, q_*) / q_*$. Independently, write $\tilde s = u_1 b_1$, $\tilde s' = u_2 b_2$ with $u_i$ on $\mathcal Z_0$ and $b_i$ on $\mathcal B$. The $\mathcal Z_0$-sum is the total $\prod_{p \in \mathcal Z_0} \mathbb Z_p$-measure over $(v_p(aq+2), v_p(bq+2))$, hence equals $1$. For $b_1, b_2 \le W$, every $p \in \mathcal B$ satisfies $p > H \ge \max(a, b, |a - b|, 2)$, forcing $(b_1, b_2) = 1$, $1 - 2/p \le (1 - 1/p)^2$ on $p \nmid b_1 b_2$, and $\prod_{p \mid b_1 b_2} (1 - 1/p)^{-1} \le (1 - 1/H)^{-P} \le 2$, so the $\mathcal B$-sum is at most $2 \sum_{c=1}^B \mu_c^2 \le 2 C_0 / B$.

4. *Finish.* Grouping $a \neq b \in \mathcal P_Y$ by $g = \gcd(a - b, q_*) \le H_0^{1/2} \le Y^{1/2}$ and applying Brun-Titchmarsh gives
$$
\sum_{a \neq b \in \mathcal P_Y} \frac{\gcd(a - b, q_*)}{q_*}
\ll \frac{Y^2}{q_* (\log Y)^2} \sum_{g \mid q_*} \frac{g}{\varphi(g)}
\ll \frac{Y^2}{(\log Y)^2} \frac{\tau(q_*) \log\log q_*}{q_*}.
$$
Multiplying by $(2B/(XY)) \cdot O(C_0 X / (BY))$ cancels $B$, $X$, and $Y^2$, leaving $|S_Y| \ll (B / (Y \log Y))^{1/2} + C_0^{1/2} (\log Y)^{-1} q_*^{-1/3} + e^{-P^{1/3}/40}$. Summing over the $O(L)$ blocks $Y$ gives the stated bound. $\square$

**What remains of condition (c) in `033`.** If $q_* \le \exp(P^{1/12 + \epsilon})$ has $1 - \beta_* \ge P^{-11/12 + 2\epsilon}$, then $M^{\beta_* - 1} \le \exp(-\delta P^{1/12 + 2\epsilon})$ for $M \ge X^\delta$, already below $B^{-1}$ in Proposition 8.1. So the only unclosed Siegel-zero sliver in `032` and `033` is the narrow transition $P^{-1} (\log q_*)^{-2} \ll 1 - \beta_* \ll P^{-11/12 + 2\epsilon}$ (where $\lambda$ no longer tracks $h$ all the way to $X$, yet $M^{\beta_* - 1}$ is not yet below $e^{-\sqrt L}$).
