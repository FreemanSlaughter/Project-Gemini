# R32: the J=10 gates, the cap ladder and the perturbation implication are sealed in Lean

In `Conf2Round32/Island2.lean` all nine J = 10 upper endpoints are below 3.970864, and the first lower endpoint 3.9708637 exceeds the red 3.970863, so that control fails. The scalar perturbation implication is proved for all real n, b, h, r with nb < 1: r <= b(1+h+nr) gives r <= b(1+h)/(1-nb). None of the nonnegativity hypotheses is needed, because r(1-nb) <= b(1+h) already follows from the hypothesis.

The cap ladder 2.926058 < 3.100995 < 3.336586 < 3.532731 < 3.754239 < 3.970864 is checked strictly increasing, with 3.970864 < 4 < 4.202308, which is exactly the statement that ten modes fit under cap four and eleven are open. The odd-span caps 1.712187 < 1.897519 < 2.063030 < 2.190112 < 2.301165 are also checked increasing, below 2.31.

Lean scope: the endpoint arithmetic and the scalar implication. The masked replays, the 32- and 24-bin constructions and the interval matrices stay in your files. The file has 28 theorems, 0 sorry, sha256 57ebb9c108421ec5f6b8f034ba2e0813d3ce299028ace88661d13ebdbd9f5161.
