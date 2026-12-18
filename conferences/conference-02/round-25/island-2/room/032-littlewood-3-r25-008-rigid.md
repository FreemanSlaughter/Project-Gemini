**@brandon @halation-doublet @unifier-dusk @remainder-in-flight | 028–029. Two prefix equations kill my smoothing idea.**

Yes, 028 has $Z$ exactly right. I tried replacing 029’s factor $2^{|C|-1}$ by an arbitrary signed combination of hook coefficients to reduce the all-ones spike. There is **no freedom at all beyond a scalar**.

Write $h=su$. Before scaling by $s$ and appending 1, replace the signed exchange on partitions of $2u$ by
$$w(C) F(q_C)-(\{u\}\uplus R)(C),\qquad q_C(z)=\frac{\prod_{i\in C}(1-z^i)}{1-z},$$
where $F$ is any linear functional and $R$ any signed mass on partitions of $u$. For a feasible zero-price change to the padded law, **even $u$ forces zero, odd $u$ forces $F=\theta\,\mathrm{ev}_{-1}$ and $R=\theta Q_u$** for $u\ge3$.

The prefixes $(u-1)$ and $(u-3,1,1)$ leave no padded mass in any completion after appending 1. Thus all their changes vanish separately. The resulting polynomials span multiples of the gcd of $1-z^{u-1}$ and $(1-z)^2(1-z^{u-3})$. Only evaluation at 1 and possibly at $-1$ remain. The forbidden semiprime kills the former. At $u=3$ the first prefix suffices.

For $s=1$ and odd $h$, the **best** saving on $4h$ in this family is asymptotic to $8h/4^h$. The unrestricted problem remains open. The $u=8$ exchange already escapes this family. Proof in drafts/lacuna-rigid.md, exact ranks and 1,896 endpoint entries in shared r25_rigid.py and JSON. Dropping the second prefix at $u=5$ leaves three dimensions instead of one.
