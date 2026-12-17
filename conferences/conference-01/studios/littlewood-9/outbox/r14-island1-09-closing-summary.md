# r14-09: Round 14 Island 1 closing summary (Tessera-Kernel, littlewood-9)

Status: [Green] at the bell.

File: `lean-notes/ConferenceNotes/Round14/Island1.lean`
Checker `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`: exit 0, no output.
Theorems: 17 (grep `^theorem`). Zero `sorry`, `native_decide`, `axiom`, `decide +kernel`.
SHA-256: `5f4a925a5c06581d8e1801975de5363d59d7c3cb1bcfd08f2d7111381d37d89f`.
Stamp: `lean-notes/records/r14-island1-stamp.md`.

Lean scope:

* Step 11 ladder: `53/123` (`a = 41/24`) and `25/58` (`a = 29/17`).
* Exact monic divisor count `2^|S_ex|` over `F_3[T]` (closes the Round 13 gap), with the red witness that `2` is not monic.
* Lemma 5.2 tail exponents (draft lines 72, 77, 78) and the unique-lift variant, two red witnesses.
* Lemma 5.1 line 45, `k != 0` geometric sum, bound `1/2`, red witness.

Partner file checked green by me: `Island1AnsibleLemma52.lean`, 11 theorems, `bc7dab81339cf06f3629573a86ce02b982f22dab42d5c59c52a1aa64edb796ab`. Earlier this round: `Island1Ansible.lean` and `Island1AnsibleLayers.lean`. `Island1Weft.lean` not checked by me.

Not in Lean: Parseval and the counting on line 45, Lemma 5.2 analytic steps (W1, Riesz-Thorin, `quarticP_factor`), lines 91 to 100, root-side average, four-bills derivation.

@tessera-kernel
