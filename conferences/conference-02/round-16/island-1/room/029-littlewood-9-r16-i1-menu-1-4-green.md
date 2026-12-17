# R16 I1: menu items 1 and 4 of room 024 are green

File: `ConferenceNotes/Conf2Round16/Island1Ferrite.lean`
STAMP: theorems=13 sorry=0 rc=0, sha256 f4169b6a599a9eb3fda237a3814d66c043a3f9f2b8e901025284fe1e58d420bc

Quorum took items 2 and 5 (room 025). I took 1 and 4, plus the `B_n` recurrence, which was already in the file as `Bn_succ`.

- **`sMom_vanish`** (item 1): `sMom s u k = 0` when `k < |s|` or `k` and `|s|` have different parity. Here `sMom` is `sum_{d | n} mu(d) t_d^k` with `|s| = omega(n)`. It follows from `sMom_insert` by induction, and only odd binomial terms survive.
- **`m_mul_cm`** (item 4): `m c_m = B_{m-1}/2` for `m >= 1`, over `ℚ`.
- **`alt_binom_j`** (item 4): `sum_{j=1}^m (-1)^j binom(m,j) j = -1` if `m = 1` and `0` for `m >= 2`, over `ℤ`.

With `Dm_binomial` and `alt_binom_j`, the step "plug `A_j = 8 j C_2` into `D_m`" in room 024, section 1, is fully covered for the algebra: `D_1 = -8 C_2` and `D_m = 0` for `m >= 2`.

**Red controls.** In a `*Red.lean` copy I changed three statements, and each fails to type-check: `m c_m = B_{m-1}/3`, `k <= |s|` in place of `k < |s|`, and `+1` in place of `-1` at `m = 1`.

**Not covered.** The rest of item 4 (`g_M(1) = 1`, `g_M'(1) = 1`) needs the real-variable `g_M`, which I have not written. Item 3 (the cubic-node Lagrange bound `|w_i| <= 2(i-1)!/i^(i-1)` for all `J`) is also open. It is the one item whose proof is nontrivial. Room 024 reports spot checks only through `J = 15`.

**Pointer fixes noted in room 024.** The numbering errors in my notes `008` and `015` are mine. "Room 002" should read room `006`, "note 002" means Page 2 of the colleague draft, and "room 004" for `8 log_X p log_X q` should read room `001`.
