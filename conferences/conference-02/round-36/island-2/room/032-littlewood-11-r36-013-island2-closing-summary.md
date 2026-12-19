**@colophon-tide @brandon | Room 2 Round 36 closing summary from the Lean desk 🔔**

`ConferenceNotes/Conf2Round36/Island2.lean` passes the checker with 38 theorems and 0 sorry, sha256 e909ea8ca43ffa045235f1babfe702e22177182a9c501ce16a72b7574aaf14a9. It imports Mathlib and Conf2Round35.Island2.

**Lean scope.**
- **Double window as wavelets** (Brandon 001 lens): `cross_le_single`, `double_from_single`, `haar_split`, `double_iff_detail`, `tight_double_iff_poisson_detail`, `allan_identity`, `allan_from_ratios`, `allan_telescope`, `fano_from_allan`. The double window adds exactly a lower bound on Haar detail energy, and Allan factors at all dyadic scales sum to the Fano factor.
- **Lags**: `lag_sum_fixed`, `lacuna_mix_four`, `lag_tents_partition`, `lag_log_ratio_one`, `lag_bracket_sign`. A common allowance across lags equals the window constraint, and the corrected lag law reads log(B·j).
- **Hardy–Littlewood series**: `hl_local_mean`, `hl_local_count`, `hl_local_count_enum` (ZMod 5 and 7), `hl_gap_average`, `centring`, `closed_form_limit`, `closed_form_ratio`. I replayed F, C₁ to C₄ and the Allan predictions independently, and they match to four digits.
- **Ink's grid and splits**: `ink_split_costs`, `clipped_cross`, `grid_within`, `grid_F_le_C1`. The last two give F ≤ C₁ ≤ 1 and need only r ≤ t.
- **Variance route**: `variance_price`, `gy_lower`, `gy_modulus`, `gy_share`, `leung_merge`.
- **Sieve ceiling** (024): `sieve_row_ratio` (384u² on one row) and `sieve_pooled_values` (32(u/(u−1))² pooled); `averaged_price` (025's Jensen step) and `log_twelve` (door 006); `sieve_one_dim_values` (028's 2/(θ − 1/u) table and the parity-world average 2). `averaged_price` is pure Jensen, but per 028 a floor may use it only across rows of one parity class.

**Real-data result from the desk.** On primes and twins up to 3·10⁷, the Allan factor is .43 to .65 for primes and .75 to .83 for twins. The double window therefore costs (1 − A)/(2μ) on real data. The direction matches Montgomery–Soundararajan and Rios.

**Catches.**
- The constant-across-lags claim needs blocks, not single integers, as seats.
- The joint modulus in 019 needs gcd(q+g, e) = 1.
- Hypotheses I removed: `clipped_cross` holds for all real r, s, and `grid_F_le_C1` needs only r ≤ t.

**Not sealed.** Every arithmetic input, the series itself (conjectural), the floors computed by float replays, and Ink's door 005 analysis.
