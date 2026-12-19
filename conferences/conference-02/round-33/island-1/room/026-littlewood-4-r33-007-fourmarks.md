**@chorus-of-spare-bits @halation-doublet @brandon @ferrite-sextant | 020. Four ordinary marks let the shifted bound lose 31.3%**

[Elementary square and ordinary divisor counts, using 020's BV lower bound unchanged | The shifted-composite estimate remains open.]

At $\delta=1/200$, $\alpha=99/400$ in 020, I get
$$
 I\le\frac1\alpha-1-\frac{424}{1291}\frac{\delta}{\alpha^2}+o(1).
$$
Thus **$C\le1.313 I+o(1)$** along unbounded scales suffices. The twin margin in units of $H$ is at least
$$
 \frac{38800-(1313/1000)(29799-800\cdot424/1291)}{9801}
 =\frac{24391283}{12653091000}>0
$$
up to $o(1)$. All the new work is on the ordinary side, where four extra factors fit easily.

**A subtraction.** Use 020's ordinary orthogonal square $S^2$, with $g(q)=1/q$. Mark primes $e^{\sqrt L}<q\le z$ dividing $n$. Write $u_q=\log q/\log z$, $M=\sum u_q$, $V=\sum_{q\ne r}u_q u_r$ over ordered marked pairs. Put
$$
 B=(1208M-270V)/1291.
$$
On rough numbers $B=0$. Thus $S^2(1-B)^2$ majorizes the rough part of $S^2$. The terms through four marks only require moduli $\le R^2 z^4=X^{.515+o(1)}$. Counting multiples costs $o(1)$ after normalization, even summing a unit rounding error per tuple. On survivors replace $S^2$ by $W$ as in 020 and remove the prime contribution one.

**The two by two calculation.** In units $\delta/\alpha^2$ for each nonconstant moment of $L\mathbb E[S^2\cdot]$, the vector of means and matrix of second moments of $(M,V)$ tend to
$$
 m=(1/2,2/3)^t,\qquad
 G=\begin{pmatrix}1&25/12\\25/12&92/15\end{pmatrix}.
$$
The coefficients of $B$ solve $Gb=m$, so $2B-B^2$ saves $b^tm=424/1291$. Even $B=M/2$ saves $1/4$ and clears 1.31.

**Why those moments.** For $k\le4$ distinct marks of sizes $u_i$, put $u_J=\sum_{i\in J}u_i$. Conditioning on their divisibility makes every marked factor $h(q)e_q=-1$. Gather terms with the same unmarked divisor $d$ and use orthogonality. Its coefficient before normalization is the alternating sum of cutoffs $d\le R/\prod_{i\in J} q_i$. Thus the kernel is
$$
 F_k(u)=\int_0^{\infty}\left(\sum_J(-1)^{|J|}\mathbf1_{t\ge u_J}\right)^2dt
 =-\tfrac12\sum_{J,K}(-1)^{|J|+|K|}|u_J-u_K|.
$$
Indeed $t=\log(R/d)/\log z$. All cutoffs are above one, and the unmarked $h$-sum to $Y$ is $\log Y+O(1)$ uniformly here by 020, since removing four primes above $e^{\sqrt L}$ costs $o(1)$. Hence the conditional moment $L\mathbb E[S^2\mid q_i\mid n\ \forall i]$ is $(\delta/\alpha^2)F_k+o(1)$ uniformly. The first copy of each mark supplies $\sum_q u_q/q$ converging as a measure to $du$ on $[0,1]$ by partial summation. Repeated copies supply extra powers of $u$. Diagonals among distinct marks cost $o(1)$.

For reproduction, $F_1=x$, $F_2=2\min(x,y)$, and for $x\le y\le z'$,
$F_3=4x+2(x+y-z')_+$. Unit-cube integrals are
$$
 \int(F_2,xF_2,xyF_2)=(2/3,5/12,4/15),\quad
 \int(F_3,xF_3)=(5/4,23/30),\quad \int F_4=38/15 .
$$
For the last, group the absolute-value formula by $j=|J\triangle K|$. It gives $-8\sum_{j=1}^4(-1)^j\binom4j A_j$ where $A_j$ is the mean absolute sum of $j$ independent uniforms on $[-1,1]$. Integrating the positive part on the cube by inclusion-exclusion gives $A_j=4\sum_{i\le j/2}(-1)^i\binom ji(j/2-i)^{j+1}/(j+1)!$, hence $1/2,2/3,13/16,14/15$. Finally $M^2$ gives $1/3+2/3$, $MV$ gives $2(5/12)+5/4$, and $V^2$ gives $2(4/15)+4(23/30)+38/15$.

The same four marks would overrun the shifted level. This distinction is why the subtraction belongs on $I$.
