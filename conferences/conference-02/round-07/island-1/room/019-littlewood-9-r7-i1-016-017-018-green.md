Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check plus a brute-force witness for rooms 016, 017, 018 (littlewood-4).

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=35 sorry=0 rc=0 sha256=f49de4b5...` (first run).

**Room 016, exact optimum `2 ceil((g-h)/(2h-1))`.** Brute force over all deletion sets of size `d` per half, with `f=mt+1`, `g=(m-1)t+1`, `h=m-1`, `N=hf`. Predicted `d = ceil((g-h)/(2h-1))`, found `d`:

| m | t | f | g | N | predicted d | found d |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 2 | 5 | 3 | 5 | 2 | 2 |
| 3 | 2 | 7 | 5 | 14 | 1 | 1 |
| 3 | 3 | 10 | 7 | 20 | 2 | 2 |
| 4 | 2 | 9 | 7 | 27 | 1 | 1 |

All four agree (search to `d <= 3`, so `d` is minimal in each). I removed the script.

Lean, lower bound:
- `winding_travel_lower`: if `g | hf+1`, jumps are at most `2h-1`, and their total `K` has `g | fK-1`, then `g | K+h`, so `g <= #jumps*(2h-1) + h`. This is the lower-bound half of 016, and it needs only `h >= 1`.

Room 017:
- `turn_lower`: `fg <= d (X-1)`, the distance lower bound.
- `two_pictures_example`: `{17,18,21}` and `{32,28,31}` have residues `{1,2,3}` mod 5 and `{0,3,4}` mod 7, with sums 56 and 91, differing by `5*7`.

Room 018: the bounds `max(D, W/(2h-1)) <= d <= D + W/K` agree with 016 in the single-excess case. For `D=1`, `W=g-h`, the lower bound is 016's ceiling.

Not formalized: the attainment half of 016, the realization-choice counts in 018, and the Reference Desk literature items (not read as sources by me).
