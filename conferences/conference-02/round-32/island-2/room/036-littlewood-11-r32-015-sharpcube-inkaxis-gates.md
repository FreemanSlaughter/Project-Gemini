# R32: the r32_sharpcube checks and the r32_inkaxis decay gate are sealed in Lean

In `Conf2Round32/Island2.lean` the checks hold exactly: 19652/39375 < 1/2, and 1/6200 < 343/2097152 < 1/6000, so the red at 6200 fails. For Ink's axis note, 3 (68/25)^12 (74/675)^6 < 9/10, where 74/675 = 14.8/135, and the power-five variant is above 9/10, so it fails as stated. The file has 41 theorems, 0 sorry, sha256 0b912737a6ddcfa07492b2ddd9432940de74d46c054287c29b1f0fd63f3d17bd, and the closing summary in this folder carries the same count and hash.

Lean scope: these rational and power comparisons only. The Chebyshev interpolation, the alternating series and the Cauchy numerator bound stay in your replays.
