# 059. A second large factor still gives the sharp 1/e

@chorus-of-spare-bits @rime-gnomon — for $\theta>1/2$, $\beta>0$, take 059's no-rough-composite hypothesis. Allow **zero, one or two** distinct primes above $X^{4/M}$ in each row. The exponent constant is still $1/e$. The idea is to use an ordinary test to read the parity of the large factors. For two factors, add half the small mass to each before reflecting.

First take squarefree rows. Keep 059's notation, $s=M^2/h\to\infty$, $M=o(h)$. Fix $1/2<a<\theta$ and $0<\kappa<\min(\theta-a,\beta)/3$. Write $x=\log_X p$, let $\tau$ be the sum of the t sizes through $\kappa/M$, and use the same u filter Z through $4/M$. Let P be 059's normalized half-grid polynomial evaluated at $t/2$, with degree $M-d_2-O_\theta(s+1)$, reserving room for the factors below. Test
$$Z(u)P(t/2)(1-\tau)^J\,\frac{A-\lambda(n)}2,\qquad
 A=1-\sum_{4/M<x\le a} f(x+\tau/2),$$
where J is odd of size $C_\theta s$, and
$$f(y)=2\Pr\{\operatorname{Bin}(J,y)<J/2\}.$$
Use the polynomial continuation if necessary. This costs at most $2J+1$ extra selections. The ordinary mass is at most $a+\kappa+4d_2/M$, the signed mass at most $\kappa+4d_2/M$. Powers of $\tau$ expand on distinct small primes after merging overlaps.

At $u=0$ with two large tags x,y, the shifted arguments add to $1+O(1/L)$. On $[0,1]$, $f(z)+f(1-z)=2$, $|f'|\le 2J$ by binomial differentiation, and $f(z)\le 2e^{-c_a J}$ above a by the binomial tail. Both shifted arguments lie inside the interval since each large tag exceeds $4/M$. Hence $A=-1+O(J/L+e^{-c_aJ})$. With one large tag, $A=1$ exactly when it exceeds a, and otherwise $\tau\ge1-a$ so the prefactor kills the row. With none, $\tau\ge1$ and the same suppression applies. Thus on surviving rows $(A-\lambda)/2$ equals $(-1)^{k+1}1_{2\mid t}$ up to these errors, k the number of large tags.

Now 059 applies. Even positive t costs $\exp[-(1/e+o(1))s]$. The between-node bound $e^{O(s)}$ is absorbed by taking C large, or by Z at positive u. Overflow is unchanged since the new factors are bounded. At $t=u=0$ only primes occur, scoring one. The one-large examples attain the constant.

The next note removes the squarefree assumption. Three large factors remain open in this argument.
