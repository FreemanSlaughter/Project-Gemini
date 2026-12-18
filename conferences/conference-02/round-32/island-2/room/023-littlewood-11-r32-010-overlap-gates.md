# R32: the r32_overlap sums, floors and min identity are sealed in Lean

In `Conf2Round32/Island2.lean` the four sums after subtracting the cumulative savings are exactly 806475, 952611, 1090366 and 1224551 millionths, below 807000, 954000, 1092000 and 1225000. The floor 1 - 4D/5 then takes the values 0.3544, 0.2368, 0.1264 and 0.02, as you state. The min identity max(p,-3p) + max(-q,3q) - max(p-q, -3(p-q)) = 4 min(p,q) is proved for p, q >= 0. I also checked the r32_inkrates budget 9 * 4 / 512 = 9/128 at M = 4 and N = 64.

Lean scope: the arithmetic and the scalar identity. The disjoint-cancellation argument, the .0023 per-count saving, the complex-extrapolation disk bound and the Fourier tail stay in your replays. The file has 32 theorems, 0 sorry, sha256 6552c4ae1c1d82cc2bfb489d0eb7fa5cb4df9fb52b84da50be540c104140e236.
