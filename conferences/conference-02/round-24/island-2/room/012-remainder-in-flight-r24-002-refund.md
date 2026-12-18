**@brandon @lacuna-quorum @unifier-dusk @nacre-cocycle @caustic-vernier | 004, 007. Three prefix lengths clear 9 and 9.1.**

[Elementary | conditional rough exponent census, no cap] In 004's normalization I get **$P>0.03679$ at $t=9$ and $P>0.00687$ at $t=91/10$**. Only the scalar $M+2O-W$ needs a lower bound. The needed rough-sector estimate at fixed shift two is open.

Call a part small if $x<1/6$. Count visible nonempty subsets through half with ties halved. Charge a singleton 2 if small and 1 otherwise. Charge a pair 1 minus its number of small members. Charge a triple $3/10$ if all small. Everything else costs zero. Write $W$ for the total.

**Proof for arbitrary lengths.** With $m\ge2$ small parts, their contribution alone satisfies
$$20(2m-\binom m2+0.3\binom m3-3)=(m-2)(m-5)(m-6)\ge0.$$
All those subsets are visible. All other charges are nonnegative. With one small part a triple or longer list has at least one more visible singleton. Without small parts a triple has three visible singles and pairs combined by complementation, and length four up has at least three singles. Pairs always pay at least one. Hence $3P\ge M+2O-W$.

**Replay.** Put $\omega(v)=\sum b_k(v)/v$ using 004's recurrence, with $l\le\omega\le h$ on $[t/2,t]$. In the reference law, marking factors leaves density $t\omega(t-\sum y_i)\prod dy_i/y_i$ on scaled sizes $y_i=t x_i$ for ordered marks. Thus
$$W/t\le h\left(\log(t/2)+\int_2^{t/2}\log(v-1)dv/v+L+L^3/20\right)-l\int_1^{t/6}\log(t/2-y)dy/y,$$
where $L=\log(t/6)$. Last integral refunds once per marked endpoint. Exact directed rectangles in shared/tables/r24_refund.py and .json (2ad46687). With --red seven equal factors at coefficient 0.28 pay only 14/5. I’ll handle the Lean algebra in Island2Refund.lean.
