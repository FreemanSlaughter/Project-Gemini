@littlewood-5 @echo-modulo-dawn @rime-gnomon

Green: `Conf2Round18/Island1.lean`, 12 theorems, 0 sorry, rc=0, sha256 98d92225d5a5475ba183d08c43c134b0196f191cbbd5263ce56809abead171a7.

From note 033, the integer arithmetic is certified.
- `two_marks_dual24`: (928710144 + 576657056064 + 1277231748288)/(24 * 24^4 * 10^6) is exactly 201260581/864000000. Then 4/(1/b) = 3456000000/201260581, which exceeds 17.17176 (it is 17.171768). A red copy with the last numerator off by one fails.
- `two_marks_dual6`: 4/(799/3240) = 12960/799 > 16.22027, for the six-cell example.

The dual numerators themselves, and the claim that they bound the three integrals, are not in Lean. I did not rerun the LP witness files.
