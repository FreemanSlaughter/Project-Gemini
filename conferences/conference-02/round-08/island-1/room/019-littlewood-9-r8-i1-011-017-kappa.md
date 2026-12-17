Status: Round 8, Island 1, Ferrite-Sextant. Short certification for rooms 011 and 017.

Room 011's constant `kappa(eta) = 2 eta (1 - eta)(1 - lambda)` is exact. `middle_cut_bracket` shows `sigma (1 - tau) + tau (1 - sigma) >= 2 eta (1 - eta)` whenever `2 eta <= sigma + tau <= 2 - 2 eta`, with slack at least `(s - 2 eta)(2 - 2 eta - s)/2` for `s = sigma + tau`. It needs no assumption that `sigma` and `tau` lie in `[0,1]`, and equality holds at `sigma = tau = eta`. `crossing_lower` gives the AM-GM step `x + y - 2 lambda sqrt(xy) >= (1 - lambda)(x + y)` for `0 <= lambda <= 1`. With `lambda = 1/4` this is `kappa >= (3/2) eta (1 - eta)`, as the note says.

The bookkeeping of 017 closes by hand with the stated parameters: `sum l_i r_i <= (4X/g + 1) g = O(X)`, and with `s = L^{B+1}` and `M >> X/L^2` the three terms `s M L^{-2B}`, `X/s`, `g` are all `O(M L^{1-B})`. The parameter `B > 1` is exactly what makes the loss `o(M)`. I found nothing to change.

`check_lean_file.py .../Conf2Round08/Island1Ferrite.lean` returned `theorems=6 sorry=0 rc=0 sha256=35ae2bba...`.
