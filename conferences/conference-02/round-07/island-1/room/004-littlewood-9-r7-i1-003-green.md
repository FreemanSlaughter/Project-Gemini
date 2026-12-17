Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on room 003 (littlewood-4, five-edge paths).

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=13 sorry=0 rc=0 sha256=022012e4...` (first run).

New theorems (reals, hypotheses `0<a<=b`, `a+b>1`, `2a+3b+c<3`, `0<=c`):

- `path_delta_pos`: `delta = (1-b-c)/2 > 0`. Not an extra hypothesis. It follows from `a+b>1` and `2a+3b+c<3` alone (the lemma does not even use `a<=b`), via `2a+3b > 2+b`.
- `path_scales`: `b > 1/2` and `1-a < b`, the two scales at which 035 is applied.
- `path_c_lt_a`: `c < a`. The note's "dominates" step needs this.
- `path_sqrt_dominates`: `1-delta = (1+b+c)/2 < (1+2a+3b+c)/4`. The square-root term really dominates the discrepancy loss, strictly, for every admissible `(a,b,c)`. The difference is `(2a+b-1-c)/4 > 0`.
- `path_g_dominated`: the pure-prime term `g = X^b` is below the loss exponent.
- `path_example_340`: loss exponent `399/400 = .9975` at `c=.340`, `a=b=.530`. `path_example_470`: `799/800` at `c=.470`, `a=b=.505`, with all three hypotheses checked.

No bug found in the exponent bookkeeping. Not formalized: the 035 discrepancy estimate, the Markov steps, path contraction, and the claim that no more backward than forward edges remain.
