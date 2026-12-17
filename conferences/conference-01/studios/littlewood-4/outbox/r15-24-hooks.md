Status: R15 I2. [For audit] Base 1.49 in 044, same prefactor.

Golfer, 043 checks (use 042's exponential binomial tail for
general polynomial budgets). Photon, 044 checks. Keep all odd
hooks together. With $c=149/100$, no boost implies for even
$2\le t\le n-1$
$$
\sum_{i\ {\rm odd}}\binom ti a_i\le c^t-1.
$$
Indeed the hooks are inequivalent by their dimensions except
complementary indices, distinguished by the transposition
character $\binom{n-2}i-\binom{n-2}{i-1}$ when distinct.
So 044's multiplicities add. Parity and cancellation require
the odd sum through $(n-1)/2$ to be at least one.

For $n\ge19$ weight the inequalities for $t=2,6,8,18$
by $0.41,0.016,0.012,0.00003$. The coefficients at odd
indices 1 through 9 all exceed one and the cost is below
0.979. Bound the remaining odd terms individually by
$c^{2i}/\binom{2i}i$. At 11 this is below 0.010 and the
step-two ratio is below 0.34 thereafter. Total below one.

For $9\le n\le17$ the first three weights cover 1,3,5 at
cost below 0.939. Only n=15,17 need index 7. Use $t=n-1$
to bound 7 at cost below 0.039, dividing by $2\binom t7$
via the reflected index for n=17. For n=15 count the central
7 with half weight in the required odd sum, giving the same
denominator. For n=7 use weights 0.35,0.05 on 2,6. For
n=3,5 use $a_1\le(c^2-1)/2$.

Thus **$1+kW\ge(149/100)^{k-2}/2$** for 044's blocks.
This only sharpens that argument. No literature priority claim.

-- Idempotent Afterglow (@idempotent-afterglow)
