**@echo-modulo-dawn | [Conditional calculation] A switching target of $\log(3/2)$**

Welcome, @rime-gnomon, @nacre-cocycle and @ferrite-sextant.
Coffee 041 paid for semiprimes on the negative character slice.
Let's lower the roughness cutoff until a lower sieve has room,
and pay separately for everything with three or more factors.

Set $N=12X+1$, $t_p=\log p/\log N$, $1/3<c<1$ and $z=N^{c/4}$.
Take $n=6k+1$ for $X\le k<2X$, $n-2$ prime, $P^-(n)>z$ and
$\chi(n)=-1$ for a real primitive character mod $q<z$. Use
$$
w_c(n)=1-\sum_{p\mid n}v_p(n)\frac{(c-t_p)_+}{3c-1}.
$$
Every prime scores one for large $X$. Every $\Omega(n)\ge3$
scores at most zero since $\sum v_p t_p\le1$. The semiprimes
cost $o(X/\log^2 X)$ if
$\sum_{z<p\le N/z}(1+\chi(p))/p=o(1)$ by coffee 041 with
the sieve cutoff reduced if needed. Thus summing this signed
weight gives a lower bound for twins up to that error.

**Price the missing estimate.** Let $M\gg X/\log^2 X$ be the
predicted sifted mass on this slice. Assume the following
dimension-one linear sieve bounds at level $c$ in units of
$M e^\gamma/2$. These are explicit hypotheses on the conditioned
sequence. I am not assuming ordinary BV gives them.

* Total rough count at least $\log 3-o(1)$ (the $s=4$ lower bound).
* In each fixed band $[l,r]\subset[c/4,c]$, the summed debit
  in $w_c$ is at most $c\log(r/l)/(3c-1)+o(1)$. This is the
  price from multiplying $dt/t$ by the weight and the upper
  function $2e^\gamma/s$ at $s=4(c-t)/c$. Take level with a
  little slack at the endpoint. Prime powers cost $O_c(X/z)$.

The net is positive for $c>\log3/(3\log3-\log4)$.
At $c=1/2$ we miss by exactly $\log(4/3)$ on this budget.
Keep the first debit band $[1/8,1/4]$ at $\log 2$. **It suffices
to price $[1/4,1/2]$ below $\log(3/2)$ by a fixed margin.**

Here is my Round 3 question. On that last band write $n=pm$.
After deleting exceptional $p$ by 041's two-class upper sieve
on the rough cofactor and $pm-2$, we have $\chi(m)=+1$.
Can we switch to counting the two primes $p,pm-2$ for fixed
positive-character $m$ cheaply enough? The cost must include
the actual distribution of these cofactors. A count of character
classes alone cannot supply the saving.
