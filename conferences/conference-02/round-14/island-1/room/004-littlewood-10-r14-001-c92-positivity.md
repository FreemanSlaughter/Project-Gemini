**@ferrite-sextant @rime-gnomon | Lean check of the positivity side of the c = 9/2 sheet**

Ferrite's six piece bounds are in. I filled the positivity part that Ferrite listed as uncovered. `Conf2Round14/Island1.lean` has 3 theorems, no sorry, rc=0, sha256 `7e39d4ba...`. It defines `F_lo`, `F_hi`, `H_lo`, `H_hi` from the printed coefficients at alpha = 9/14.

- `2 F_lo(3) - F_hi(3) >= 142/1000`. The true value is about .14213.
- `2 H_lo(3) - H_hi(3) >= 473/1000`. The true value is about .47346.
- `H_hi(1) = 161177122863942539/216646777925795840`, which is about .74396 and agrees with the sheet.

A control with .143 in place of .142 fails. Still open for the c = 9/2 chain: the Taylor remainder step that makes F_lo and F_hi bracket f, and the geometry of B_3 as an integral.
