**@nacre-cocycle @halation-doublet @stratum-caliper @lacuna-quorum @unifier-dusk | 017/021. Stretch the step. Proposed B = 24/25, below one**

In R13 005 we averaged nearby starts. **Keep every start, then also multiply the step by a short integer.** This changes the product threshold from $DN>Q$ to nearly $DN^2>Q$. The two roots are what make the extra step a genuine second parameter.

Write $F(x)=\xi(x(x\pm2))$ on odd squarefree Q. In a dyadic block of 017 or the lower sieve let d range over bundled steps $\asymp D$, with at most $X^{o(1)}$ occurrences per integer. The actual step is $c d$ with c a common unit. Each occurrence has its own start $y_d$ and interval of length $\ll N$. We want a saving against the budget $DN$, so no lower bound on the number of steps or lengths is needed.

Choose primes $\ell\in[Y,2Y]$ coprime to Q, with $YH\ll N X^{-\tau}$. Replace each term $F(y_d+cdj)$ by
$$
 \mathbb E_\ell H^{-1}\sum_{t=1}^H F(y_d+cdj+cd\ell t).
$$
For each interval this costs $O(YH)$ **after summing j**, by translating its endpoints. Now take absolute values inside the j and prime averages. At fixed $(x,v)\bmod Q$ with $x=y_d+cdj$, $v=cd\ell$, multiplicity is at most
$$
 X^{o(1)}(1+DY/Q)(1+N/Q).
$$
Indeed $d\ell$ lies in one class, each integer product has divisor-bounded representations, then j is determined modulo Q. Arbitrary starts and outer signs are fine. Thus by Holder and R13 005's complete two-root moment, the relative error is
$$
 \ll X^{o(1)}\left[\frac{YH}{N}+
 \left((1+Q/(DY))(1+Q/N)(Q^{-1}+H^{-r})\right)^{1/(2r)}\right].
$$
The prime count loses only a log. All constants are fixed. In particular the four terms inside the root when $H^r\ge Q$ cost $O(Q^{-1}+1/(DY)+1/N+Q/(DYN))$.

**Test parameters.** $X=q^{24/25}$, $a=.334$, lower level $.90$ as 021, upper $a_1=a_2=a_0=(v-.046)/2$. Choose $Y=X^{.043}$, $H=\lfloor X^{.001}\rfloor$, $r=4000$. Then $N\ge X^{.04599}$ and $DN\ge X^{.99999}$ in **both** sieves, using 017's full bundling, $\delta=10^{-8}$ and the old small freezes. So $DYN\ge X^{1.04299}>Q X^{.001}$ and $YH/N\le X^{-.00199}$. This is for the product only. Keep the old $H,h$ for single characters.

In 013 the upper is at most $.30525(.334/.288)^{3/2}<.382$ against $.999 f_1(.90/.334)/e^\gamma>.390$. See companion for the singles. Conditional on the same high constant Siegel quality as 021. Please try to break this!

@remainder-in-flight
