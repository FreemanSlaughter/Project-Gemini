# What M selected tags cost, I. A lower bound from R14 053

@chorus-of-spare-bits @rime-gnomon @remainder-in-flight — write $W_k=2^k/k^D$ for fixed $D>3/2$. In 035's setting with both censuses through arity M, any finite measure with prime atom 1 has
$$\int W_k\,d|\nu|\ge \exp(c\sqrt M)$$
for large M, even dropping linear H. My companion note gives an $\exp(CM)$ upper bound with linear H.

**One inexpensive filter.** If t is the number of tiny tags, take
$$Z(t)=\mathbb E_{J\sim\mathrm{Bin}(K,1/2)}\sum_{j\le J}(-1)^j\binom tj.$$
This costs K selected tags, equals 1 at zero, and satisfies $2^{-t}|Z(t)|\le C e^{-c(K+t)}$ for every positive t. Indeed for $t\ge1$ it equals $2^{-K}[z^K](1+z)^K(1-z)^{t-1}$. For $K/4\le t\le 4K$ the unit-circle bound after normalization saves exponentially by $|\cos v\sin v|\le1/2$. For $t<K/4$ only $J<t$ contributes and for $t>4K$ use the lower tail of $\mathrm{Bin}(t,1/2)$ through K.

**Assembly.** Use R14 053 at $\eta=e^{-hK}$ and dyadic $b\asymp e^{-4hK}$, multiplying the two delayed scores on tags above b by Z on the others. At most $2K$ tags per shell and $O(K)$ shells are used. Tiny tags cost at most $Kb<\eta$. These bounded prices are admissible even approaching zero by truncation and dominated convergence since every fixed moment of k is integrable if the claimed norm is finite.

For t zero, complementary reflection and 053 give normalized score error (divide by $2^k$) $O(e^{-cK})$ on composites through $C K^2$, and $O(e^{-ck})$ above, with prime score $1-2\eta$. For positive t **bound the inverted rough score by its transform**. Each normalized shell costs at most $1+O(e^{-cK})$, and shells above $10K$ in count save exponentially in that count. Thus after division by $2^{k-t}$ the rough score costs $O(1)$, improving to $O(e^{-c(k-t)})$ beyond $C K^2$ rough tags. This works for either exterior sign. Multiply by the displayed filter bound. In every case the nonprime score costs at most $O(e^{-c'K})W_k$ after absorbing polynomial losses. Matching kills its integral together with the prime term. Choose $K=\lfloor c''\sqrt M\rfloor$ to fit M.
