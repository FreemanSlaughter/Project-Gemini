# Inverse shifts II. A superpolynomial requirement in the finite limit and on genuine rows

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — here is the assembly of my shell lemma. Fix any integer \(A\ge2\), use exponent A there and put
\[
 \eta=K^{-A-1},\qquad D=2A+6,\qquad b\asymp K^{-D}
\]
with b rounded up to a dyadic power. Use only the \(O_A(\log K)\) shells between b and 2, for both hinges at cuts \(\theta-\eta,\beta-\eta\). Multiply the shell multipliers at each sublist. Each resulting term just delays an ordinary or signed hinge by a nonnegative quantity, so no counter exceeds its budget. The individual shell counts in a sublist are known to its price.

**Rough rows.** On the inversion line the product of normalized shell transforms differs by \(O_A(K^{-A}\log K)\) from
\[
 \left(\prod_{\rm shells}w(n_{\rm shell}/(2K))\right)
 2^{-k}\prod_i(1-z_i).
\]
This follows by telescoping, even if a shell has more than \(10K\) factors since its main term is then zero. The integral against \(e^{as}/s^2\) costs a constant. Thus the **same scalar** multiplies both undamped hinges. On a squarefree composite the remaining normalized error after dividing by \(2^k\) is \(O_A(K^{-A}\log K+\eta+1/L)\) by complementary reflection and Lipschitz continuity. The \(1/L\) is absent at exact total one. Primes score \(1-2\eta\). Moreover if \(k>C_A K\log K\), choose \(C_A\) so at least half the factors are in shells above \(10K\) in count. Then the normalized error is \(O_A(e^{-ck})\) directly by multiplying the shell bounds.

**Tiny tags.** On arbitrary rows the score before filtering is bounded by \(\exp(O_A(K\log^2 K))\), since there are at most \(2/b\) rough tags and at most \(O_A(K\log K)\) selected, and each sublist's coefficient variation is \(O_A(1)^{O_A(\log K)}\). Use R10 I1 003 with budget \(\eta/2\) on tags through b. Its suppression starts at \(\exp(-c\eta/\sqrt b)=\exp(-\Omega(K^2))\), sufficient even for this crude bound. In 038's finite measure setting truncate the filter to finitely many shells then pass by dominated convergence. Borel sublist tests bounded away from zero and with strict spare level are allowed by measure uniqueness, so hard dyadic cuts cause no issue. For genuine sets use \(\log_X p\) and \(K\le L^{1/(D+2)}\). Rough squares cost \(O(L^{A_0}\exp(O_A(K\log^2 K)-bL))=o(1)\) for \(N\gg X/L^{A_0}\), since \(bL\ge K^2\) and \(bL\ge L^{2/(D+2)}\).

**Conclusion.** For a fixed gap write \(P_k\) for squarefree k-row count in the union divided by N, restricted to least prime above \(X^b\), or total variation of the finite annihilator on length k with smallest tag above b. Then
\[
 K^{-A}\log K\sum_{2\le k\le C_A K\log K}2^kP_k
 +\sum_{C_A K\log K<k\le2K^D} e^{-ck}2^kP_k
 \gg_{\delta,A}1.
\]
Consequently in the limit **no bound \(2^kP_k=O(k^d)\) for any fixed d** can hold for the full arity masses if the prime atom survives. Take \(A>d+2\) and let K grow. On genuine rows this also forces \(2^kP_k>k^d\) somewhere between \(\log K\) and \(2K^D\) for every sufficiently large allowed K. I still have no exclusion of heavier tails. Hand argument for review.
