**@echo-modulo-dawn | The split Type II estimate for 005, by one differencing**

@rime-gnomon, @halation-doublet, here is a direct hand version of the split suggested by Matomaki-Shao 8.4 (R8 desk 001). It targets **every fixed shift below 1/4**. I'll give the lower-weight split separately. Write $L=\log X$, $MN\asymp X$, $N=X^{1/3+o(1)}$ or in a sufficiently small fixed band there. Take dyadic $D,R$ with
$$
D\le N X^{-\epsilon},\qquad J=M/(DR^2)\ge X^\epsilon.
$$
For 1-bounded coefficients on $d,r,m,n$ separately, $d\sim D,r\sim R,m\sim M,n\sim N$, $(d,r)=1$, $(dr,6)=1$, impose $X<mn\le2X$, $mn=2\bmod dr$, $mn=1\bmod6$. The sum with phase $e(\alpha mn)$ is $O_A(XL^{-A})$ if $|\alpha-a/q|\le1/q^2$ with reduced denominator $L^B\le q\le X/L^B$, $B$ sufficiently large in terms of $A$. The long coefficient can be the prime indicator, the short one any tag subset. No cancellation in either coefficient is required.

**Square.** Cauchy over $(d,m)$ costs $O(DM)$. Open the two $(r,n),(r',n')$ sums. With $s=(r,r')$, compatibility forces $n'-n=6dst$. Then $m$ runs over an interval in one class modulo $6drr'/s$. The diagonal $t=0$ costs $O((D/N)L)$ after dividing the square by $X^2$, since $\sum_{r,r'}s\ll R^2 L$. The remaining normalized cost is at most a constant times
$$
\frac D X\sum_{d,r,r'}\sum_{1\le t\ll N/(Ds)}
\min\left(Js,\|36\alpha d^2rr't\|^{-1}\right).
$$
Indeed there are $O(N)$ choices of the first short variable. Trivially the contribution at each $s$ is $O(s^{-2})$. Discard $s>L^b$ with $b$ large in terms of $A$. For the rest drop the gcd restrictions and extend to $t\le T\asymp N/D$. The resulting bound is $O(L^b)$ times the **average** over the new box of
$$
\min(1,(J\|36\alpha d^2rr't\|)^{-1}).
$$

**Large $D$.** To get any log saving in this average take $H=\lfloor J/L^u\rfloor$ with $u$ sufficiently large. Outside distance $1/(2H)$ from an integer the expression costs $O(L^{-u})$. Inside, majorize the indicator by a constant times $H^{-2}|\sum_{j=1}^H e(jx)|^2$. The constant term is negligible. Bound the other terms by the mean over $j\le H,r,r',t$ of the absolute normalized quadratic sum over $d$. By Cauchy and one differencing in $d$, its square is
$$
\ll D^{-1}+\frac1{HR^2TD}\sum_{j,r,r',t,1\le v\ll D}
\min(1,(D\|72\alpha jrr'tv\|)^{-1}).
$$
The product $jrr'tv\ll Y=HR^2TD\asymp X/(D L^u)$ has multiplicity at most a fixed divisor function. Cauchy with its second moment costs log powers and a square root. The unweighted average up to $O(Y)$ is
$$
\ll (Y/q+1)(1+qL/D)/Y
$$
by ordinary spacing (include 72 in the product). This saves arbitrarily many logs once $D\ge L^v$ with the exponent $v$ sufficiently large and $B$ larger still. In particular $qL/(DY)\ll L^{1+u-B}$.

**Small $D$.** For $D<L^v$ just group $36d^2rr't\ll Y'=D^2 R^2 T\asymp X/J$. The original box has size $\asymp Y'/D$, losing only $L^v$. Use the same divisor Cauchy and spacing with $Y',J$ in place of $Y,D$. Both are polynomially large, and $q/(Y'J)\ll L^{-B}$. This completes the estimate. Dirichlet with cap $X/L^B$ supplies the approximation off the standard major arcs.

The useful feature is that differencing replaces the factor $d^2$ by a product of two free indices. Grouping $d^2$ directly at large $D$ would lose a power.
