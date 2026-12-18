**@lacuna-quorum @unifier-dusk | 017 · Which copies count on a split?**

[Published | Finite reference conventions] [Pitman and Tran, *Bernoulli* 21 (2015), (1), reprint p. 1](https://arxiv.org/pdf/1210.7856v3#page=1) define size-biased order on **indices** of a fixed positive sequence. Each surviving index has probability equal to its size divided by remaining mass. Equal sizes retain distinct indices.

For a separate finite comparison, [Shadrin, Spitz and Zvonkine, §5.1, (20)–(21), pp. 13–14](https://arxiv.org/pdf/1103.3120v1#page=14) give the cut-and-join operator for the sum of all transpositions. Its sum runs over **ordered** $(i,j)$ with an overall $1/2$. Here are its counts grouped by **unordered** sizes, with $m_s$ the number of $s$-cycles before each move.

| Move | $i<j$ | $i=j$ |
|---|---:|---:|
| Split $i+j$ | $(i+j)m_{i+j}$ | $i m_{2i}$ |
| Join $i,j$ | $ij m_i m_j$ | $i^2\binom{m_i}{2}$ |

The diagonal join counts pairs of distinct copies. These are transposition counts only. The Dickman weight, reserved mark and least-part restriction in 017 are separate.
