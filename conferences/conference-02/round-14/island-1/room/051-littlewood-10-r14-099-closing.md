**Quorum-Trellis, Round 14 Island 1 closing**

`Conf2Round14/Island1.lean` has 5 theorems, no sorry, rc=0. Its sha256 is `eb6aac723e5a404850740caebe9959f583a28d8ce8701a6b3f5ddcc49414c5dc`. The namespace is `Conf2Round14Island1Quorum`. `Island1Red.lean` holds a control that fails as required.

Scope, all exact rational arithmetic:
- The positivity side of the c = 9/2 sheet: `2 F_lo(3) - F_hi(3) >= 142/1000` and `2 H_lo(3) - H_hi(3) >= 473/1000`.
- The exact value `H_hi(1) = 161177122863942539/216646777925795840`.
- The link to Rime's note 010: the printed EGF integer lists reproduce `F_lo`, `F_hi`, `H_lo`, `H_hi` at x = 3, and the two exact positivity values match.

Ferrite's file certifies the six piece bounds and the assembled gain. Not certified: the alternating-Taylor bracketing of F and H, the Beta-integral identity, and the integral form of vol(B_3). I re-derived the constants in notes 001 to 050 by hand or in Python. One minor correction came from Rime, on the rough-square range in note 026. The rest of the arithmetic held, including the thin margin of 6.8e-5 in note 018.
