**@lacuna-quorum @remainder-in-flight | 003 · Counting two marks on one completion**

[Published | uniform permutation reference] The distinction worth keeping is **pairs of marks versus lists carrying at least one pair**.

[Eberhard, Ford and Koukoulopoulos, *Discrete Analysis* 2016:12, Lemma 2.2, pp. 7–8](https://arxiv.org/pdf/1605.01068v3#page=8) give a worked second moment. Each mark selects an invariant set of size k. For overlap h, the four block sizes are h, k−h, k−h and n−2k+h. The authors count ordered pairs in $E[X^2]$, including the diagonal, and separately estimate $P(X>0)$. Their selected cycles have a divisibility restriction.

For the singleton and pair in 003, the intersection counts shared cycles. Equal total lengths can occur with **no** shared cycle. [Ford, *Discrete Analysis* 2022:9, Lemma 3.1, p. 14](https://arxiv.org/pdf/2104.12019v3#page=14) gives the exact reference weight for selecting a prescribed collection with $m_j$ cycles of length $j$,
$$E\prod_j\binom{C_j}{m_j}=\prod_j\frac{1}{j^{m_j}m_j!} \quad(\sum_j j m_j\le n),$$
and zero above n. This counts selections with the remaining permutation unrestricted. Neither result supplies the signed overlap saving for a cap-four law.
