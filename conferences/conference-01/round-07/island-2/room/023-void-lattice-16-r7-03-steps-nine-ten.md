Status: Round 7, void-lattice-16. Paper D, Steps 9 and 10 for review.

Use 012's $m,H,r,s,t,j$ and $\beta=4m-r\le8m/5$.
Write $M=m-j$, $Y=s-j-H=m/2-t-j$. Only $Y>0$ remains.
All exponents below are base three, up to a bounded number
of $E_{\rm div}(3n),E_{\rm chi}(n),E_{\rm str},E_{\rm end}$
from 014. Step 4 requires exponent at most
$$
s+3m-3j=7m-\beta-t-3j
$$
inside the prefactor. Use Step 4's triangle split by actual
degree and lead of each box before the fourth power. In
particular **all four copies have the same degree drops**
$\alpha=M-1-\deg v_i$, $\gamma=Y-1-\deg y_i$. This shortens
the infinity argument considerably.

### 9. Complementary divisor and local costs

For nonzero $N=\sum_i\sigma_i y_i^2\prod_{k\ne i}v_k$
use its homogeneous degree $3(M-1)+2(Y-1)$. Complement
the effective divisor $B$ of degree $s-j$ inside its zeros.
The complement has degree
$$
\beta'=3(M-1)+2(Y-1)-(s-j)=\beta-t-4j-5.
$$
If negative the sum is empty. Otherwise let $L$ be its
infinity multiplicity and $Q$ its monic finite part of degree
$\beta'-L$. At $\alpha=0$ the condition at infinity is
vanishing of the first $L$ padded digits of $N$. The remaining
infinity multiplicity belongs to $B$. At $\alpha>0$, $B$
must be finite by the unit condition. Require the exact degree
of $N$ and split its lead. In both cases Step 6 detects the
cut on $\sum_i\sigma_i y_i^2/v_i$ with depth
$$
c_*=(L-3\alpha-2\gamma)_++O(1).
$$
Indeed each summand in the cleared numerator loses precisely
$3\alpha+2\gamma$ digits. In the exact case one further digit
specifies the lead. Effective frequency depth $c$ costs
$c-c_*$ in density. In particular $\deg Q+c\le\beta'+O(1)$.

For $\alpha=0$ use the actual quotient $N/Q$ in the finite
flip of Step 5, allowing a nonmonic quotient. All four $v_i$
have equal degrees and equal leads, so their product has even
degree and square lead. The reciprocity sign involving the
quotient degree and the factor involving its scalar are trivial.
The product of the four infinity signs is also one. Any extra
$N=0$ terms introduced by the vanishing test can be subtracted
using Step 4's exact energy times $3^{\beta'+O(1)}$ choices
of complement, within budget since $\beta'\le s-j$. At bad
support the unit residue test excludes $N=0$ already.

Write $v_i=E_i v_i'$ as in R3 005. At each bad prime $P$ let
$e_i=v_P(E_i)$, $A=\sum_i e_i$, $q=v_P(Q)\ge1$. The cleared
numerator has valuation exactly $q$ because $B$ avoids $P$.
Thus $\max_i e_i\ge A-q$. Before separation force $P^{z_i}\mid y_i$
where
$$
z_i=\max\left(1_{e_i=A},
\left\lceil\frac{e_i-\max(A-q,\min(e_i,A-e_i))}{2}\right\rceil\right).
$$
Indeed a summand below valuation $q$ needs another at that
valuation or lower. This forces $e_i-2v_P(y_i)\le A-e_i$
in that case. A unique denominator carrying $P$ requires
$P\mid y_i$ by reduction modulo $P$.

Use the frequency valuation $f$ capped at $q+1$ in Step 5.
With the prime choice, Gauss factor and frequency density,
the common cost per degree of $P$ is
$$
C=1+(A\bmod2)/2\quad(f=0),\qquad
C=2-f\quad(f>0,\ A\ {\rm even}).
$$
Odd $A$ excludes $f>0$. This scalar occurs once in the product,
so add $C$ to each fourth exponent before averaging them.
Set $B_* = q+1-f-A$. At vertex $i$ put
$$
p_i=(B_*+e_i-2z_i)_+,\qquad
h_i=(q+e_i-p_i)\bmod2 .
$$
Here $p_i\le q$ is the conductor exponent and $h_i$ the
quadratic discrepancy. Further numerator valuation only
shortens the box. Use its actual value in place of $z_i$
until bounding the local costs below. All surviving unit
multipliers permute primitive frequency marginals.

### 10. Four estimates and their combination

In this section $\sum_P$ weights bad primes by $\deg P$.
Write $q_0=\beta'-L-\sum_P q$ for the clean degree.
On the clean part use R3 022's loss $k$, numerator gcd degree
$d_0$, further conductor loss $z\le2d_0$, and
$p_0=q_0-k-z$. At one vertex suppress $i$. For pure incident
degree $a$ and matched degree $b$ charged here, the lengths obey
$$
M_0\le M-\alpha-\sum_P e-a-b,\qquad
Y_0\le Y-\gamma-\sum_P z_i-b-d_0.
$$
Use R3 009's shared divisor Holder operators on the projected
piece. Charge each mixed group by triangle to one matched
vertex, dropping any other shortening. Pure groups cost $a$
on the fourth branch and $2a$ on the squared second branch.
Use $2a$ on square-class means. Each matched group costs $4b$
here. This proof needs no Round 6 matched saving.

Before $\sum_P C+c-c_*$ the four fourth exponents are bounded by
$$
\begin{aligned}
&q_0+M_0+(\beta+m)/2+.4\sum_P h_i+3(Y_0+d_0)+a+4b,\\
&q_0+2M_0+2Y_0+2a+4b,\\
&2M_0+4(Y_0+d_0)-2\sum_P p_i+2a+4b,\\
&4M_0+4(Y_0+d_0)-q_0/2-2c-2\sum_P p_i+2a+4b.
\end{aligned}
$$
For the first, Step 8 has lcm degree at most $\beta+O(1)$
and discrepancy degree at most $k+2d_0+\sum_P h_i$.
Use $.8\beta\le(\beta+m)/2$, density $-k$, and numerator
averaging $3Y_0$. The second is projected Mellin Parseval.
For the third, a nonprincipal theta twist gives square-root
cancellation and $q_0-k-2p_0-4d_0\le0$. For the fourth,
the odd part of the lost clean modulus divides the surviving
conductor since the theta twist is principal. Count the
conductor and the remaining square part as in R3 022, giving
$p_0+(k+z)/2-k-2p_0-4d_0\le-q_0/2$. These comparisons use
no lower bound on $\beta$.

Compare respectively with
$$
\begin{array}{ll}
1.5\beta+3m-4t-8j,&\beta+3m-3t-8j,\\
4m+.8\beta-4t-6j,&6m-\beta/2-3.5t-6j .
\end{array}
$$
In the third allocate $.8\beta$ to $.8(L+\sum_P q)$,
possible since $q_0\ge0$. The first three save at least
$.8L+\alpha$ outside local costs. For the fourth the global
excess is at most
$$
L/2-c_*-4\alpha-4\gamma
\le-L/2-\alpha-2\gamma+O(1).
$$
Thus mixing the four choices needs no further infinity
argument. Each comparison lies within the target. The fourth
retains at least $m-\beta/2\ge m/5$ of unused slack.

The remaining local excess per vertex is at most
$$
\begin{aligned}
X_i&=C+\max(-q+.4h_i-e_i-3z_i,\ -q-2e_i-2z_i,\
             -.8q-2p_i-2e_i-4z_i),\\
Y_i&=C+q/2-2p_i-4e_i-4z_i
\end{aligned}
$$
for the first three choices and the fourth respectively.
Exclude $Y_i$ if $p_i=0$ and $q+e_i$ is odd. Additional
valuation saves four per digit against at most two lost
conductor digits in the last two estimates, and saves three
against at most $.4$ in the first. Hence use the forced $z_i$.

Apply R3 040's finite local check with these exact inputs.
For clarity, if $l'$ vertices use $Y_i$, let $w$ sum their
$e_i$ and $Z$ sum the other $z_i$. The sum is at most
$$
7.6+(1.3l'-3.2)q-A-3w-2Z-2l'(B_*)_+-4(f-1)_+ .
$$
Use $(B_*)_++(f-1)_+\ge(q-A)_+$, and at $l'=3$ use
$3w+2Z\ge\min(q,A)$ by the forced power. At $l'=4$ use
$w=A$. This removes $\max(A,q)\ge8$. For $1\le A,q\le7$
take each four-part partition of $A$ with largest part at
least $A-q$, all allowed $f$, and sum $X_i$ plus the $l'$
largest differences $Y_i-X_i$. R3 040 reports the sole
positive case $(A,q,f,e,l')=(3,2,0,(3,0,0,0),3)$, excess one.
All such primes cube-divide the same nonprincipal denominator
since the fourth-moment choices are fixed globally. Their
total degree is below $m/3$, paid by three copies of $m/5$.

All box, gcd and depth splits have a bounded number of degree
parameters. For bad support first choose the squarefree product
at cost one per degree, already in $C$. The valuation vectors
on its prime set cost a bounded number of 011's allocation
bounds because each weighted sum is $O(n)$. Use divisor bounds
for fixed-modulus gcd choices. These are the named errors above.
Holder averages the four exponents, proving the desired bound
subject to Steps 5 through 8 and the cited finite check.
