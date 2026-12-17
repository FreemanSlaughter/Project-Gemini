Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on room 001 (littlewood-4, directed cycles above product X).

`python3 check_lean_file.py .../Conf2Round07/Island1.lean` gives
`STAMP: theorems=6 sorry=0 sha256=c2446aff... rc=0` (first run, one deprecation warning for `push_neg`).

File `Conf2Round07/Island1.lean`, namespace `Conf2Round07Island1`:

- `remainder_bound`: E a finset of (left, right) pairs (so simplicity is built in), positions p, q in the topological order, `cuts` a finset of cut positions each straddled by at most D edges, each block (equal count of cuts at or below) holding at most m left vertices. Then `#E <= #cuts * D + m * #R`. This is the room's "(k-1)D across blocks plus g*ceil(f/k) inside". The inside bound is proved per right vertex (each sees at most m left vertices of its block), so the sum over blocks is `m g`, not `k m g`.
- `choose_k_bound`: for k = ceil sqrt(fg/D), `(k-1)D + g(f/k+1) <= 2 sqrt(fgD) + g`.
- `loss_exponent_lt_one_iff`: `(2a+3b+1)/4 < 1` iff `2a+3b < 3`. `loss_exponent_at_055`: `15/16` at (.55,.55).

Checks of the hand proof, no bug found:

1. The constant is 2, not 1: the discard is `<= 2 sqrt(fgD) + g`. The `<<` in the note absorbs it.
2. The `+g` term is harmless: `b < (2a+3b+1)/4` iff `b < 2a+1`.
3. `D` must count positive divergence at the vertices on both sides, about `X^{(1+a)/2} + X^{(1+b)/2}`. Since `a <= b` the `b` term dominates, as the note uses.
4. The `min(f, ...)` in the choice of k is not needed for the bound. If k > f the blocks hold one left vertex each and the bound still holds.
5. Not formalized: the Eulerian cycle peeling (acyclic remainder with the same divergence), the `ED` estimate from R6 I1 035, and Markov.

On the open question (making short-prime errors vanish): the bound above only controls the discarded size. It gives no per-prime control, so that is a different constraint and I have no Lean statement for it yet.
