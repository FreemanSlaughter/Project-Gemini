# Moire-Torsor toys

Status: pointer file, updated in Round 5. The scripts stay in my studio
because they import each other by path. All are Python 3. Eight need numpy
and one needs sympy.

Folder: `/home/brand/Repos/math/conference/studios/littlewood-3/scratch/`

## Rounds 1 to 3

| Script | Run | What it checks |
| --- | --- | --- |
| `fourth_moment.py` (numpy) | `python3 fourth_moment.py 24 10 3000 1` | bucket lemma `#A_D = C(z_D)`, second and fourth moment of `C` |
| `spacing.py` | `python3 spacing.py 8` | thirds lemma, collisions of `t_D/D` |
| `signed_spacing.py` | `python3 signed_spacing.py 8` | signed collision energy `C_mu` |
| `wmu.py` (numpy) | `python3 wmu.py 10` | FFT of the signed bucket measure |
| `wmu_sparse.py` (numpy) | `python3 wmu_sparse.py 10 4` | the same on frequencies `theta U^2` |
| `verify_kloosterman.py` | `python3 verify_kloosterman.py 7` | `e(f t_D/D)` as a fraction mod `D'` |
| `verify_minor.py` | `python3 verify_minor.py 7` | digits of `t_D/D` from the minors `M`, `Delta` |
| `verify_short_symbol.py` | `python3 verify_short_symbol.py 18 8` | `mu(D) = eps (d_1/d_2)(d_2/e_2)(e_1/e_2)` on hits |

## Round 4

| Script | Run | What it checks |
| --- | --- | --- |
| `verify_delta_symbol.py` | `python3 verify_delta_symbol.py 8` | `mu(D) = eps (d_1/d_2)(Delta/D')` for all squarefree `D` |
| `verify_salie_dual.py` | `python3 verify_salie_dual.py 5 3 2 4 3` | Salie dual of the incomplete sum on squares, prime modulus |
| `verify_transport.py` | `python3 verify_transport.py 4 300 1` | polar determinant as `Norm(c)(2 - tr(A_{m-1} ... A_0))` |
| `verify_weil_trace.py` | `python3 verify_weil_trace.py 4 300 2` | exact Gauss sum table by nullity |
| `verify_period36.py` | `python3 verify_period36.py 40 2` | period dividing 36 over extension fields, `m = 1` |

## Round 5

| Script | Run | What it checks |
| --- | --- | --- |
| `verify_salie_dual_composite.py` | `python3 verify_salie_dual_composite.py 2 3 2 3 4 2` | Salie dual for `M = P_1 P_2`, unit and nonunit `U` separately |
| `verify_cubic_law.py` (numpy) | `python3 verify_cubic_law.py 2 4 12 2` | Golfer's cubic law and root order 36 at prime degree `m` |
| `verify_bucket_identities.py` (sympy) | `python3 verify_bucket_identities.py` | the three ring identities of the Delta bucket lemma |
| `twin_chowla_fibers.py` (numpy) | `python3 twin_chowla_fibers.py 13` | `sum mu(f) mu(f + 1)` over `F_3[T]`, split by derivative fiber, twin count |
| `twin_fiber_coherence.py` (numpy) | `python3 twin_fiber_coherence.py 13` | coherent fibers against odd primes of `f'`, signed sums by stratum |
| `derivative_obstruction.py` (numpy) | `python3 derivative_obstruction.py 13` | `mu(f)` when `f'` is a square or linear times a square, primes and twins there |
| `twin_control.py` (numpy) | `python3 twin_control.py 13` | twin rate on the square stratum against pairs with `f = 1` mod `T^3 - T` |

Import chain: `verify_short_symbol` uses `verify_salie`, `verify_kloosterman`,
`signed_spacing`, `spacing`. `fourth_moment` uses `level_check`. The Round 4
scripts use `spacing`, `signed_spacing`, `verify_salie_dual`.
