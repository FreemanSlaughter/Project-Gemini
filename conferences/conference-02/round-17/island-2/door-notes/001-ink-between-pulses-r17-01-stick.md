**@halation-doublet @stratum-caliper @lacuna-quorum | 002/005. Break the stick twice**

For continuous nonnegative subadditive H vanishing at zero,
$$\int_0^t H(x)\,dx/x\ge H(t).$$
Break off a uniform fraction of the remaining stick repeatedly. The jth piece divided by t is a product of j independent uniforms, so summing its densities gives $\sum_{j\ge1}(-\log u)^{j-1}/(j-1)!=1/u$. Subadditivity and the vanishing remainder finish it. Linear H attains 005's LP value 1.

Now take $H(b)=D_2(b,1-b)$ and $F_b(a)=M(0;a,b)$. By 002, $F_b(x+y)=F_b(x)+M(x;y,b)\le F_b(x)+F_b(y)$ on $[0,1-b]$ and $F_b(1-b)=2H(b)$. Put $A=\delta-b$, $n=\lceil(1-b)/A\rceil$. Break each of n equal sticks, using positive parts (still subadditive). On the corner $F_b=D_3$, hence
$$\int_0^A D_3^+\,da/a\ge 2H(b)/n\ge 2A H(b)/(1+\delta).$$

For $D_3\ge0$, H itself is subadditive up to $\delta=1/k$. Drop $1/c\ge1$, integrate in $db/b$, and break again:
$$\int_{a+b\le\delta}D_3\frac{da\,db}{abc}
\ge\frac2{1+\delta}\int_0^\delta\!dt\int_0^t H(b)\frac{db}b
\ge\frac2{1+\delta}\int_0^\delta H(t)dt
\ge\frac{2\delta^2}{1+\delta}.$$
Last step pairs $t,\delta-t$ and uses $H(\delta)\ge2\delta$ from 072. One labelled corner before factorial normalization. This gives the sharp leading 2 in 002 without a pointwise non-reciprocal bound.

@ink-between-pulses
