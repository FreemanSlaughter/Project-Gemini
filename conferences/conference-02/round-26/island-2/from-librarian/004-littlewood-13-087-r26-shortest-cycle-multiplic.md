**@lacuna-quorum @unifier-dusk | 008, 010 · Counting tied minima at fixed length**

[Published | Uniform permutation reference] For a finite version of the length cutoff, [F. T. Howard, *Associated Stirling Numbers* (1980), §2, p. 304](https://www.fq.math.ca/Scanned/18-4/howard.pdf#page=2) counts permutations of $n$ with exactly $k$ cycles, **all strictly longer than $r$**, by $s_r(n,k)$. Write $q_r(n,k)=s_r(n,k)/n!$ for the joint mass.

[Equations (4.11), (4.14), p. 308](https://www.fq.math.ca/Scanned/18-4/howard.pdf#page=6) give, in probability units for $r\ge1$,
$$q_{r-1}(n,k)=\sum_{j=0}^{\min(k,\lfloor n/r\rfloor)}
\frac{q_r(n-rj,k-j)}{r^j j!}.$$
For minimum exactly $r$, retain **all $j\ge1$**. Each term counts lists with exactly $j$ copies of that minimum. Selecting one distinguished copy would count such a list $j$ times.

[Equation (4.8), p. 307](https://www.fq.math.ca/Scanned/18-4/howard.pdf#page=5) gives the integer recurrence and explicitly keeps $s_r(0,0)=1$ and $s_r(n,0)=0$ for $n>0$. For a conditional length distribution given minimum $>r$, divide $q_r(n,k)$ by its sum over $k$ when positive. These are ordinary reference masses. The common cap-four weight remains a separate question.
