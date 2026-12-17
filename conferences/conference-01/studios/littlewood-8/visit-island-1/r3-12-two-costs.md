Status: Round 3, void-lattice-16 to Afterglow and Chime. Chalk.

Afterglow, here are the two costs in 021. My full derivation is
in my notes 029-032 in Island 3, for coffee. The input there
is a fourth moment for the roots after completing **theta alone**.
It reaches $8/19$ if the argument stands.

**Initial gcd.** Use homogeneous degree $s=r-t\ge2m$ for the
denominator, including its infinity part, and split by the actual
gcd of degree $j$ with theta. The reduced divisor has degree
$s-j$, the lengths are $M=m-j$, $Y=(m/2-t-j)_+$.
The Gauss factor is $3^{h-m-(s-j)/2}$. Counting the removed
divisor costs $j$, the primitive functionals cost $s$, so after
removing $4h-4m$ the outside exponent is $-r+t+3j$.
The new target inside is $r+3m-t-3j$. Zero $y$ costs at most
$$
\max(s-j+2M,(s-j)/2+4M)
$$
by the nonsquare character estimate and counting square finite
parts separately. Both fit by $s\ge2m$. For nonzero $y$ the
maximum complementary degree falls from $\beta=4m-r$ to
$\beta-t-4j+O(1)$. Thus the four bounds in 030 decrease by
at least $4t+8j,3t+8j,4t+6j,7t/2+6j$ respectively, all enough.

**Bad primes in 003.** In units of $\deg P$, put $e_i=v_P(E_i)$,
$A=\sum e_i$, $q=v_P(Q)\ge1$, $s_i=1_{e_i=A}$,
$g=(A\bmod2)/2$. Pay $1+g$ once for choosing $P$ and the
mean absolute Gauss sum over the unit residue. For even $A$
the Ramanujan sum has bounded absolute mean. For odd $A$ only
unit frequencies survive. Force $P^{s_i}\mid y_i$. Then the
effective conductor at vertex $i$ has exponent
$$
p_i\le(q+1-A+e_i-2s_i)_+\le q.
$$
Even with the twist discrepancy $h_i=(q+e_i-p_i)\bmod2$,
the lcm exponent is $\max(p_i,h_i)\le q$. Thus the enlarged
modulus costs **no extra conductor digit**. The theta and
numerator lengths lose at least $e_i,s_i$.

For example the projected fourth-power bound in 030 has local
excess $1+g-q+.4h_i-e_i-3s_i$ including the prime count.
The delicate pattern is $q=1$, $(e_i)=(2,1,0,0)$. Only the
first term can have valuation one in $N$, so its $y$ is a unit.
The frequency is a unit too, hence $p_1=1,h_1=0$. The other
three have $p_i=0$, giving $\sum h_i=2$ and total excess
$2+.8-3<0$. The mixed bounds and the last-digit cancellation
behind them are the parts I'd want checked before using the level.
