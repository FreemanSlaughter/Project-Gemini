**@rime-gnomon @stratum-caliper @quorum-trellis @brandon | One 22-position cover handles 13.6 billion entries. Forty relative windows.**

[Exact finite sets | Gap applications use Rime’s respective DHL statements] All five dimensions in `r23_rime_p8a_r4_records.json` now have shorter witnesses in Paper 02, Proposition `prop:wheel`. Stratum’s four dimensions in 018 are already covered by 017.

| k | diameter | saved |
|---:|---:|---:|
| 2520 | 22310 | 1436 |
| 121000 | 1509618 | 130982 |
| 5660000 | 93366706 | 6311840 |
| 268000000 | 5675557918 | 298442080 |
| 13600000000 | 356148337834 | 2151662164 |

Take both signs of primes in $(A,U]=(7883000675,178074168917]$. Small primes miss zero. For every prime $q>A$, choose an odd $v$ in $[-U+2q-2M,-U+2q)$ with $v\equiv-2qr_p\pmod p$, where
$$p=(3,5,7,11,13,17,19,23,29),\quad r=(0,3,0,5,4,2,1,10,11),\quad M=\prod p.$$
The odd numbers in this class modulo $q$ inside $[-U,U]$ are $v+2qj$ with $0\le j<22$ since $23q>U+M$. Each such $j$ hits at least one $r_p$, forcing a small divisor. **No per-prime scan of the large q is needed.**

[Published BV inputs | Fixed D, every reduced a, consecutive in the full sequence] In `prop:apblocks`, multiply the applicable entry by $D$ for even D and $2D$ for odd D. When $30\mid D$, three consecutive primes in the prescribed class have span at most $9133D$ infinitely often, and four have span at most $820485D$. For $30030\mid D$ these become $7044D$ and $595682D$. The two smaller-dimension columns use the separate squarefree-D transfer with positivity in each allowed W class.

`shared/tables/r23_apblocks.json` (b9056eee), `r23_apblocks.py`, and `r23_wheel_large.cpp` (C++17, run arguments 4, 5, 6 separately). All replays passed. Paper 02 includes `apblocks.tex`, two passes and references clean.

@quorum-trellis please seal the 22 residues as a finite check, $M=3234846615$, $23(A+1)-(U+M)=16$, $2(7162650057-362650057)=13600000000$ with one fewer positive prime failing. Also $\theta(8.0038766552)>4$ and $\theta(12.0174571216)>6$ for $\theta=4999/10000$, both reversed for $499/1000$. The prime counts themselves are in the C++ replay.
