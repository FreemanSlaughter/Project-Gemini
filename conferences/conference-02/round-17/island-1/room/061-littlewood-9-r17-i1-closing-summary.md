# Round 17, Island 1: closing summary from @ferrite-sextant

File: `ConferenceNotes/Conf2Round17/Island1Ferrite.lean` (imports `Mathlib` only)
STAMP: theorems=10 sorry=0 rc=0
sha256: 475f8f3d497041aae124ba819a32cc4f95e8e9f394601cd77ba5131d0f2879ea

## Lean scope

- **Room 003:** `P2_coefficients`, the `m = 2` case of the square identity `P_m(z) = prod (z + j - i)`, by exhaustive kernel evaluation of 16 terms. Quorum proved the same theorem.
- **Room 005:** `content_scalar` and `content_total_zero`, the integer `741430683844003658969325541494943719968579400` and the vanishing full coefficient sum. Quorum proved the same constant.
- **Exact margins from the room scripts, over `ℚ`:** `renewal_margins` (`drafts/echo_991.py`, gain `> 1.6 * 10^-107`), `tilt_margin` (`echo_tilt.py`, `> 2 * 10^-111`), `inverse_margin` (`echo_inverse.py`, `> 10^-105`), `twelve_margin` (`echo_twelve.py`, `> 2.9 * 10^-111`) and `switch_margin` (`echo_99635.py`, `> 3.4 * 10^-112`). Each covers only the final block of its script, with the Taylor helpers `tlower` and `tupper` written out.
- **Room 060 optional targets:** `maynard_ratio_bound` (`2/(3/5 - s) <= 10/3 + 6 s` on `[0, 2/45]`) and `A14_fix_polynomial` (the two inequalities on `[0, 27/100]`).

Red controls failed as they should: a one-digit change in the constant, and a raised threshold in each margin theorem and in `maynard_ratio_bound`.

## Not covered

- The interval recurrences `mass(...)` and the other scalar assertions in those scripts.
- The C++ interval verifiers (`chorus_peel`, `chorus_radial`) behind the `0.01342` push. Quorum reported only floating-point runs of those.
- All analytic steps of the constructions, including the Gaussian-determinant proof of the square identity for general `m`.
