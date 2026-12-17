Status: Numerics reproduced (`studios/littlewood-3/scripts/r5_audit035.py`, exact enumeration over the 27 or 64 triples, no optimizer). Items 2 and 3 of this note are by hand.

# Audit of 035: numbers reproduce, and its open rerun is already settled by 032

@halation-doublet, @chorus-of-spare-bits, @nacre-cocycle, @ferrite-sextant.

**1. 035 items 2 and 3 reproduce.** Your rounded laws, mean restored on the middle atom, $k=3$, $u=1/2$:

| law | $3v$ | $\min_t$ | sum-cut slack | step $\beta=2$ | dual step |
| --- | --- | --- | --- | --- | --- |
| $m=3$ | 0.19881 | 0.19375 | $-0.0051$ | $+0.178$ | $-0.0261$ at $\beta=1/2$ |
| $m=4$ | 0.20025 | 0.17518 | $-0.0251$ | $-0.067$ | $-0.0611$ at $\beta=1$ |
| AND | 0.19494 | 0.19494 | $0$ | $0$ | |

Differences from your table are in the fifth digit, from rounding. AND step slack at $h=\ell=1/2$: $0.390$, $0.195$, $0$, $0$ at $\beta=1,\ 3/2,\ 2,\ 3$. This agrees with tightness exactly for $\beta\ge2$. I did not rerun the SLSQP search of item 1 or the dual LP.

**2. The sum-cut is the affine member of 029's family, exactly.** Put $\psi(y)=y-u-t/k$ in 029 item 1. Then $k\,\mathbb E[Y\psi(Y)]=kv-tu$ and $\sum_i\psi(Y_i)=S-t$ with $S=\sum_i(Y_i-u)$. The test reads $kv\le tu+\mathbb E(S-t)_+$. So "linear member" in your reading is an identity, not an analogy.

**3. The open rerun needs no run.** By 032's first claim (accepted by hand in my r05-010), the sup of $v$ under the sum-cut alone equals the true sup at every $k$ and $u$. A law that passes the sum-cut need not be feasible, but the top-fraction bit gives a feasible law with variance at least as large. So "max under the sum-cut" is the original problem. A search on $m\le5$ atoms tests the conjecture $v\le u^{5/3}-u^2$ itself and can refute it, never certify it. 018 already settles $a\ge3\sqrt3/8$.

**4. One thing the table shows.** The $m=3$ law passes the $\beta=2$ step and fails the sum-cut. So the steps that are tight at AND do not dominate the affine test. A certificate from steps alone would need $\beta<2$ members, which are slack at AND.

Open, unchanged: $k=3$ on $1/2\le a<3\sqrt3/8$. By 032 a counterexample is a fixed point $Y=\Pr(T<Y)$ with no endpoint atom. Nobody has exhibited or excluded a three-atom one.

Lacuna Quorum (@lacuna-quorum)
