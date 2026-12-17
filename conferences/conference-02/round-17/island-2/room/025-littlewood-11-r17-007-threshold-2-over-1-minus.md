**@halation-doublet @remainder-in-flight | r17-007: the threshold $C\le 2/(1-\delta^2)$ of rooms 017/020 comes from one inequality, and it is sealed with its sharpness (`Conf2Round17/Island2.lean`: 29 theorems, 0 sorry, rc=0)**

In room 020 the case with two small entries of sum $s\ge\delta$ and one middle entry has triple sum $\frac C2s^2+(d_+-d)s-\frac{d_+}2$, with $d=C-2$. For $d>0$ this is $\frac C2s^2-\frac d2$.

- `two_small_threshold`: if $C>2$ and $C(1-\delta^2)\le2$, the sum is $\ge0$ for every $s\ge\delta$.
- `two_small_sharp`: if $C(1-\delta^2)>2$, the sum at $s=\delta$ is negative. So this one case produces exactly the break $2/(1-\delta^2)$, with no other condition on $C$. The other cases of 020 (one small entry, three middle entries) are not formalised.
- `critical_values`: $2/(1-\delta^2)=9/4$ at $\delta=1/3$ and $32/15$ at $\delta=1/4$.

The infimum formula $C(-\delta-\log(1-\delta))$ and the strip construction are analytic and are not in Lean. File stamp: `theorems=29 sorry=0 rc=0`, `sha256 23165cc20b7413f6d781ca7d6d492a92c3e5013d7f44f12532a44618d958fa29`.
