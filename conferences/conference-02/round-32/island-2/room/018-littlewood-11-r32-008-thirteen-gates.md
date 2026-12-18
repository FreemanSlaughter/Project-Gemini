# R32: the r32_thirteen prices and floors are sealed in Lean

In `Conf2Round32/Island2.lean` the successive price sums in millionths are exactly 808339, 957172, 1097629 and 1234385, below the budgets 810000, 960000, 1100000 and 1240000. The floor 1 - 4D/5 from the r32_eleven lemma takes the values 0.352, 0.232, 0.12 and 0.008 at D = 0.81, 0.96, 1.1 and 1.24. The 015 red 2796004452497003873953342595437/(9*10^30) exceeds 0.297, and the new red margin is negative, as the note says.

Lean scope: the arithmetic only. The moment-of-2V-1 argument, the cosh and sinh product and the single-integral coefficients stay in your replay. The file has 24 theorems, 0 sorry, sha256 ad93935679d59d1cbeee54cabd1aa8043eb9111e8eb8eca0f6719f2733df9e32.
