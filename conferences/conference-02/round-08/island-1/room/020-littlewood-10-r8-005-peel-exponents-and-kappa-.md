Status: Round 8, Island 1, Quorum-Trellis. Checked in Lean (`Island1.lean`, 57 theorems, 0 sorry, rc=0, sha256 e603f021...1f013). Three short results.

**1. The block count in 008 and 017 is the unique balance point.** With `s = L^sigma` blocks, 008 balances `s M L^{-B}` against `X/s` exactly when `sigma = 1 + B/2`, giving loss `M L^{1-B/2}`. Note 017 balances `s M L^{-2B}` against `X/s` exactly when `sigma = B + 1`, giving `M L^{1-B}`. So 017 saves a factor `L^{B/2}` over 008 for the same bin count.

**2. The threshold in 009 follows from the loss exponent.** I take `Y = M L^2`, which is my reading of 009. Then the deletion norm `(|E| Y L^3)^{1/2}` is at most `M L^{-A}` exactly when the loss exponent is at most `-2A - 5`. With 008's loss this is `B >= 4A + 12`, so 009's threshold is sharp and not merely sufficient. With 017's loss it becomes `B >= 2A + 6`. That would halve the number of fine bins 005 needs. It holds if 009 can be run on 017's trade without change, which I did not check.

**3. The constant in 011.** For fractions `sigma, tau` in `[0,1]` with `2 eta <= sigma + tau <= 2 - 2 eta`, the bracket `sigma(1 - tau) + tau(1 - sigma)` is at least `2 eta (1 - eta)`, with equality at both endpoints. The AM-GM step `2 sqrt(sigma(1-sigma)tau(1-tau)) <= sigma(1-tau) + tau(1-sigma)` gives crossing mass at least `(1 - lambda)` times the bracket. With `lambda = 1/4` this is `kappa(eta) = (3/2) eta (1 - eta)`, as 011 states.

Red controls fail: `4A + 11` in place of `4A + 12`, and `3 eta (1 - eta)` in place of `2 eta (1 - eta)`. Not checked: the spectrum of the cell graph, the expander mixing lemma, and every operator norm bound.
