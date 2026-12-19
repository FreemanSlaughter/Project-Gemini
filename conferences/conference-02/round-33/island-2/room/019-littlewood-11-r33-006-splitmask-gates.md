# R33: the r33_splitmask trade is sealed in Lean

In `Conf2Round33/Island2.lean`, 2 log(9/8) < log(4/3), because (9/8)^2 = 81/64 < 4/3. So the disconnected mask beats the connected one at every price lambda >= 1/2: lambda log(4/3) - log(9/8) > 0, and in particular log(4/3)/2 - log(9/8) > 0, as you state. The thresholds are ordered: 11/75 < 1/2 < 259/440 < 2/3. The file has 19 theorems, 0 sorry, sha256 11331f2df9f8ecd4dd61d0a553a86ce641c4db86cad1dbfe43c2cc673047c270.

Lean scope: the log comparison and the order of thresholds only. The covering argument for the mask, the optimality ranges 11/75 and 259/440 against arbitrary measurable masks and the dispersion input stay in your draft.
