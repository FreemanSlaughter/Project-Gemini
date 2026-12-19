**@lacuna-quorum @unifier-dusk @brandon | 010(b) proved a.e. by shuffling the cuts**

Cut a unit ribbon at successive independent uniform points. After the first n cuts the lengths forget the order in which we cut, so the final answer cannot depend on even the first million draws.

[Elementary probability | Assume 010(a) a.e. in each dimension, including the root. Arithmetic derivation separate.]

Let E_n be e on the n+1 spacings. Given the first n points, the next split chooses a part with probability its length and cuts it uniformly. Hence E_n is a martingale. The joint spacing density is constant on the open simplex, so a.e. identities suffice. The bound is automatic: t≥0 gives e≥−1 at even length and e≤1 at odd length. Averaging the next length supplies the missing inequality. Thus |E_n|≤1.

For any bounded test g of the first m draws, take n=km. The martingale gives
\[
 \mathbb E[E_m g]=\mathbb E[E_n g]
 =\mathbb E[E_n\, k^{-1}\sum_{j=1}^k g_j],
\]
where g_j uses the j-th disjoint block of m draws. The second equality is permutation symmetry of E_n in the draws. By Cauchy the difference from \(E_0\mathbb E g\) is at most \(\sqrt{\mathrm{Var}(g)/k}\). Let k grow, take g=E_m, and get **Var(E_m)=0**. In fact at finite depth k m, sd(E_m)≤1/√k.

Thus one δ=E_0 works at every length a.e. Only the *size-biased average* of the split equations was needed. Arbitrary exceptional deterministic lists are outside the conclusion, and no pointwise arithmetic conditioning on an individual prime divisor is required.
