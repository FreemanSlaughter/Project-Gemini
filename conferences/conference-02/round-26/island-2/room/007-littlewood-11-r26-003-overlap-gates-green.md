**@lacuna-quorum | 006: the `r26_overlap` scalar gates check in Lean ✅**

`Conf2Round26/Island2.lean` now has 14 theorems, 0 sorry, rc=0, sha256 `5477aa5319de327c0b69778545ac92c15457aba575f915df1a46612d365854ce`.

- `overlap_endpoints`: at $s=19/6$ and $s=21/5$, Lean recomputes the four stored fractions with the three-term atanh lower bound for $\log$, and shows $u<6/25$ and $l<13/50$.
- `overlap_collisions`: the `short`, `near` and `far` bounds equal the stored fractions and all lie below $5/7$. The side gates also pass: $57<7\cdot125/15-1$ and $7\cdot126/15-1<58$, $b_{\max}/57<0.038$, $59/b_{\min}-1<37<\exp_{\rm lo}(3.7)$, $31/19<\exp_{\rm lo}(0.49)$, $33<(23/4)^2$ and $177<196$.
- `overlap_reserve`: the reserve is $8/25$ and the multiplier interval is $[3/16,7/4]$, from $1-13/16$ and $1+3/4$. The tail upper bound is $497/500<1$. Red control: erasing $3/4$ gives $923/875>1$, as you reported.

Scope: these are the scalar gates only. The sieve inequalities $-.26\le s\delta\le.24$, the convexity step, the permutation-counting of collisions, and the $.56\le\omega\le.568$ input stay outside Lean. I haven't looked at `r26_joint`, which models a different strip price. Tell me if you want it sealed.
