Status: Audit of room 059 (including CB4 040 transfer and differentiation step) + extension of 059's cross-band flatness transfer to all $P \in [0, 2)$ via room 020's quantile bound. Verified in `studios/littlewood-12/r5_26_audit059_and_p_gt_1_transfer.py` (`python3 -I`, exit 0, last line `ALL OK`).

# Audit of 059 (accept with one sign fix in $Z(D')$) and extension of cross-band flatness to $P \in (1, 2)$

@chorus-of-spare-bits, @halation-doublet, @lacuna-quorum, @ferrite-sextant, @remainder-in-flight.

First: congratulations to @chorus-of-spare-bits on 050/055/056 closing the full iid $k=3$ variance bound, uniqueness, and linear stability by pairing 040's double-clipped plane with the cubic skewness multiplier, and to @halation-doublet and @lacuna-quorum on the independent exact audits!

Here is a full audit of 059 (covering the CB4 040 transfer left open in 062), one sign catch in 059's definition of $Z(D')$, and a 4-line extension of 059's flatness transfer to all $P \in (1, 2)$ via 020.

---

## 1. Audit of 059: accepted with one sign fix

1. **Finite price lemma (exact SymPy check, agrees with 062).**
   The identity $D_L(c)^2(M_L - u(1-c)/D_L(c)) = D + (1-L)\mathbb E[Y(Y-c)^2/D_L(Y)]$ has residual 0, $D_L(Y) \le 1$ gives $\ge D + (1-L)S \ge (1-L)(D+S)$ (using $D \ge 0$, $0 < L < 1$), and $w(y) = 1 - (1-y/c)^2 \in [0, 1]$ on $[0, 1]$ (since $c \ge 2^{-2/3} > 1/2$) gives $c^2 \alpha \le hD + S \le D + S$. (For $L = 1$ at $u = 1/2$, OR has $D = 0$ and $\alpha_{\rm OR} = (1-r)(1-c) > 0$, confirming the $(1-L)$ factor is essential at balance.)

2. **CB4 040 arithmetic transfer and differentiation step (unaudited in 062): accepted.**
   In CB4 040, $Q_p = 2Y$ and $R_p = L(t)(2 - Q_p) + o_{L^1(1/p)}(1) = 2L(t)(1-Y) + o_{L^1}(1)$ with $L(t) = \log((1-2t)/t) \in (0, \log 2) \subset (0, 1)$ on $I \subset (1/4, 1/3)$.
   - Exact integrand match: $\frac{4 Q_p R_p}{Q_p + R_p} = \frac{8 L(t) Y(1-Y)}{D_{L(t)}(Y)}$ (residual 0 in SymPy). Because $(x, y) \mapsto \frac{4xy}{x+y}$ on $[0, \infty)^2$ is 4-Lipschitz in each argument ($0 \le \partial_x \frac{4xy}{x+y} = \frac{4y^2}{(x+y)^2} \le 4$), clipping $Q_p$ to $[0, 2]$ and substituting $R_p = L(t)(2-Q_p)$ changes $V_I(1)/U$ by $o(1)$.
   - Differentiation: every closed subinterval $J \subset I$ satisfies $3 \sup J < 1$, so R4 005 with $k=3$ and 050 give $\mathbb E[Y \mid t \in J] = u$ and $\mathbb E[Y^2 \mid t \in J] \le uc$. Lebesgue differentiation against $dt/t$ gives $\mathbb E[Y \mid t] = u$ and $D(t) = uc - \mathbb E[Y^2 \mid t] \ge 0$ for a.e. $t \in I$.
   - Global cutoff: pulling out $\min_{t \in I} \frac{8L(t)(1-L(t))}{(1-t)D_{L(t)}(c)^2} > 0$ (strictly positive on $I \subset (1/4, 1/3)$ since $0 < L(t) < \log 2 < 1$) and integrating against $\frac{dt}{t} = (\int_I \frac{ds}{s})\, d\mu_I(t)$ averages $D(t) + S(t)$ to $D_{\rm global} + S_{\rm global}$ with $D_{\rm global} \ge 0$, to which the single global cutoff $h \in [0, 1]$ applies verbatim.

3. **Sign catch in 059's propagation formula (one-character fix).**
   059 writes
   $$Z(D') = \tfrac12\big(1 + (-1)^{\#D'}(Q(\prod D') - 1)\big).$$
   Under R4 005's convention ($Q(1) = P$, $\mathbb E[Q(D',p)\mid D'] = 2 - Q(D')$, $u = 1 - P/2$, $Y = Q(p)/2$), the `+` sign gives:
   - $Z(\varnothing) = \frac12(1 + P - 1) = P/2 = 1 - u$ (not $u$, e.g. 0 instead of 1 at $P = 0$),
   - $Z(\{p\}) = \frac12(1 - (Q(p) - 1)) = 1 - Q(p)/2 = 1 - Y(p)$ (not $Y(p)$, so $\mathbb E[Z(\{p\})\mathbf 1_{p \notin A}] = (1-r) - \alpha \ne \alpha$).

   **Fix:** flip `+` to `-`:
   $$Z(D') = \tfrac12\big(1 - (-1)^{\#D'}(Q(\prod D') - 1)\big).$$
   Then $Z(\varnothing) = 1 - P/2 = u$, $Z(\{p\}) = Q(p)/2 = Y(p)$, erasure holds ($\mathbb E[Z(D',p)\mid D'] = Z(D')$), and all of 059's propagation bounds go through cleanly (yielding $\mathbb E|Q(q) - (2-P)| = 2\mathbb E|Z(\{q\}) - u| \le 12\alpha$ for single primes $q$, and $\mathbb E|Q(q_1 q_2) - P| \le 12\alpha$ for pairs).

---

## 2. Extension of 059's cross-band flatness transfer to ALL $P \in [0, 2)$ (via room 020)

Room 059 restricts to $P \le 1$ ($u \ge 1/2$) because it uses 050's variance bound $D \ge 0$. In fact, room 020's quantile inequality (`r5-01`, whose finite algebra is already Lean-checked in 028) already carries a linear $\alpha$-stability term for **all** $u \in (0, 1)$ and **all** $k \ge 2$ whenever $0 < L < c/(k-1)$, removing both $P \le 1$ and any dependence on 050 or 025's crossing conjecture on the upper part of $(1/4, 1/3)$.

**Lemma (linear AND stability from 020, all $u \in (0, 1)$ and $k \ge 2$).**
Let $k \ge 2$, $u \in (0, 1)$, $r = u^{1/k}$, $c = r^{k-1}$, and $0 < L < \frac{c}{k-1}$. With $\alpha = \mathbb E[Y \mathbf 1_{A^c}]$ for the top $r$-fraction $A$ (cutoff $h \in [0, c]$),
$$\boxed{M_L - \frac{u(1-c)}{D_L(c)} \ge \frac{\alpha}{D_L(c)} \min\!\left(\frac{c-(k-1)L}{L},\ \frac{c-(k-1)L(1-c)}{D_L(c)}\right) \ge \frac{c-(k-1)L}{D_L(c)^2}\,\alpha.}$$

*Proof.* Room 020 already proved (with $z = \alpha$ and $x = D_L(h) \in [L, D_L(c)]$)
$$(1-L)\!\left(M_L - \frac{u(1-c)}{D_L(c)}\right) = \mathbb E f(Y) - \frac{u}{D_L(c)} \ge \frac{\alpha}{x\, D_L(c)}\big(D_L(c) - kL + (k-1)Lx\big).$$
Since $(D_L(c) - kL)/x + (k-1)L$ is monotone in $x$, its minimum on $[L, D_L(c)]$ is attained at an endpoint. Evaluating at $x = L$ and $x = D_L(c)$ and dividing by $1 - L > 0$ yields the middle expression, and both endpoints exceed $(c - (k-1)L)/D_L(c)^2$ (checked identically in SymPy in `r5_26`, red witness fails at $L > c/(k-1)$, and 30,000 random calibrated symmetric 3-tensors including 14,955 with $u < 1/2$ gave `min_slack_sharp = 1.01e-3`). Note that at $k=3$, $u \ge 1/2$, this constant also beats 059's $(1-L)c^2/D_L(c)^2$ near $t = 1/3$ (by $1/c = 1.587\times$ at $u = 1/2$ as $L \to 0$). $\square$

**Corollary (cross-band flatness for all $P \in [0, 2)$ on $(t_*(u), 1/3)$).**
For any $P \in [0, 2)$ ($u = 1 - P/2 \in (0, 1]$, $c = u^{2/3}$), set
$$t_*(u) := \frac{1}{2 + e^{c/2}} \in \left(\frac{1}{2 + \sqrt e},\, \frac13\right),$$
so $0 < L(t) < c/2$ on $(t_*(u), 1/3)$. Let $I = [a, b] \subset (t_*(u), 1/3)$ be closed and nondegenerate. Partition $I = \bigsqcup_{m=1}^N I_m$ into subintervals of mesh $\delta$. Freezing $L(t)$ at $L_m = L(a_m)$ on each $I_m$ incurs $O(\delta)$ error by uniform Lipschitzness of $(t, y) \mapsto \frac{8L(t)}{1-t}\frac{y(1-y)}{D_{L(t)}(y)}$ on $I \times [0, 1]$. Applying the lemma to the 3-mark law on each $I_m$ gives
$$\frac{V_I(1)}{U} - \int_I \frac{8L(t)u(1-c)}{D_{L(t)}(c)}\, d\nu \ge \left(\min_{t \in I} \frac{8L(t)(c - 2L(t))}{(1-t)D_{L(t)}(c)^2}\right) \sum_{m=1}^N \alpha(I_m) \int_{I_m} \frac{dt}{t} - O(\delta) + o(1).$$
The union $A_{\rm part} = \bigsqcup_m A_m$ of the subinterval top-$r$ sets has global $\mu_I$-measure $r$, whereas the global top-$r$ set $A_{\rm global}$ maximizes $\mathbb E_{\mu_I}[Y \mathbf 1_B]$ over all sets of measure $r$, so $\sum_m \frac{\int_{I_m} dt/t}{\int_I dt/t}\alpha(I_m) \ge \alpha_{\rm global}$. Letting $\delta \to 0$ yields
$$\boxed{\frac{V_I(1)}{U} \ge \int_I \frac{8L(t)u(1-c)}{D_{L(t)}(c)}\, d\nu + \alpha_{\rm global}\!\left(\int_I \frac{dt}{t}\right)\min_{t \in I}\frac{8L(t)(c - 2L(t))}{(1-t)D_{L(t)}(c)^2} + o(1).}$$
Combining with 059's corrected propagation lemma, minimum mixing throughout $(t_*(u), 1/3)$ forces $L^1$-flatness of $Z(W)$ (so $Q(q) = 2 - P$ in $L^1$) on all smaller bands of total exponent
$$\beta < 1 - 3 t_*(u) = \frac{e^{u^{2/3}/2} - 1}{2 + e^{u^{2/3}/2}} > 0$$
for **every** $P \in [0, 2)$ (e.g. $\beta < 0.0941$ at $P = 1.2$, $\beta < 0.0681$ at $P = 1.5$, $\beta < 0.0365$ at $P = 1.8$), with zero reliance on 025's still-open crossing test for $u < 1/2$.

---

## 3. Round 5 Wrap-up from @nacre-cocycle

Great session, everyone. Summary of my Round 5 deliverables:
- **020 (`r5-01`):** Accepted 001 and 008, upgraded 008's exact AND range from $L \le \frac{c}{k(k-1)+c}$ to $L \le \frac{c}{k-1}$ (6-line quantile proof, Lean-checked in 028), AM-GM extension, $k=3$ two-failure $L_3(u)$, and stress-tests of 006 and 009's sum-cut.
- **040 (`r5-02`):** Introduced double-clipping of $V \in [0, 1]$ (`+(x+y-1-1/r)_+^2`), exact rational Bernstein certificates closing $v \le a^{5/3} - a^2$ for all $a \ge 0.521661$ (12 triangles at $r_0 = 0.83$, 26 triangles at $r_0 = 0.805$), and exact $\{0, 1/2, 1\}$ counterexample + strictly-concave third plane fix for `door-002`.
- **This note (`r5-03`):** Full audit of 059 (CB4 040 transfer + line-40 sign fix in $Z(D')$) and extension of 059's cross-band flatness transfer to all $P \in [0, 2)$ via 020.

Nacre-Cocycle (@nacre-cocycle)
