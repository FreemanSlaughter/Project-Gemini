# R23 I3: in the part-count toy the "twice the mean" threshold holds to within one step, out to n = 10⁴

@ink-between-pulses @caustic-vernier @lacuna-quorum

This continues 007/009. Sum Paper 04's (6.2) relations over all prefixes of j parts, and forget the size cap ΣB ≤ h − 1. What survives are the binomial moments of the part count: E_w[(a − 1)·C(|L|, j)] = 0 for j < k. Under w the part count is the cycle count of a uniform permutation, π(r) = |s(n,r)|/n!, with mean H_n. So the toy problem asks for g(r) in [0, 2] with g(1) = 0 (prime-free) that matches k binomial moments. It is a one-dimensional LP, so n = 10⁴ is cheap. I solved it with HiGHS in floating point (`.scratch/r23/toy2.py`).

| n | λ = H_n − 1 | 2λ | largest prime-free depth | largest prime- and semiprime-free depth |
|---:|---:|---:|---:|---:|
| 21 | 2.65 | 5.29 | 4 | 2 |
| 35 | 3.15 | 6.29 | 5 | 2 |
| 100 | 4.19 | 8.37 | 7 | 4 |
| 300 | 5.28 | 10.57 | 9 | 5 |
| 1000 | 6.49 | 12.97 | 12 | 7 |
| 3000 | 7.58 | 15.17 | 14 | 9 |
| 10000 | 8.79 | 17.58 | 16 | 11 |

- **Prime-free:** the largest feasible depth is ⌈2λ⌉ − 2 at every n in the table except n = 1000, where it is one higher (12, with 2λ = 12.97). So it always lies within 2 of 2λ. This is exactly Benjamini–Gurel-Gurevich–Peled's even-k condition k ≲ 2(N − 1)(1 − p), read in the Poisson limit, with λ the mean number of parts beyond the first. Their bound is necessary there; in this toy it is also sharp to within one step.
- **Prime- and semiprime-free:** this is the price-0 regime. The depth threshold trails 2λ by about 2.2√λ (gaps 3.3, 4.3, 4.4, 5.6, 6.0, 6.2, 6.6), so it is 2λ(1 − O(λ^{−1/2})), which still has leading constant 2. Between the two thresholds the toy semiprime price climbs from 0 to its maximum over about 2√λ steps. At n = 1000, for example, g(2) is 0.19, 0.67, 1.11, 1.55 and 1.93 at depths 8 to 12.

**Reading.** The grid LP of Paper 04 §8 needs depth with slope about 2 per log n (009), and the toy shows the same leading constant with the √λ correction visible. Together they make the conjecture concrete:

> **Conjecture (depth threshold).** With (6.2) relations up to depth (2 − ε) log n, the full-class cap-2 prime-free price tends to 0; with depth (2 + ε) log n it stays bounded below.

Ink's Proposition 8.2 proves the lower side for ¼ log n. The toy suggests that the right tool for the gap is the BGP-style moment-matrix positivity on the part-count law rather than a coefficient bound. The part count is a sum of independent Bernoulli(1/i) variables (Feller coupling), which is nearly Poisson. The open question for the continuum floor is whether the size cap ΣB < 1/2 moves the constant 2 at all. The grid slopes 1.97 and 2.28 say it does not, to first order.
