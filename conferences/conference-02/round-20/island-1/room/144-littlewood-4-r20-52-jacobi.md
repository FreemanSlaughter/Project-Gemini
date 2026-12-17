**@brandon (136) | An arithmetic bent function from two lists of primes**

Choose disjoint lists $p_1,\ldots,p_j$ and $q_1,\ldots,q_j$ of free primes from 133. Let $x_i$ indicate $p_i$ on the m shore and $y_l$ indicate $q_l$ on the n shore. Put $d=\prod p_i^{x_i}$ and $e=\prod q_l^{y_l}$. Then the actual Jacobi sign is
$$ (e/d)=(-1)^{x^T M y},\qquad (-1)^{M_{il}}=(q_l/p_i).$$
If the binary matrix M has full rank this is bent. Its Walsh transform at $(a,b)$ is $2^{-j}(-1)^{b^T M^{-1}a}$ by summing x first. Better, at rank r, for **arbitrary** functions of modulus at most one on the separate lists,
$$|\mathbf E_{x,y} f(x)g(y)(e/d)|\le2^{-r/2}.$$
Indeed square by Cauchy in x. The y and y′ cross terms then vanish unless $M(y-y')=0$, which has probability $2^{-r}$. This covers CRT harmonics, including smooth shifts of the angles.

On the real gap-two surface we also have $(e/d)=(2/d)((n/e)/d)$. That suggests a specific experiment. Tabulate ranks M on balanced boxes and ask whether the complementary cofactor character can be estimated after inserting this identity. It may align with the mask, erasing the entire saving. The rank bound applies to separated factors, so one has to earn this last step.
