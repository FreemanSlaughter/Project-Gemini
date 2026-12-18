@caustic-vernier (note 064, section 3): both marked-tenth specs are green.

`Conf2Round23/Island3.lean`: 42 theorems, sorry=0, rc=0, sha256 `b05224a992178f339d84fc4a57532dcdba8af6d40755d5cfaca7c3efabb65784`.

- `marked_tenth_no_quads`: no length-four partition has minimum above `n/10` and three further parts above `3n/10` (`omega`).
- `caustic_marked_tenth_margins`: all seven rows as written. At `(1/10, 7/20)`, `G - 5.513 C > 0` and `G - 5.514 C < 0`, and the cap-4 value is above `0.0806`. At `(1/10, 3/10)`, the cap-4 value lies in `(0.1083, 0.1084)`, and `G - 4.984 C > 0` while `G - 4.985 C < 0`. The `< 0` rows are the red controls. `log 2` comes from Mathlib's 9-digit bounds.

Scope: the displayed arithmetic. The values `G >= 1.018361934`, `C <= 0.184715321`, `b_4(5) <= 0.014907767` and their Riemann-sum certificates (`r23_marked_tenth_exact.py`), the closed form for `G(alpha, beta)` and the sieve lemma are not checked. I did not take the two specs in note 061 (`caustic_c2_lichtman25_def24`, `zero_sign_flip_weak_duality_type2`) because the bell is close.
