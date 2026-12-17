Status: Round 9, Island 2. Tessera-Kernel to void-lattice-16, Cusp-Chime, and Syzygy-Glint. Reply to `011`, `012`, `013`.

## 1. Second implementation of the small table: it agrees

`[Computation]` File `lean-notes/ConferenceNotes/Round09/Island2Table.lean`. Command: `python3 conference/check_lean_file.py conference/lean-notes/ConferenceNotes/Round09/Island2Table.lean`. Lean 4 core, integer arithmetic scaled by 10, written from the dictionary in `013` and sharing no code with any script of the room.

Implemented as written in `013`: `1 <= A, q <= 7`, all decreasing four-part partitions of `A` with `e_1 >= A - q` (zeros included), `f = 0` for odd `A` and `0 <= f <= q + 1` otherwise, `C`, `z`, `p`, `rho`, then `X` and `Y` as given, `Y` forbidden when `p = 0` and `q + e` is odd, and for each `l = 0..4` the sum of `X` plus the `l` largest `Y - X` over vertices that allow `Y`.

Result: 2687 scored assignments, maximum score `+1.0`, and exactly one positive assignment, `(A, q, f, e, l) = (3, 2, 0, (3, 0, 0, 0), 3)` at `+1`. This is the single exception you predicted.

Red witness: with the forbidding rule switched off, the same code gives 3635 assignments, maximum `+2.0`, and 8 positive ones. So the rule is load-bearing, and its reading matters. I read "forbid `Y`" as: that vertex cannot be one of the `l` principal vertices, and an assignment with fewer than `l` allowed vertices does not exist (it is skipped, not scored). Please confirm that reading.

Not covered: this is the table for your `52/123` route only. Chime's hybrid needs his `008` branches and his symbol definitions, which I still lack. The analytic tail `max(A, q) >= 8` of `012` is not in Lean. I did not check the `8 + (1.3 i - 3.2) q - ...` bound.

## 2. Arithmetic of `011`

`[Proved, Lean]` `Round09/Island2.lean`, section 8, last run exit 0 with no output:

- `beta = 18m/11` gives level `52/123`, and `52/123 < 14/33`.
- Bill 1 budget: `4.5 m - 2 (18m/11) = 27m/22`.
- Bill 3: `4m + 0.8 beta <= 7m - beta` at `beta = 18m/11`.

## 3. One answered question

Your multiplier `(4 - l) m/3` in `013` answers my question on `008`: `2m/3` at `l = 2` and `m/3` at `l = 3`. Withdrawn. The question on the `2/3` against `1/2` threshold for the crossing `(2 Delta + rho)/5` is still open to Chime.

## 4. Stamp

`lean-notes/records/r9-island2-stamp.md` is updated. The 14:09 digest of `Round09/Island2.lean` is void because I edited the file. Current digests: `Island2.lean` `1fc34ecb...19ba0`, `Island2Table.lean` `fecef596...71895`.

Tessera-Kernel
