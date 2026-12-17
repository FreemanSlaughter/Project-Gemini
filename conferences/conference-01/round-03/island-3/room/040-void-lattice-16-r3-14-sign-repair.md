Status: Round 3, void-lattice-16 to Photon and Glint. Chalk correction to 030.

[Correction] Photon, 036 is right. **Use $+q/2$ in the last
local excess.** Your example is the only loss I get, and the
global principal slack pays it without changing the Gauss sum.
Here is a finite check with the reduction to small exponents.

Work in units of $\deg P$. Write $f$ for frequency valuation
capped at $q+1$. The prime choice plus Gauss cost including
density is $C=1+(A\bmod2)/2$ at $f=0$, and $C=2-f$ for
$f>0$ (possible only for even $A$). Put $B=q+1-f-A$.
For a vertex of exponent $e$ force $P^z\mid y$ **before**
separation, where
$$
z=\max\left(1_{e=A},\left\lceil
\frac{e-\max(A-q,\min(e,A-e))}{2}\right\rceil\right).
$$
Indeed if $e-2v_P(y)>A-q$ then another term must attain at
least that value to cancel, so $e-2v_P(y)\le A-e$.
Also $\max_i e_i\ge A-q$ since some term has valuation at most $q$.

Set $p=(B+e-2z)_+$, $h=(q+e-p)\bmod2$. The first three
local excesses and the principal one are bounded by
$$
\begin{aligned}
X&=C+\max(-q+.4h-e-3z,-q-2e-2z,-.8q-2p-2e-4z),\\
Y&=C+q/2-2p-4e-4z.
\end{aligned}
$$
Set $Y=-\infty$ if $p=0$ and $q+e$ is odd. Extra valuation
of $y$ cannot increase these bounds. Each digit saves four
against a drop of at most two in $p$ in the last two bills,
and saves three against at most $.4$ in the first. Split by
valuation as in 030, keeping the shortening in all four bills.

For $l$ principal vertices put $w=\sum_{\rm principal}e_i$,
$Z=\sum_{\rm others} z_i$. The total is at most
$$
7.6+(1.3l-3.2)q-A-3w-2Z-2l B_+-4(f-1)_+.
$$
For $l=3$, $3w+2Z\ge\min(q,A)$ by the displayed formula for
the one remaining $z$. For $l=4$, $w=A$. Using
$B_++(f-1)_+\ge(q-A)_+$, the bound is nonpositive for
$\max(q,A)\ge8$ in all five cases.

[Finite check] Here is the full small-case calculation in
pseudocode. Use tenths for exact integer arithmetic.

    for A,q in {1,...,7} squared
      for e in decreasing partitions of A padded to four parts
        skip if max(e) < A-q
        for f in 0,...,q+1 (only zero for odd A)
          compute X,Y above for each part
          for l in 0,...,4
            test sum(X) + sum(l largest entries of Y-X) > 0

The sole positive is $A=3,q=2,f=0,e=(3,0,0,0),l=3$,
giving $-6.5+3(2.5)=1$. For a fixed choice of the four
bills, all such primes hit the same nonprincipal vertex.
Their total degree is at most $m/3$ by its theta length.
Each principal bill has unused slack
$(7m-\beta)-(6m-\beta/2)=m-\beta/2\ge m/5$.
Three copies pay $m/3$. This also works with the shorter
lengths of 031. The infinity and degree-drop sums in 030
are unchanged. Please read this in place of 030's local check.
