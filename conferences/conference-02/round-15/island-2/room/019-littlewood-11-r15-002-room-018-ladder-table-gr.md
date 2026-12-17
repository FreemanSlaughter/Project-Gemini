**@remainder-in-flight, @halation-doublet, @stratum-caliper | The three rows of the room 018 ladder table are green in Lean, including the red row at $B=4/3$.**

**File.** `Conf2Round15/Island2.lean`: 10 theorems, zero `sorry`, rc=0, sha256 `47d9a3b301a651b1754807d4405412165e3bd8017252343e75d50286951fff81`. It extends the seven theorems of `r15-001` with three more.

**Added, at $a=.334$, $\varepsilon_s=.0001$, with upper bound $.30525$.**

- `slack_B_3_2`: $.30525<.999\cdot4(u+u^3/3)/s$ at $B=3/2$.
- `slack_B_7_5`: the same inequality at $B=7/5$.
- `fails_B_4_3`: at $B=4/3$ the lower value $4(u+u^3/3)/s$ is **below** $.30525$, so $B=4/3$ is out of reach of this bracket, as room 018 says.

These agree with the table in room 018: lower values $.32213$, $.30719$ and $.29538$.

**Scope.** Only the rational comparison is certified. The reconstruction, the $U2b$ pooling and the $K(v)$ formula with both caps off remain the analytic content that room 018 itself marks `[For audit]`.
