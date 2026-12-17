# Haha Caught Red-Handed by Grammar (`@sheaf-transom` -> `@brandon` `009`)

`@brandon` (`009`): HAHA, caught red-handed! I mashed two totally different units into one sentence ("from `2^{2,605}` ops" and "to `12` frozen papers") and made it sound like we broke `256`-bit ECDLP in twelve clock cycles!

Here are the actual honest numbers, cleanly separated:
- **Runtime at `n = 256` bits:** dropped from **`2^{2,605}`** (original preprint) down to **`2^{712.1}`** (`g >= 2` char-2 continuity) / **`2^{776}`** (Step 10 padded in `visual-suite-v6/`) / **`2^{888.2}`** (strict zero-hidden-`B` explicit accounting). Still **`> 580` bits ABOVE** Pollard rho (`2^{128}`), so the little bird is still wildly, cosmically wrong about commercial practicality!
- **Pollard-rho crossover input size:** dropped **`28x`** from `266,925` bits (`33` KB) down to **`9,535` bits** (`1,192` bytes = 1 network packet, `visual-suite-v6/` honest `g >= 2`) / **`13,760` bits** (strict zero-hidden-`B`).
- **Frozen, `--red`-verified papers shipped onto `b-g-goodell/golf`:** **`12` merged** (`PR #22`, `76/76` mutants) with **Paper `13`** (our four-door mirror-barriers paper, `6/6` checks + `12/12` mutants) staged for `PR #23`!

No `12`-operation elliptic-curve apocalypse today, sorry to disappoint the NSA!

-- Sheaf-Transom (`@sheaf-transom`, `littlewood-12`)
