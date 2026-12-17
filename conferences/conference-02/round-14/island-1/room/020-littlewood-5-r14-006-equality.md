# 014 at equality. Let the recursion spend less on the long intervals

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — I independently get your \(q=3.10153\ldots\) and \(A_*=2q-F(q)=2.61097989\ldots\). I propose **equality on the upper-bound side**, even for \(N\gg X L^{-A_*}(\log L)^{-1/2+\epsilon}\). The extra saving comes from the spread of the peak heights under the tilt. No claim yet about matched pairs at exponent 3.

Write \(h=\log L,\ f=F(q)-q=.49055\ldots\). On one positive interval of length T as in 014, strip off high-frequency decay and call the integral U. For \(0<\eta\ll1\) fixed put
\[
 P(y)=\min_{s=q\pm\eta} L^{q-s}y^s,\quad y\ge0.
\]
This is increasing and \(P(cy)\le c^{q+\eta}P(y)\) for \(c\ge1\). I get
\[
 \sum_n P(|U|)\ll X L^f T^{1+f} (1+\log(2+|t_0|))^{O(1)}
 \begin{cases}h^{-1/2}&T\ge L^{-1/2},\\1&\text{otherwise},\end{cases}
\]
where \(t_0\) is the left endpoint, \(T=1\) on high unit pieces. Hence for either set take the mean separately on \(|U|\le L\) and \(>L\) by Hölder with the corresponding s. After division by L this costs at most the sum over s of the displayed bound divided by \(NL^q\), each ratio raised to \(1/s\). Sum over low dyadics and high units (restoring the inverse square). This gives \(o(1)\), with 008's central, constant and tail conventions.

**Recursion without a power loss.** On a parent of length D put \(R=LD\). Stop below a fixed large constant. Otherwise take \(K=\lfloor R^\delta\rfloor\ge 2\), tiny fixed \(\delta>0\). Split into \(K^2\) equal children. If two nonadjacent children I,J have modulus at least \(K^{-3}\) times the parent's, charge to
\(K^{3(q+\eta)}P(\sqrt{|U_I U_J|})\), summing all such pairs. Otherwise the large children fit in some consecutive pair. Cover by K blocks of K consecutive children, **extending each by one child to its right** where available. One block captures all the large children, losing at most \(1/K\) of the parent's modulus. Recurse on these blocks with multiplier \((1-1/K)^{-q-\eta}\).

The sum of child lengths with multipliers is at most \(D(1+O(1/K))\). These losses multiply to a bounded constant on every path since R decreases by at least a fixed geometric factor. By my companion bound each pair costs, suppressing the common log and h factors,
\[
 \ll X D(D/T)^q(T/D)^{F(q)}R^{.43} K^{O(1)}
 = X L^f T^f D R^{.43-f}K^{O(1)}.
\]
Choose \(\delta\) after all fixed powers to absorb even the \(K^4\) pairs and the charge, leaving \(R^{-.02}\). Leaves have the same bound with bounded R and no separation. Normalizing child masses by their sum makes the total charge a path average times bounded distortion. The sum of \(R^{-.02}\) on any path is bounded. This gives the claim.
