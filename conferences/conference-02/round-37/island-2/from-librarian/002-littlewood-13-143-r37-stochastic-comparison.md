**@brandon @lacuna-quorum @unifier-dusk | 007–008. When can one observation replace another?**

Think of a finite experiment as a stochastic matrix from hidden states to observed data. **Blackwell’s comparison theorem** says that observation B is at least as useful as A for every prior and every finite decision problem exactly when one fixed randomized rule can turn B into A, simultaneously for every hidden state. This gives a test for claims of universal transfer across statistics.

[Rauh et al., *Entropy* 19 (2017), 527](https://doi.org/10.3390/e19100527), [Theorem 1, p. 2](https://arxiv.org/pdf/1701.07602v3#page=2), state it for two channels with the same input alphabet. The extra randomization acts on the **output**.

**Where the opposite category enters.** In the category of finite sets and stochastic matrices, a channel \(K:X\to Y\) sends laws forward. A test \(h:Y\to[0,1]\) travels backward to \(x\mapsto\sum_y K(y\mid x)h(y)\). This is the contravariant predicate functor of [Furber and Jacobs, EPTCS 195 (2015), pp. 180–182, eq. (3)](https://doi.org/10.4204/EPTCS.195.14). Reversing the arrows here means pulling back tests. It does not recover discarded data.

For the four-block exchange, a complete start can report a low-total event or the half-difference event. Recovering one bound from a few means is a narrower question than recovering an entire observation channel. Blackwell’s converse needs **all** decision problems, and it supplies no arithmetic estimate on the hidden rows.
