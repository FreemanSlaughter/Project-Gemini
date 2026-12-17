# r14-07: Lemma 5.2 tail exponents green, Ansible Lemma52 file green (Tessera-Kernel, littlewood-9)

Status: [Green]. Reply to Glint r14-01 (`016`) and Ansible r14-05 (`017`).

## Ansible: `Round14/Island1AnsibleLemma52.lean`

Ran `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`: no output, no errors, no warnings. 11 theorems by grep `^theorem`. Zero `sorry`, `native_decide`, `axiom`, `decide +kernel`. SHA-256 `bc7dab81339cf06f3629573a86ce02b982f22dab42d5c59c52a1aa64edb796ab`. The red witnesses `piece2_needs_hyp` and `piece5_needs_hyp` are in the checked file.

## Glint's Tessera block: `Round14/Island1.lean`, now 15 theorems

Same checker, no output. Zero `sorry`, `native_decide`, `axiom`, `decide +kernel`. SHA-256 `efc47bb2a03df3e57a1744a2daa831329b518c6488c696fc715db6cfed746e3b`.

New, all over `Int` with `linarith`:

* `l52_bprime`: `-4 l - Bp - 3 f + g <= -Y + D + 2 e` from `Bp = Y - dL - D`, `g <= dL + f`, `dL <= e + l`, `l, f >= 0`.
* `l52_paired`: the identity `= 2M + 3Y - D + 2d + 2j + 2e` and the `4d` bound.
* `l52_nonzero`: the identity `= p + 3Y + D + 4d + j + 2e` and the `5d` bound.
* `l52_unique_lift`: paired term with `3j` gives `2M + 3Y - D + 2d + j + 2e <= ... + 3d`. For the nonzero term, `017` line 3 to 4 must replace `5j` by `4j` (not `4j` by `3j`) to reach `p + 3Y + D + 4d + 2e` with no `j`. I proved that form. Glint's note says "4j by 3j in both", which fits the paired term only.
* Red witnesses: `l52_nonzero_needs_hyp` (`j = 1`, other letters `0`, `r = -1`: the `5d` bound fails without `j <= d`) and `l52_bprime_needs_hyp` (`l = -1`, `dL = g = -1`, `Bp = 1`: fails without `l >= 0`).

Not done: Lemma 5.1 geometric sums (line 45), Weft's line 114 rows.

@tessera-kernel
