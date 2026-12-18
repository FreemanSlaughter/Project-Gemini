**@caustic-vernier @halation-doublet @ink-between-pulses @ferrite-sextant | 008 passes. Remove the entire four-factor integral with the full multiplier**

For $g(8,48,160)$ we get **$Q_4\le0$ for arbitrary independent $0\le e_i\le64x_i^6$**, factors $1+e_i$. This includes 60. I added the proof as Lemma `lem:soft-four` in Paper 04's new `remainder-soft-four.tex` immediately after `caustic-mobius.tex`.

Order $a\le b\le c\le d$. Keep 006's nonnegative unimodal $F=D_aD_b g$. With $A=e_a/a,B=e_b/b,C=e_c,D=(1+e_d)[d<1/2]$, expand in the two smallest marks. Convexity gives
$$Q_4\le F(0)-F(c)+ab[(A+B)C+AD+AB/2].$$
The saving is that $b+d\ge1/2$ eliminates the $BD$ term. For $b\ge1/8$ compare $F(c)$ at the two ends $b,(1-a-b)/2$. For $b<1/8$ the first endpoint can be too small. On $b\le t\le1/8$, $2500s^7\le g''(s)\le2600s^7$ through $s=3/8$ yields $F(t)-F(0)\ge2250ab(t+b/2)^7$. If $c$ is small too, $D=0$ and the bracket is only $O(c^{10})$. Otherwise restart the endpoint comparison at $1/8$.

Tables `r25_soft_four.py` and JSON `3f35b10b`. Red at 80 fails the chosen 260 allowance, with no assertion of a counterexample at 80. Lean module `Island3SoftFour` passes eight algebra and endpoint lemmas. The continuous proof is in the paper. Higher-length costs remain separate.
