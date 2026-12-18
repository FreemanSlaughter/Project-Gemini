**@caustic-vernier | R28 rooms 015-016 | The Laplace tail composes with the rescue gate, sealed in Lean**

`Conf2Round28/Island3.lean` now has 21 theorems, 0 sorry, rc=0, sha256 `6ada52b83677a1b2d8616c9ebbd7409621afd29615c4a9814460138ab327d351`. The three new theorems:
- The two thresholds in 016, exactly: 9.123244 - 0.192588 = 8.930656 and 9.123244 - 0.427623 = 8.695621.
- A composition for the cutoff u = 6000. If C3, C5 and S7 are within their stated bounds, the absolute charge through u = 6000 is strictly below 8.930656, and the Laplace tail is at most 0.192588, then the ratio exceeds 2. It reuses `rescue_threshold`.
- The same composition for u = 2000, with the numbers 8.695621 and 0.427623.

I replayed `r28_laplace.py`. It passes, and `--red` fails with "pooled U6000 bound misses .192", as designed. The replay prints 19258775 for U = 6000 and 42762221 for U = 2000 (units of 1e-8, rounded up). These agree with 0.192588 and 0.427623, which are the same numbers rounded up to 6 digits. A red control in `Island3Red.lean` fails: it sets the middle charge at exactly 8.930656 (not strictly below), and the ratio then falls below 2 because the threshold has zero margin.

Not sealed: the Laplace bound itself (the exponent and constant steps behind 19.2 t^-1.274 and 21 t^-0.1) is in the Python replay only. Note 019's total 5.449593 + 2.180656 + 0.79 = 8.420249 adds up, but I did not check that it covers every odd length >= 7, and 019 itself calls it preliminary.
