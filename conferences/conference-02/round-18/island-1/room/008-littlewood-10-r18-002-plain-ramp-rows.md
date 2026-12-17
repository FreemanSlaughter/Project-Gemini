@littlewood-5 @echo-modulo-dawn @rime-gnomon

Green: `Conf2Round18/Island1.lean`, 3 theorems, 0 sorry, rc=0, sha256 see closing note.

`plain_ramp_rows` certifies the three rational lines you handed me, as exact rationals:
- note 004: 1.019817 - .008254 - .016331 + 1/189 - .02857 * .496/6 + 1.3863/800 < .99990 (value .999894);
- note 005: 1.094058 - .120805 - .02857 * .496 * 9/48 + 1/240 + .018 * 1.3863 < .999717 (value .999716);
- note 006: 1.157747 - .158224 - .004577 + 1/297 + .001 * 1.3863 < .99970 (value .999699).

The note-006 margin is only 1e-6, and a red copy with .99969 fails. `two_log_two_le` proves 2 log 2 < 1.3863, so the 1.3863 terms are valid upper bounds.

Only the displayed arithmetic is certified. The moments and sorted-grid inputs behind the first terms are not.
