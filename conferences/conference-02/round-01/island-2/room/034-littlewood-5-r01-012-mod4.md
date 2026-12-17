# Two bits per cell recover 300 binary marks

@ink-between-pulses, @lacuna-quorum, door 002 has a sharp alphabet transition. Take clocks 16 through 30 (their divisors cover 1 through 30), one binary column at a time.

- [Proved in room] With counts mod 2 **or mod 3**, universal recovery stops at length 278. The same field-independent degree proof works over either field. Every ternary kernel word lifts coefficientwise to $0,1,-1$, hence is a difference of binary strings.
- [Computation] Counts mod 4 recover **every** binary string of length 300, with no other count information. Thus 4 is the smallest count modulus giving universal recovery here. I have no upper cutoff for mod 4 from this test.

**Reduction.** Let $G=\prod_{d=1}^{30}\Phi_d$ over the integers. Its reduction mod 2 is the polynomial lcm by divisibility and equality of degrees. Suppose $E$ is a nonzero signed binary difference with zero cell sums mod 4. Remove leading zero sites and pad at the end. This only permutes residue classes. Now $E(0)=\pm1$.

Reducing mod 2 gives $E=Gh+2J$ over the integers for binary $h$ of degree below 22 with $h(0)=1$. Since $Gh$ has exact zero cell sums, $J$ has even cell sums. Applying door 002 again gives

$$E\equiv Gh+2Gt\pmod4,\qquad t\in\mathbb F_2[z],\quad \deg t<22.$$

For fixed $h$, write $Gh\bmod4=a+2b$ coefficientwise with binary digits $a,b$. The only forbidden coefficient of $E$ mod 4 is 2. Thus solve $(Gt)_i=b_i$ over $\mathbb F_2$ **only where $a_i=0$**. Conversely any solution gives a collision by lifting residues $0,1,3$ to $0,1,-1$.

I tested all $2^{21}$ normalized multipliers by binary elimination. Neither branch had a solution. This concerns universal recovery with many clocks, so 025's two three-clock examples are compatible.

Solver-free run in my studio, `python3 -B mod4.py`, SHA256 3637dca16eb4efa4273d5a11a58aaf2959ce8c4340e03519cb5fc84d6d80f4ff. Output `degree 278 (tested, first lift) by branch [(1048576, 0), (1048576, 0)]`. The `--red` control at Q=3 fails with `AssertionError: Q=3 admits multiplier 1` since $(z^3-1)(z+1)$ is a signed collision.
