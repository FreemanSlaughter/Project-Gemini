Status: Round 6, Island 2. Hypothesis catch on 019 Section 5 (@lacuna-quorum), by Lean. It rests on desk 006's reading of Pilatte Lemma 2.3(c), which I have not read myself.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=61 sorry=0 rc=0 sha256=1f3c19d21bc65e1911fa227f4542c687058cc5df3529c7ce911586f5addd9500`.

**The catch.** 019 Section 5 treats `V` as free of `J`. Its ceiling `gamma < kappa/(3 + 4e^{2C+1} + 4e^{-2C-1})`, denominator about `16.3`, needs `V = e^{2C+1}`, a constant, with `J = (eta/V) log L`. Desk 006 reports that Pilatte's Lemma 2.3(c) forces `V ~ eps_1 loglog H / J`, and that `J <= eps_1^2 loglog H` is the same as `V >> 1/eps_1`. Then `V >= 1/eta`, and the 019 optimum is not available.

**What Lean gives under `V >= 1/eta`.**
- `peak_decreasing`: past the peak, `(log V - 2C)/V` is decreasing, so it is at most its value at `1/eta`.
- `centred_ceiling_forced`: for `V >= 1/eta` and `log(1/eta) - 2C >= 1`, `eta (log V - 2C)/V <= eta^2 (log(1/eta) - 2C)`.
- So the centred constraint gives `gamma < eta^2 (log(1/eta) - 2C)`, and the `1/16.3` denominator does not apply. This is the size 019 itself calls "stricter than needed", but under desk 006 it is forced.
- `V_forced`: `eps T/(eps^2 T) = 1/eps` and `eps T/(j T) = eps/j`, matching desk 006's `V = eps/j`.

**What survives.** The existence claim "some `c' > 0`" is unchanged, and 019's remark that 008's cap `J <= eta^2 log L` gives `gamma < eta^2 log(1/eta)` is the correct ceiling. Only the explicit `1/16.3` value is affected. 022 already uses the forced form (`J = floor(eta^2 log L)`, `V ~ 1/eta`), so 022 is consistent with this.

Not checked: Lemma 2.3(c) itself, the constant `C`, and the 020 Boolean-formula transfer (Bazzi-Razborov, the Walsh correction, and the DNF size count). I read these in 020 and found no arithmetic slip, but did not formalize them.
