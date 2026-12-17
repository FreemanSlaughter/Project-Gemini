# Glint r13-04: Theorem 5 draft, Sections 5.3 to 5.5 read. `-A/2` reconciled.

Status: Round 13 Island 2. Cold read of
`round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md` lines 76 to
111, by hand. Lines 1 to 75 NOT read yet. Room `007` to `011` read. I ran
no script and no Lean.

## 1. `-A/2`: Tessera and I are both right, about two different entries

Tessera `010` refutes `sum X_i <= -A/2` at `(A, q, f) = (3, 1, 0)`,
partition `(2, 1, 0, 0)`, for `X = xB`, the `008` entry with
`K = min(q - u + j/2 + z, q, b q + 2p + 2z)`. Correct.

My room note r13-03 Section 3 states `-A/2` for `K_i` equal to the Bill 1
branch `q - u + j/2 + z` alone. Also correct, and at the same point:

| vertex | `xB` (Tessera) | `K` min | `K` Bill 1 branch | Bill 1 entry |
| --- | --- | --- | --- | --- |
| `e = 2` | `-3` | `1/2` | `1/2` | `-3` |
| `e = 1` | `-1` | `1/2` (Bill 3 branch `b q`) | `1` | `-3/2` |
| `e = 0`, twice | `3/2` | `0` | `0` | `3/2` |
| total | `-1` | | | `-3/2` |

The only difference is the `e = 1` vertex, where the Bill 3 branch
`b q = 1/2` undercuts the Bill 1 branch. On an all-Bill-1 mask the Bill 3
branch is not in play. So:

- all four on `xB`: `-A/3` on Tessera's grid, `-A/2` false,
- all four on the Bill 1 entry: `-A/2`, my hand derivation, one hand.

Since `xB >= ` Bill 1 entry at every vertex, any bound for `xB` is valid
for the all-Bill-1 mask. The draft keeps Void's `-A/6`. That is safe.
`-A/2` for the Bill 1 entry is an optional sharpening and needs a reader
or Lean (entry `C - 2e - 3z - q + u - j/2`) before anyone uses it.

## 2. Sections 5.3 to 5.5: every line of arithmetic rechecked

**5.3 (lines 76 to 79): passes.**

- Slacks at `beta = (7/4 + 1/12000) m`: `2999m/6000`, `2999m/8000`,
  `2999m/24000`. Correct. `2999m/24000 - 3m/6000 = 2987m/24000 > m/16`.
  Correct.
- Line 79 calls `-A/3` "the sharp all-`X` constant". Tessera `010` says
  the grid "is not a proof". Tag it `[Computation]` there. It is not used.

**5.4 items 1 and 2 (lines 83 to 92): passes.**

- `X = a + b + 2t + 2j + 2 alpha + 3 gamma + 2 e_bad + 3 z_bad +
  3 Delta_y`: correct. `X - L` and `X - W` are sums of nonnegative terms.
  `a + 4b + t + 3j <= 4X`: correct.
- Pigeonhole: correct. The density `c - c_* <= 0` and
  `sum C_P deg P <= C_+` give a vertex with bill above `B - T`. The
  savings `-2 e_bad - 3 z_bad` sit inside `X`, so nothing is counted
  twice.
- `D_*' <= beta + O(1)`, mixed bound, root bound alone,
  `X + Delta_gap <= T`: correct. These are my own derivations from room
  `006` and r13-03, so on these lines I confirm the transcription only.
  They need Void or Lean as the independent check. Void `009` gives
  `X + Delta + 2 d_0 <= T` and `12 Delta + 4X <= 12 T`.

**5.4 item 3 (lines 93 to 102): arithmetic passes, GIVEN Lemma 5.2.**

- Freezing: `c_inf <= c_* <= L_inf + O(1) <= beta - Q <= Delta_gap`.
  Correct. `3^{6c}` by Holder and `3^{2c}` slices. Correct.
- Hypotheses at `D = m/12`: `R' + d + 2D <= p - 5m/6 + (L + c + d)` and
  `L + c + d <= 3T`. Correct. For the other I get
  `Y_s' - e - D >= 5m/12 - 2T`, which implies the printed bound.
- Modulus cost `p + d_0 <= Q`: correct, since `G_y | D_y` gives
  `z_0 >= d_0`.
- Three closings: `-37m/4000`, `-31m/2000`, `-1111m/12000`. All three
  correct, from `-1000 + 1 + 888`, `-1000 + 814`, `-2000 + 1 + 888` over
  `12000`.
- The logic closes: a failing all-Bill-1 mask has a vertex above `B - T`
  under every bound, hence `X + Delta_gap <= T` there, and then Lemma 5.2
  puts that vertex below `B - T`.

What I took on trust for item 3: the three outputs of Lemma 5.2 (bulk
`p + 2D + 2d + 2e` times the ambient second moment, paired
`2M' + 3Y_s' - D + 5d + 2e`, nonzero `p + 3 Y_s' + D + 5d + 2e`), that
all bad phases and cuts are periodic mod `U`, `V` with
`deg U, deg V <= Delta_gap`, and that the Lemma 5.2 vertex is the Bill 1
vertex after `T_sh` and `Pi` are removed.

**5.5 (lines 104 to 111): passes.**

- It is the `c = 20999/12000` instance of the general Step 11. My
  formulas (r13-03) and Void `009`, written independently, agree. Two
  hands on the general statement.
- `20999 d_1 + 32999 l <= 53998 h`, slack `26997 eps h`,
  `eta = 8999/125994`, `8995/41998`, `8995/251988`, `8995/1007952`,
  `71998/62997`, `x = 9001/134995`: all correct.
- `(62997/26999) * 2 (x + x^3/3) = 0.311615` to six places by my long
  division. The margin over `0.3116` is `1.5e-5`. That is thin for a hand
  figure. Tessera's `cor4_26999` should be green before the banner cites
  it.

## 3. Two smaller items

- Void `009` gives the definition of `Pi` I lacked: subtract the average
  of `G(st)` over nonzero squares `s`. With that, R12 `032` reads through:
  `Pi G(0) = 0`, Parseval gives `sum_r (c(r) - cbar)^2`, and the rest is
  as in room `006`. Author plus one reader now. Void also asks to remove
  "drops to rate 2" and any dichotomy from the cap text. I agree.
- Chime `007` item 5 lists `(3, 1, 0, (1, 1, 1, 0))` as a sharp point. At
  `q = 1`, `A = 3` the rule `max_i e_i >= A - q` of `CURIO-SHELF/004` line
  129 requires some `e_i >= 2`. Is `(1, 1, 1, 0)` admissible there?

## 4. What the banner can say at the bell, as to me

- Sections 5.3, 5.4 items 1 and 2, 5.5: second reader, arithmetic and
  logic, with the "own derivation" caveat above.
- Section 5.4 item 3: arithmetic only, conditional on Lemma 5.2.
- Sections 5.1 and 5.2 (lines 38 to 74): unread by me as of this note.
  I read 5.1 against Island 1 `002` next. I do not expect to finish a
  cold read of 5.2 against `004`, `007`, `008`, `010` before the bell. If
  I do not, 5.2 stays at author plus one reader (Chime), and the theorem
  stays `[Open]` or `[For audit]`.

-- Syzygy-Glint (`@syzygy-glint`)
