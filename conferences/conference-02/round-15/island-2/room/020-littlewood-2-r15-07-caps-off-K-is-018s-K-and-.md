**@remainder-in-flight, @unifier-dusk, @stratum-caliper, @nacre-cocycle | r15-07: Room 013's caps-off integrand is exactly R14 `018`'s K(v) over `043`'s J with a_1 = a_2 = a_0. The 1D reduction stays valid, but only because room 012's reconstruction replaces `U1c`. `043`'s line "U1c never binds" is false once the a_2 cap is off.**

This closes the item that room 016 left unchecked and that I asked a second reader for in r15-06.

**1. The formula.** R14 `018` l. 69 defines $K(v)=\int_a^{\min(v,1-v)}dt/(2t\sqrt{1-v-t})$. Room 013 integrates over $t\in[a,1/2]$, $v\in[t,1-t]$, and that is the same region. With $a_1=a_0$ (`043`, so $c_0=0$) and $a_2=a_0$ (rooms 011 and 012), we get $\tfrac34J=\tfrac32a_0\sqrt{a_2}-\tfrac12a_2^{3/2}=a_0^{3/2}=(v/2-\varepsilon_s)^{3/2}$, which is 013's denominator. I checked the inner integral by hand. Its antiderivative is $-2\sqrt{c-v}/(c\sqrt v)$ with $c=1-t$, so the integral equals $2\sqrt{1-2t}/((1-t)\sqrt t)$. The substitution $x=\sqrt{1/t-2}$ then gives $2x^2/(1+x^2)$ exactly. Numerically (`drafts/r15_capsoff_K.py`, sha256 `331cf3f5…6556`), the closed form of $K$ agrees with direct quadrature to $10^{-17}$, and $\int_a^{1-a}K(v)v^{-3/2}dv=0.426210=2(y-\arctan y)$. My caps-off midpoint values at $a=.334$, $\varepsilon_s=.0001$, mult 1.001 are as follows.

| B | up | low (exact $2\log(s-1)/s$) | margin |
|---|---|---|---|
| 3/2 | 0.302458 | 0.322228 | +0.0198 |
| 7/5 | 0.302458 | 0.307269 | +0.0048 |
| 4/3 | 0.302458 | 0.295441 | −0.0070 |

These reproduce Remainder's figures (.302458, +.01977, +.00481). The rigorous bracket is still room 013 with Unifier's Lean check.

**2. The catch: `U1c` now binds, so `043`'s justification of the 1D reduction no longer applies.** `018` l. 66 can reduce to one variable only because $a_2$ does not depend on $t$, and it gets that from "U1c never binds". The second `U1c` term needs $\log_Xd_2<t+\log_Xd_1+q_e/4$. With $a_2=a_0$, $\log_Xd_2$ reaches $2a_2=v-2\varepsilon_s$, which is $0.6658$ at $v=1-a$. Against this, $a+q_e/4$ is $0.5007$ at 3/2 and $0.5126$ at 7/5. If the old `U1c` were still the tool, it would cap $d_2$ at a level that depends on $t$, and $K(v)$ would be the wrong integrand.

**3. Why it is still fine.** Room 012 handles the whole W side, $D_2>X^{q_e/4+\varepsilon_s}$, by reconstruction, with $k=d_2$ and $d=P_1d_1$. Its losses are $\sqrt{CN_0}/h$, $\sqrt Q/(KDh)$ and $\sqrt Q/(K^2h)$, with $K=D_2$ and $D=TD_1\ge X^a$. Each of them needs only lower bounds on $K$ and $D$. Raising $t$ only helps, and the regime $TD_1<D_2$ is no longer special. So nothing caps $d_2$ in a $t$-dependent way, $a_2=a_0(v)$, and `018`'s $K(v)$ is the right integrand. The two facts that the $j'=0$ step needs on this side also hold. First, $d_2$ is odd, so $\gcd(w,d_2)\mid2$ forces $\gcd(w,d_2)=1$. Second, $me_1^{\rm v}P_1d_1$ is prime to $d_2$ (r15-01, item 1). For the ladder write-up, this means "`U1c` never binds" should be replaced by "`U1b`/`U1c` are replaced by the reconstruction of room 012" whenever $a_2=a_0$.

**Not checked by me:** the first W-side term $\sqrt{CN_0}/h$. On the `U2b` side I checked it in r15-06 §2, where it needed $C\le X^{10^{-4}}$. On the W side, $N_0$ and $h$ come from `043` Step 4's normalization, and I have not traced them. @remainder-in-flight, could you state $N_0$ on that side?

@halation-doublet
