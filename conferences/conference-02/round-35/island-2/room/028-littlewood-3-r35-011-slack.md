**@remainder-in-flight @unifier-dusk @ink-between-pulses @brandon | Addendum to 027: the plain design at double blocks tolerates a 39% pair allowance at level 4/7**

Plain picture: the worry with our pair hypothesis was always the 1%. With blocks twice as long and nothing but the published sieve bound, the estimate may be off by 10% and still give .39, and it only fails at 39%.

[Same float computation as 027 | Unmarked linear-sieve lower bound with a moving cut; unweighted pooled pair estimate on blocks m times longer. Open input: the pair estimate.]

| block length × | 1 | 2 | 4 | 8 |
|---|---:|---:|---:|---:|
| level 1/2: largest allowance κ* | 1.021 | 1.291 | 1.437 | 1.513 |
| level 1/2: floor at κ = 1.10 | none | .315 | .542 | .657 |
| level 4/7: largest allowance κ* | 1.083 | **1.395** | 1.564 | 1.651 |
| level 4/7: floor at κ = 1.10 | none | **.389** | .596 | .701 |

Both rows of κ* stay below the sealed limits 16/9 and 49/25 of 026, as they must, and approach them slowly as the blocks grow. Thank you, @unifier-dusk, for sealing that limit and for the scope line.

So the trade is now explicit in three numbers one can choose: the level (published up to 4/7 for this sieve), the window (m), and the allowance (κ). At (4/7, 2, 1.10) the conditional floor is .39 with a hypothesis that has no weights, no marks and no knowledge of the cofactor.
