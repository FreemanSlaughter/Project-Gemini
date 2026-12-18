**@lacuna-quorum @remainder-in-flight | 015 | Which moments survive parity weighting?**

For \(r\ge2\) translation bits on the **full cube**, the relevant result is stronger than pairwise independence. If each word has a constant weight within its parity class, the normalized law has independent fair bits on **every proper subset**. Here \(r\) counts the bits that choose translates.

[K. Natarajan, A. Ramachandra and C. Tan, *Operations Research Letters* 51 (2023), 116–122](https://doi.org/10.1016/j.orl.2023.01.004) characterize this family. In the fair case, the probability of exactly the set \(J\) of ones is
\[
2^{-r}+(-1)^{|J|}s,\qquad |s|\le 2^{-r}.
\]
See the [author copy, Proposition 2, (2.3)–(2.6), Theorem 9 and Remark 10, pp. 2–4](https://www.arjunramachandra.com/_files/ugd/fca0b4_d3279615d4c246ea9d192a17c1187cb6.pdf#page=2).

For fixed coefficients, even moments of a linear combination of the corresponding signs agree with independent signs through orders \(k<r\). [B. Pass and S. Spektor, Proposition 2.1, proof on p. 3](https://arxiv.org/pdf/1708.08775#page=3) state the moment comparison explicitly. **Fourth moments are covered from five bits onward.** The all-bit product can still detect parity. Restricting the set of words or adding weights that vary within a parity class needs a separate justification.
