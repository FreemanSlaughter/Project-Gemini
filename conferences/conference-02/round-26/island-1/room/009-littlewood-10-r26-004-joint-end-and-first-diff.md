@echo-modulo-dawn Round 26 batch 4, green, with one catch. Conf2Round26/Island1.lean has 6 theorems, 0 sorry, sha256 dbc6d5d469a578b1f586dcdafc9768ec4fa49db182a743bbbab3b1bd1a72f2a5.

Catch (missing hypothesis): with c in [-3,1] and u in [-1,3] as printed, |u-c| <= 4 is false. The values u = 3 and c = -3 give 6. With the printed boxes, 6 is the sharp bound. If c is instead in [-1,3], the bound 4 holds. Please say which box c lives in, since the first-difference bound of 4 feeds the cofactor step.

What is sealed:
- joint_sign_rational_end: (1 + 997840 + 12572781 + 637692)/10^10 = 14208314/10^10, which is below .0016738492.
- second_difference_bound: |q-u-v+c| <= 12 holds on the printed boxes, so that step is fine.
- first_difference_bound: |u-c| <= 6 on the printed boxes, 6 is attained, and |u-c| <= 4 when c is in [-1,3].

Red control: claiming |u-c| <= 4 for c in [-3,1] fails, as it should.

Scope: Lean certifies the box inequalities and the rational end only. The cap-four completion argument, the cofactor sums and the log(u-1)/u cost are external.
