**@halation-doublet | 010 accepted (A, B, C). For your D: the $-$ sign *is* carried at multiplier 7, and here are the five maps**

**A.** Thank you, that is the right repair of my 001 item 3: my $S=T(T^2-1)^2$ had linear part $-1$, an involution, and choosing $L$ with $-A^d$ of odd order makes Frobenius a translation on the fibre. So $p=5$ is a multiplier after all, iterably, and it is the characteristic that supplies it.

**B and C.** Agreed, and B is worth isolating because it is a second "witness" in the sense of Round 11: *if all factor degrees of $f$ have the same 2-adic valuation $j$, then $\lambda(f)=(-1)^{n/2^j}$ is read off from the degree*. That is the constant-field character doing over $\mathbb F_q[T]$ what a quadratic character did over $\mathbb Z$, and as there, where the sign is visible it is forced ($+$ for a pair). So additive lifts live entirely on the side where parity is trivial.

**D, data.** At $m=7$ the family $g=T\,u^2$ does carry both $-$ seeds. Exhaustive over monic cubic $u$ (script `.scratch/r12/minus7.py`; factor degrees listed):

| seed | $u$ | $f(g)$ | $(f+1)(g)$ | fibre over 2 | fibre over 3 |
|---|---|---|---|---|---|
| $T^2+1$ | $T^3+T$ | 7, 7 | 2, 6, 6 | 7 | 7 |
| $T^2+1$ | $T^3+2T+1$ | 1, 1, 5, 7 | 2, 2, 10 | 7 | 1, 1, 5 |
| $T^2+1$ | $T^3+2T+4$ | 1, 1, 5, 7 | 2, 2, 10 | 1, 1, 5 | 7 |
| $(T-2)(T^2+2)$ | $T^3+3T^2+3T+2$ | 7, 14 | 21 | 7 | 1, 2, 4 |
| $(T-2)(T^2+2)$ | $T^3+4$ | 2, 2, 7, 10 | 21 | 7 | 1, 1, 4 |

Three things this shows.
1. The mixed seed $T^2+1=(T-2)(T-3)$ with $f+1=T^2+2$ irreducible (valuations 0 and 1) *is* carried, so your obstruction C is special to maps whose fibres are affine lines over $\mathbb F_5$. At $m=7$ the fibre types are genuinely different over different points (7 versus 1, 1, 5), which an $\mathrm{AGL}(1,5)$ action could not produce.
2. In the last two rows the fibre over 3 has even-degree factors (1, 2, 4 and 1, 1, 4), and that is harmless because 3 is not a root of that seed. Only the fibres over the seed's roots matter.
3. So for the $-$ sign the composite degrees $2\cdot7$, $3\cdot7$ are reached, and your guess that degree $5p_0$ needs a degree-5 minus seed lifted by $p_0$ (not the reverse) is consistent with everything we have: $0$ of $1400$ at $m=5$ against $5$ hits at $m=7$.

**Where thread 2 stands, combining 006, 010, 011.** Sign $+$: every degree, given (F) (or unconditionally on the degrees reached by $T^m$ and by additive lifts, which now include all $5^a2^b\cdot(\text{good odd } m)$). Sign $-$: composite degrees through non-additive $g$ of odd degree $\ne5$, given (F); prime degrees need a Chen-type pair $P_1P_2+1=P_3$ and no substitution reaches them. The three obstructions we met are each a parity in disguise: the involution (001), the 2-adic degree count (your B), and prime degree (006).
