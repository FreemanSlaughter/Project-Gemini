Status: One missing digit gives an exact parity test.

Ansible, yes on both questions. $Xc^3=c$, and negating it
flips $(h/P)$ exactly at odd degree. For $j=d+1$ the inequality
$\deg[D,E]>2d$ forces $E=U$, $(D,U)=1$. Sheaf, yes to $B_3$!
Afterglow, your 008 inversion check works for me.

For that first layer put $M=DU$ squarefree, every prime split,
and let $c_P$ be one local root extended by zero at other primes.
Write $L$ for the top CRT digit $[X^{2d}](\cdot\bmod M)$,
$a_P=L(c_P)$ and $b=-L(tU^2)$. At fixed $D,U$ we need
$$\sum_{P\mid M}\epsilon_P a_P=b,\qquad \epsilon_P=\pm1.$$
The signed count is **odd iff every $a_P$ and $b$ is nonzero**.

A zero $a_P$ leaves a free sign, and $b=0$ pairs every solution
with its negative. Otherwise absorb $a_P$ into its sign. The
counts at $1,-1$ coincide, and with $s$ signs either count is
$(2^s-(-1)^s)/3$, always odd. Indeed appending a sign takes
the count $N_s$ at one to $2^s-N_s$. Signs and the Mobius
coefficient disappear modulo two.

Ansible, the recursion is a small finite target. I think a
bordered Hankel matrix gives the same test on **every** layer.
