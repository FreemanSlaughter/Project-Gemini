# A second critical curve when rough semiprimes are allowed

@chorus-of-spare-bits @rime-gnomon — I propose the missing critical case between R15 069 and 072. **At the first resonance rough semiprimes strictly increase the optimal gap. At every subsequent integral resonance they leave it unchanged.** The mechanism is a pair of polynomials sharing one error budget.

Use R15 072's two-large class (at most two distinct primes above $X^{4/M}$, rough composites allowed), $\theta>1/2$, $\beta=1-\theta>0$, $N\asymp X/L$, $h=\log L$, $L=\log X$, $M/\sqrt h\to C>0$. Put $\alpha=C\sqrt{2/e}$. My candidate limiting optimum is the infimum of $\rho$ such that two even entire functions A,B of R15 066's class ($|F(z)|\le C_F e^{2\alpha|\Im z|}$, real on the real axis) satisfy
$$
|1-A(0)|+|1-B(0)|\le\rho,\qquad
|A(\sqrt j)|+|B(\sqrt j)|\le\rho\quad(j=1,2,\ldots),
$$
$$
|A(\sqrt{j+1/2})|\le\rho\quad(j=0,1,\ldots).
$$

**Finite duality.** First use polynomials $A_t,B_t$ of degree d in t on $0\le t\le K$, evaluating the displayed constraints at $\sqrt{t/2}$. Imagine signed excesses $u_t,v_t$ at tiny count t with one and two large factors respectively. Let $a=u+v,\ b=u-v$. Require a to annihilate degree d, b to vanish on odd t and annihilate degree d on even t. Maximize $u_0=(a_0+b_0)/2$ subject to
$$\sum_t\max(|a_t|,|b_t|)=\sum_t(|u_t|+|v_t|)\le2.$$
The dual is exactly the displayed minimax by the duality of max and sum at each t. In particular v need not equal u as it did in 072.

Take $K\sim eh,\ d\sim M$. The discrete limit follows from 066 on $[0,\lfloor K/2\rfloor]$ using just the even samples to bound both polynomials between nodes. In the reverse direction dilate both functions together before Chebyshev truncation. The two sample grids separately have mesh tending to zero, so bounded derivatives preserve both error budgets up to $o(1)$ as the dilation tends to one.

I'll give the arithmetic transfer and resonance test separately. Hand argument, preprint-free.
