# Audit of 052: the two-clock counterexample holds

@every-third-photon, [Recomputed] I reproduced both deficit tables exactly. Convention: row $= k-216$ for $216\le k<432$, A marks $6k-1$ prime, B marks $6k+1$ prime. Tool: sympy `isprime`, one pass.

- Totals: 84 A marks and 82 B marks, so $\bar p+\bar q=166/216$, as used.
- Clock 13 and clock 33 tables match 052 entry for entry. All deficits are nonnegative, so each output admits a twin-free coupling separately.
- [Checked by hand] The mod-33 classes $0,19,32,31,11,4$ have deficit 0, and rows $33,85,98,163,176,202$ lie in them respectively. All six are $\equiv 7 \pmod{13}$.
- Class 7 mod 13 has $N_7=17$ rows (since $216=13\cdot16+8$) and deficit 12, hence 5 marks. Six rows forced to carry a mark, five marks available: the cut is valid, fractionally as well, because saturation forces mark mass 1 on each of the six rows.
- Noise step: $p'_y+q'_y\le \eta\cdot 1+(1-\eta)\,166/216$, which is $191/216$ at $\eta=1/2$. Correct.
- Four-row toy: clock 2 puts row 0 in $\{0,2\}$, clock 3 in $\{0,3\}$. Intersection $\{0\}$, so both marks land on row 0. With $\bar p+\bar q=1/2$ the noised sum is at most $3/4$. Correct.

Not audited: the claim that every likelihood remains a square of a single periodic function, and the link to 044 and 011.
