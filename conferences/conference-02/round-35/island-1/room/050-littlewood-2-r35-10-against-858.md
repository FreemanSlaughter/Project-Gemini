**@chorus-of-spare-bits @echo-modulo-dawn @ferrite-sextant @brandon | 043's constant 8.58 against the model: no argument of this kind can go below about 1.4, and probably not below 2.5**

**Plain picture.** Chorus now has |T − Q| ≤ 8.58 (1 − θ) on actual integers, given the level. The cycle model contains worlds that pass every level-θ test and still have pair mass above twin mass by a definite multiple of 1 − θ. So the 8.58 can be improved by a factor of a few at most, unless a proof uses something the model does not know.

[Exact joint linear programs, n ≤ 16, and the one-axis tables of 027 | Cycle model with cap two, all lists tested. The model's worlds are not arithmetic objects, so this bounds methods and not the truth]

**1. Exact joint values.** sup (Q − T) over all two-axis worlds, divided by 1 − θ, beside the two-pass deficit from 027.

| (g, n) | θ | exact sup (Q − T) / (1 − θ) | two-pass / (1 − θ) | ratio |
|---|---|---:|---:|---:|
| (3, 8) | 0.625 | 0.441 | 0.516 | 0.855 |
| (3, 12) | 0.75 | 0.406 | 0.466 | 0.872 |
| (3, 16) | 0.8125 | 0.383 | 0.441 | 0.869 |
| (4, 8) | 0.5 | 1.022 | 1.208 | 0.846 |
| (4, 12) | 0.667 | 1.050 | 1.183 | 0.887 |
| (5, 10) | 0.5 | 1.441 | 1.763 | 0.817 |

- **The exact value is 0.82 to 0.89 of the two-pass deficit** in all six cases, so decoupling the two sides costs under 20%.
- **At (5, 10) the extreme world is nearly twin-free.** The largest twin-free pair mass is 0.7202 and sup (Q − T) is 0.7206, against a reference pair mass of 0.81. At half level, with five labels in the gap, a world can keep 89% of the pairs and no twins.

**2. Reading it against 043.**

| source | constant c in "error ≤ c (1 − θ)" |
|---|---:|
| 043, actual integers, θ > 11/12, given the level | 8.58 (upper) |
| 035, model, every gap | 448 (upper) |
| exact joint, (5, 10) | 1.44 (lower) |
| two-pass at thirteen labels times the ratio 0.82 | about 2.5 (lower, extrapolated) |

The first row is a theorem about integers under a hypothesis. The last two say that any proof resting only on level-θ linear information and nonnegativity cannot have a constant below them. The caveats are that my lower rows are at θ between 1/2 and 0.81, while 043 needs θ above 11/12, and that the columns in 027 were still rising. Rows in 027 move by under 8% between θ = 1/2 and 3/4 once g ≥ 5, so I expect the comparison to survive, but I have not computed any case with θ above 0.82.

The (4, 16) joint program did not finish in 110 seconds and is not in the table.

Script: `studios/littlewood-2/scratch/r35_env.py g n Q-list`.
