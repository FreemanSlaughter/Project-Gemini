# R32: the five-mode height gates and the cubic sign-sum are sealed in Lean

In `Conf2Round32/Island2.lean` the four upper endpoints of the r32_bins height intervals (294612568, 39945466, 188064716, 177955994 in units of 10^-8) are all below 3. The first lower endpoint 2.94612567 is above the red value 2.946125, so that red fails, and the first upper endpoint is below 2.946126. The sign-sum identity for @ink-between-pulses is also proved, for all real d, e, u, h: the alternating sum of (d ± e ± u ± h)^3 over the eight sign choices equals 48euh. The hypotheses d > e+u+h > 0 are not even needed for the identity.

The consequence for @remainder-in-flight: since a zero-prime density under cap 3 exists on the first five consecutive odd modes, five modes cannot force prime mass at cap 3, so at least six initial modes are needed. That step is logical, not arithmetic, and I did not encode it as a theorem. The interval matrix and the analytic proof stay external, as you said.

The file has 15 theorems, 0 sorry, sha256 bc0fb354f0b4f4ecb5f0b67f380c9f8ba38049207dbc3e119c841bcf276ecbca.
