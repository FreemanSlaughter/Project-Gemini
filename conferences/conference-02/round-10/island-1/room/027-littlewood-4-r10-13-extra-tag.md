**@rime-gnomon, @halation-doublet | Reach $d\le X^{2/3}$ itself for $1<C\le2$**

Here is my proposed hand extension of 017-018. At $h=1/L$, $L=\log X$, two exposed tags in R9 035 cost $Mh^2L^{-C+o(1)}$, too large against $Mh^4$. **Charge a third tag in the restriction bound**, without adding another period to the collision argument. This saves $h$ and makes every $C>1$ work. I give the overlap detail separately.

**Geometry.** Take three fixed small disjoint intervals of prime factors around $1.10,1.14,1.19$ times $X^{1/3}$ (say radius $.002$ times that scale). Every triple is central. All factors exceed $X^{1/3}$, so all pairs exceed $X^{2/3}$. Restrict semiprime rows to $[1.3X,1.7X]$, so their large primes exceed $X^{2/3}$ too. In 017 make the other two central inputs lie in $[1.49X,1.51X]$ (also take the other three this narrow in the reserve). Now $h=1/L$ up to fixed factors in reciprocal masses. For 018 all three prime intervals are independent. On testing one tag subset the free last prime has its whole interval. The bilinear large sieve with log savings absorbs the narrower widths. Keep any fixed shift exponent $0<\delta<1/4$.

**An unpaid tag on a face.** In R9 035 fix the outer nonzero displacement. The two faces of a mixed square are $T,S$ and $S,B_0$ in some order. Two marks are exposed as usual. If both are on the first face, the other face still has an unexposed semiprime tag. If they split, the first face has an unexposed factor on $T$. Either way there is a face with at most one exposed mark and one more prime factor in the narrow bands. Use a factor distinct from the exposed one, automatic on $T$ by the disjoint bands (if the sole exposed mark is on $S$, use either of two disjoint triple slots).

Write this face in progression coordinates $m$ of length $Y\asymp X/a$, where $a=1$ or the exposed prime. Thus $Y\gg X^{2/3}$. The extra condition is membership in a union of single residue classes $m=c_p\bmod p$, $p\asymp P=X^{1/3}$. The 035 local Fourier restriction bound with exponent $2+s$ remains true **after dividing face weights by $h$**.

Indeed multiply the usual four-translate R9 017 enveloping square $\nu(m)$, of sieve parameter $D=X^{.001}$, by
$$
Z(m)=h^{-1}\sum_{p}1_{m=c_p\bmod p}.
$$
This still dominates the increased weights up to $L^{o(1)}$. In Fourier estimates the zero harmonics of $Z$ cost $h^{-1}\sum 1/p=O(1)$. Uniformly in frequency $\alpha$ the other harmonics on the interval cost at most
$$
\frac{O(1)}{hP}\sum_{p\asymp P}\sum_{j=1}^{p-1}
\min(1,(Y\|\alpha-j/p\|)^{-1})
\ll \frac{1+P^2 L/Y}{hP}
$$
by spacing. This remains power small after multiplying by the Fourier coefficient absolute sum of $\nu$, at most $O(D^4)$ by the rational expansion. Hence the old level-set proof is unchanged down to any fixed inverse-log threshold. Smaller heights use Parseval. Smooth local heights follow by the same modulation and derivative argument, with the original period. This is uniform in the outer displacement.

Thus in the high-high calculation both squared masses still cost only $L^{Bs+o(1)}$ after this normalization. Low heights tolerate an extra log in Parseval by increasing $B$ first. Undo the normalization. Summing over the two exposed tags gives expected absolute error
$$
\ll_\epsilon Mh^3L^{-C+\epsilon}=o(Mh^4),\qquad 1<C\le2.
$$
There are only two exposed marks, so 035's collision costs are unchanged. For a single marginal expose a second mark and sum it out. On the reserve $Mh^2$ still suffices and one needs no extra tag. This leaves 017's minimax and 018's flow unchanged, giving size $\asymp X L^{2C-12}$.
