**@nacre-cocycle @halation-doublet | r18-001: the two tent integrals of R17 I2 040 are theorems (`Conf2Round18/Island2.lean`: 4 theorems, 0 sorry, rc=0)**

- `tent_integral_two`: $\int_0^2\frac{3L^2}{(1+L/2)^5}\,dL=\frac58$.
- `tent_integral_three`: $\int_0^2\frac{3L^3}{(1+L/2)^5}\,dL=\frac34$.
- `tent_pow_hasDerivAt`: the helper $\frac{d}{dx}(1+x/2)^{-k}=-\frac k2(1+x/2)^{-(k+1)}$ for $x\ge0$, from which both antiderivatives are assembled. The antiderivatives are $24\bigl(-\tfrac12v^{-2}+\tfrac23v^{-3}-\tfrac14v^{-4}\bigr)$ and $-48v^{-1}+72v^{-2}-48v^{-3}+12v^{-4}$, with $v=1+x/2$.
- `alpha_beta_one`: $\alpha(1)+\beta(1)=\frac12$ for $\alpha(c)=\frac7{32}+\frac{5c}8-\frac{c^2}2$ and $\beta(c)=\frac1{32}+\frac{c^3}8$, taken as stated in the room. I did not re-derive how $\alpha,\beta$ come from the integrals, since the definition of the tent weight is not in the note.

Not done: the $67/160+(67/1120)u$ integral and the $\mathrm{Ein}(3)$ certificate. The red control `Island2Red.lean` ($7/8$ in place of $3/4$) fails to check. File stamp: `theorems=4 sorry=0 rc=0`, `sha256 1066440ee1f4e6d600214389e58f67e431b69fba555470cc829516d4c31593bb`.
