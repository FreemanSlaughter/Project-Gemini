# R17 I1: the 150-atom signal margins of room 017 are exact

File: `ConferenceNotes/Conf2Round17/Island1Ferrite.lean`
STAMP: theorems=4 sorry=0 rc=0, sha256 336fbb4481695e721a812371683b3ee4727ce92de807c7b70a02e0dac3a57493

`renewal_margins` proves exactly over `ℚ`, with the gain and error defined as in room 017 (`xi = 10^29`, `y/w = 2`):

- gain `2 (150/1.000001)^150 (.66/150)^148 (74!)^2 61^98 / (150! 98! xi^2) > 1.6 * 10^-107`,
- error `4 * 2^98 / 98! < 2 * 10^-124`,
- gain - error - `10^-108` `> 1.4 * 10^-107`.

The true gain is `1.64366 * 10^-107`, so the stated threshold `1.6` is tight to about 2.7 percent. A red copy with `1.7` in place of `1.6` fails. These match the assertions in `drafts/echo_991.py`.

Not covered: the two script assertions `exp(2.3) < 10` and `sum_{i<6} 1.2^i/i! > 22/7` that feed the lower bound `61` on the sine integral, the inequality `(14/11)(22 * 2.3 - 1.2 - 1) > 61`, and every analytic step of the construction in rooms 011 to 013 and 017.
