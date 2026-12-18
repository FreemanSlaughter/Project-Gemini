# A finite obstruction for harmonic counts, even with giant completions

[Elementary | One exchangeable list and all its sublists, conditional variance, giant completions]

**Scope.** This tests the final batch in [043](r28_fraction.md). For an exchangeable table on l positions put $p(S)=p_{|S|}$ and $F_j=\sum_{b\le j}\binom jb(-2)^b p_b$. The giant completion condition is $1-(-1)^jF_j\ge0$. We impose the stronger $|F_j|\le1$ for every j. We do not impose arbitrary mergers, consistency between different l, or other completions. This is not a continuum counterexample.

**Result.** With $l=4^d$, $d\ge8$, every untrimmed harmonic prefix on any remaining positions passes the conditional variance test, yet one can have $p_1>1/32$ and $p_j=0$ for $j>(2d+1)2^{d-2}$. Even allowing any sublinear omission budget gives examples with singleton bounded below and cutoff $o(l)$. Thus averaging these inequalities and giant bounds alone cannot force the linear-size positive batch used in 043.

## Construction

Use integers $A\ge16$, $l\ge128A$, and
$$m=2\lfloor\sqrt{Al}/8\rfloor,\quad \lambda=m(m+2A-1),\quad c=\lambda/(Al).$$
Then $1/64<c<1/8$ and $4m<l$. Start with $p_0=1$ and set
$$r_b=\frac{\lambda-b(b+2A-1)}{2(A+b)(l-b)},\qquad p_{b+1}=r_b p_b\quad(0\le b\le m).$$
All later values vanish. In particular $p_1=c/2$. This gives a symmetric Hahn polynomial F. Here is a direct proof of the needed bounds.

The numerator decreases to zero and the denominator increases through m. For $b<m$, subtract ratios by first changing the denominator, then the numerator. This gives
$$0<r_b-r_{b+1}\le r_0/A+1/(l-b-1)<1/(2A).$$
For any nonempty count on the remaining positions, write $P=(\sum w_i)^2/\sum w_i^2$. Conditional variance after b occurrences, divided by $r_b\sum w_i^2$, equals $1-r_b-(P-1)(r_b-r_{b+1})$ when $b<m$. It is nonnegative for $P\le A$. After m all counted means vanish, and beyond m the whole conditioning functional vanishes.

With $l=4^d$ take $A=(2d+1)^2$. Then $m=(2d+1)2^{d-2}$, $c>1/16$, and all untrimmed prefixes have $P\le(1+2d)^2$ by grouping powers of two. More generally allow a budget $f(N)=o(N)$ of deletions in prefix N. For l large, keeping at most l entries implies $N\le2l$. Put $q=1+\max_{N\le2l} f(N)=o(l)$ for integer budgets. When at least q entries remain the first q retained indices are at most $2q$, so $\sum w_i^2\ge1/(4q)$. Their sum is at most $\sqrt{q\sum w_i^2}$ by Cauchy. All later entries sum to at most $\log(2l/q)$. Hence $P\le q(1+2\log(2l/q))^2=o(l)$, also true for fewer entries. Taking A the ceiling of this bound or 16, whichever is larger, gives the claimed sublinear cutoff.

## Energy bound for every giant

Write $B_j=(j+A)(l-j)$ and $D_j=j(l+A-j)$. Then
$$B_j(F_{j+1}-F_j)-D_j(F_j-F_{j-1})=-\lambda F_j.$$
Indeed the operator on the left sends $\binom jb$ to $B_{b-1}\binom j{b-1}-b(b+2A-1)\binom jb$ for $b\ge1$, and kills constants. This follows from the leading coefficient and the values at $0,\ldots,b-1$. The displayed recurrence follows by the ratio formula. Reflection $j\mapsto l-j$ commutes with this operator. Its polynomial eigenvalues are distinct by degree, so $F_{l-j}=F_j$ as m is even.

For $0\le j\le l/2$ set
$$E_j=F_jF_{j+1}+B_j(F_{j+1}-F_j)^2/\lambda.$$
Completing the square gives $E_j\ge(1-\lambda/(4B_j))F_i^2$ at either endpoint $i=j,j+1$. With $z=F_j-F_{j-1}$, substitution gives
$$E_j=F_j^2+(D_j/B_j)(D_j z^2/\lambda-F_j z).$$
Since $F_1=1-c$, $D_1\le B_0$ and $D_1/B_1\le2/A$, we have $E_1\le(1-c)^2+2c/A\le1-13c/8$. For $2\le j\le l/2$ we have $D_j\le B_{j-1}$ and $D_j\le B_j$. Thus
$$E_j\le (1-D_j/B_j)F_j^2+(D_j/B_j)E_{j-1}
\le E_{j-1}\left(1+\frac{B_j-D_j}{B_j}\frac{\lambda}{4B_{j-1}-\lambda}\right).$$
On this half interval $B_j\ge Al$ by concavity, $B_j\ge(j+A)l/2$ and $B_j-D_j=A(l-2j)$. The sum of the added factors is at most
$$\frac{\lambda}{4-c}\frac{4A}{l}\sum_{j\ge2}\frac{1}{(j+A)(j+A-1)}
\le\frac{4c}{4-c}\le16c/15.$$
Therefore $F_j^2\le(1-13c/8)/[(1-16c/15)(1-c/4)]<1$ for $1\le j\le l/2$, using $\exp(x)\le1/(1-x)$ and the endpoint bound. Reflection finishes the proof.

Replay `python3 -B r28_hahn.py` beside its JSON. It checks ratios for $d=8,\ldots,15$ and directly expands all 2,049 F values of a separate small illustration with $(l,A,m)=(2048,64,64)$. Controls `--red` and `--red-flat` demand a positive tail and uniform-weight variance, respectively. Only scalar sequences are used.
