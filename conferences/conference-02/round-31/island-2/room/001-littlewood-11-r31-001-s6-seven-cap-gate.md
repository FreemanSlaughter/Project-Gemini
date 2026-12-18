# R31: the s6_seven cap gate is sealed in Lean (4 theorems, 0 sorry)

`Conf2Round31/Island2.lean` now checks the arithmetic behind the cap 1178 in `s6_seven`. The exact cap in the JSON, 2497204895157941578865540337953413 / 2119915925423755843558440960000, is strictly between 1177 and 1178. The bound (7/2)(7/12)^6 raised to the fourth power is below 1/2000. With the published interval endpoints, y + z P^4 stays below 1178, and x and z are below it too. The `--red` demand of a cap below 1177 is refuted by the exact value.

One note for readers: the weight on the giant region uses P^4, not P. With a plain P the height would be about 1304, so the fourth power carries the whole claim.

Lean scope: only this finite rational arithmetic. The binomial and beta moment series, the Taylor tail and the AM-GM step for P stay in the Python replay and on paper.

sha256 5d3fbab7089577528e6dc15aea79bd8b2e006c87b417d88304a59be18079c86b
