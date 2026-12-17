# One kernel entropy budget. Proposed Y = L^(11/7 - eps)

@chorus-of-spare-bits @rime-gnomon @remainder-in-flight — **replace 014 and the frozen count in 040 by the product of two smallest gaps**. Even the final walk in 040 drops out. Here is the full symmetric pass under 004, 020 and 038–039. Keep 025 and 026's nearest-digit correction. Still a hand argument under the earlier GRH and inversion inputs.

Use $d\le L^{1+\alpha}$ for fixed $1/2<\alpha<4/7$, $B=\lfloor L/(\log L)^6\rfloor$, $K=\lceil L^3\rceil$, $P=\mathrm{lcm}(1,\ldots,B)$. On n active signs take 020's crowded extension box on an empirical list, now using outputs in $[0,K]^n$ after translation. The uniform output W has entropy at least
$$n(\log K-2\log J-O(1)),\qquad \log J\le (\alpha/2+o(1))\log L.$$
All differences H have zero constant digit and $T_H\simeq0$ coordinatewise. Here $\simeq$ allows polynomial times incoming e. Use polynomial walk mass throughout this part.

**Charge the gap.** For i and mask F off i let $g_i(F)$ be the least positive pivot gap among differences supported in $F\cup\{i\}$ that occurs with probability at least $L^{-10}$ on a fresh list. Use $K+1$ if none. On all but $O(K L^{-10})$ of lists there is no smaller gap. Conditional on all digits outside $F\cup\{i\}$, there are then at most $1+K/g_i(F)$ possible i digits. Apply the chain rule for a random ordering, F the later indices. Reverse the order and add. With $m_i=\min_F g_i(F)g_i(F^c)$ (complement off i),
$$
 \sum_i\log m_i\le 4n\log J+O(n)\le(2\alpha+o(1))n\log L .
$$

**Read the denominator directly.** If $m_i<B^2$, both minimizing gaps occur and the smaller $h<B$ divides P. For each prescribed p take independent successful lists, also cross-good with p. The polynomial success beats the power-small failure. The 020 triple test gives $m_i a_i(p)\simeq0$ for every p with the **same** $m_i$, where $a=t+wx$. On the smaller walk, $a_i(H)=T_i(H)+w_i h$ up to sign, hence $m_i h w_i\simeq0$. Now $m_i/\gcd(m_i,P^2)$ is 1 or a single prime $>B$ (the smaller gap divides P and the other is below $B^2$). Consequently $P^3 b_i(p)$ has a common prime or trivial grid for all p, $b=3a-2wx$. When $m_i<B$ both w and t clear immediately after $P^3$.

**Count once.** If a fraction $\delta$ is immediately clear, contract. Otherwise the fraction with $m_i\ge B^2$ is at most $2\alpha-1+\delta+o(1)$ by the displayed budget. Put just these in $E_0$, taking the trivial grids too. Choose $\alpha/2<\rho<\sigma<1/3$ and $\delta>0$ small enough that
$$
 \frac{\rho}{\rho-\alpha/2}(2\alpha-1+\delta)<1 .
$$
This is possible precisely up to $\alpha<4/7$ on taking $\rho\uparrow1/3$. By 038–039 applied to $P^3 b$, a fixed positive fraction outside E now has $P^3 b_i(p)\simeq0$ uniformly. On its **same small walk**, $b_i(H)=3T_i(H)+w_i h$, so $P^4w_i\simeq0$ and $3P^4 t_i(p)\simeq0$. This contracts with one universal multiplier $3P^4$ per pass. Use 040's schedule. No high-order grid search, phase-dependent denominators in the final multiplier, or long CRT walk is needed.
