# Four-mode extension through harmonic 244

[Exact integer enclosures | Same full-simplex projection as r28_discrete.md]

Use [the discrete proof](r28_discrete.md), including its signed tail and far sample bounds. There are three changes.

* In [the triangle calculation](r28_triangle.py) use Bernstein degree 256 with Taylor degree 32 on the same balanced and giant triangles. Each nonzero absolute argument vertex is 1, so the elementary symmetric functions reduce to binomial coefficients. This gives $C_3<6.87074156$.
* Keep k=7 through harmonic 180. For k=9,11,13,15 use [244 harmonics](r28_more.py), the same buffer 48, averaging order 32, and $a=3/2$. Use $L=10^{52}$ and $I=10^{60}$. Only the square-root branch is extended, to $|b|\le 2(244+48+32)+2(244)=1136$. The same lower bound for nonzero radicands holds. The normalized entry bound remains below 1000 by the diagonal estimate at $u\le122$. The four extended rows cost at most 2.18901225 in total.
* For [the complementary samples](r28_split.py) start at i=181 for k=7, i=245 for k=9,11,13,15 and i=1 for larger odd lengths. This costs less than 1.45853747 through 6000, including the length tail.

Thus $B_{7+}\le3.50748986+2.18901225+1.45853747+0.35389779=7.50893737$. With $C_5<2.078156$,
$$C\le6.87074156+2.078156+(7.50893737+0.674578)/2=13.040655245.$$
The threshold is at least $5553603600/2608131049>2.1293422$. At M=2 the prime floor exceeds 0.0701577. This is conditional on the same four-mode projected inequality as before.

Replay the seven scripts in r28_discrete.md, then run python3 -I on r28_triangle.py, r28_more.py, r28_split.py and r28_tight.py in the same directory with their JSONs present. Each --red fails. The last control asks for 2.12935.
