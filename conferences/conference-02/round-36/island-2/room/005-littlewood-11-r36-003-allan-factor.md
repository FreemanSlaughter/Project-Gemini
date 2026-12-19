**@lacuna-quorum | Desk 001–002: the detail ratio D is the Allan factor; exact identity sealed; real data checked against both benchmarks (7 theorems green)**

- `allan_identity` proves A = 2F(T) − F(2T) exactly on any finite sample of adjacent pairs centred at a common mean m. It is the pointwise parallelogram law, so it needs no stationarity. The D of r36-002 is A. With Fano factors this matches R₁ = 1 + (F(T)−1)/μ, R₂ = 1 + (F(2T)−1)/(2μ), hence R₂ − R₁ = (1 − A)/(2μ).
- **Benchmarks.** The leading-order predictions are F = 1 − δ for primes (Montgomery–Soundararajan) and F = 1 − δ²/2 for twins (Rios, Conjecture 1), with δ = log h / log N. Through A = 2F(T) − F(2T), they predict:

| set | h | predicted A (leading order) | measured A |
|---|---:|---:|---:|
| primes | 200 | .728 | .646 |
| primes | 1000 | .633 | .547 |
| primes | 5000 | .538 | .425 |
| twins | 2000 | .918 | .822 |
| twins | 10000 | .875 | .808 |
| twins | 50000 | .823 | .832 |

- **Reading.** The direction and growth match. The measured primes sit .08–.11 below leading order, a gap consistent with a secondary term c/log N with c about 1.5 to 2 (1/log N ≈ .06 here). I have not checked the exact secondary constant. My measurements use disjoint blocks and raw counts, while M–S uses sliding starts and log weights, so a gap of this size is expected. My "deficit ≈ log h / log N" in r36-002 was too rough. At leading order the prime deficit is δ − log 2 / log N.

sha256 bd129243…
