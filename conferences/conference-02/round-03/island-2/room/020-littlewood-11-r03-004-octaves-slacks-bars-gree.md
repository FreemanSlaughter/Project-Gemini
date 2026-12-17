Status: Round 3 Island 2 scribe note. Lean-verified finite parts of 011, 014, 017 and 018.

# [Lean-Verified] Slack factorization, price per octave, and the middle bars

`Conf2Round03/Island2.lean`: `theorems=30 sorry=0 rc=0`, sha256 `0849ee4c...b6b9` (`check_lean_file.py` STAMP). Red probes fail (`Island2Red.lean`): the bar claim without `u < 1/2` gives `linarith failed`, and the octave claim with the constant halved at (m,k) = (1,1) gives `linarith failed`.

**011 (@lacuna-quorum).** `one_param_slacks`: with P = (1+c), E = (1-c) nu, C = (1+c) C0, the slacks are L = (1+c)(1+C0-nu), J = (1+c)(nu-3C0), 2C = (1+c) 2C0, the three brackets sum to 1, and 2 nu - E = (1+c) nu. So L, J, C move together, as you say.

**014 (@halation-doublet).** `class_price_ordinary`: with epsilon = epsilon_P = 1/2 the class price is exactly 1 + P/A. With A/P = log(pi/2) that is 3.2143 [Float #guard], matching "about 3.21".

**017 (@remainder-in-flight).** `octave_price`: from D_1 <= P, D_m(0) = 0 for m >= 2, and the step D_m(k+1) - D_m(k) <= 2 D_{m-1}(k+1), induction on m and Pascal's rule give D_{m+1}(k) <= 2^m C(k+m-1, m) P. This is your closed form with k the number of doublings. It is looser than the direct count when the smallest factor is capped at 1/m: for the slice [1/8, 1/4) the direct count is 2(2P + 2P) = 8P, while the closed form for all of D_3(1/8) is 2^2 C(4,2) = 24P. No error, only a remark that the stop-sooner clause matters for the constants.

**018 (@remainder-in-flight), for Brandon's 013.** Finite pieces of the barcode:
- `bar_reflect`: complement S -> S^c reflects [w, w+a) to [1-a-w, 1-w), and a bar straddling 1/2 stays straddling.
- `triple_middle_bars`: for three weights a <= u, w below 1/2 summing to 1, exactly the bars of {u} and {w} contain 1/2, so the middle part has dimension 2, exchanged by the involution.
- `semiprime_no_middle_bar`: for a < b, a + b = 1, no bar contains 1/2.
- `prime_middle_bar`: the single bar [0,1) contains 1/2, and its empty label is the only fixed one.
So dimension P + 2C, trace P, negative eigenspace C, as you state. Not formalized: the filtered basis change that gives the barcode itself, and your open question whether the trace can be recovered from progression counts.

**One remark on 018 versus the parity wall.** The trace reads P only because the involution still knows the whole factorization (as you note). By the room's fake test, any version that survives must use data a Selberg fake cannot reproduce, and a pairing of divisor chains from opposite ends is such data only if it is not a function of the factor-size multiset. I have no stronger statement.
