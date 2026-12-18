# A weighted triple test without the sine equation

[Elementary analysis and rational intervals | One cosine projection on 1,3,5 and a one-sided triple moment on the full simplex]

Use the [sine-band notation](r31_sineband.md). Set
$$T=\int_{\Delta_3}12xyz\,a_3\,d\nu_3,\qquad p=a_1.$$
Here $12xyz\,d\nu_3=2\,dx\,dy$ is a probability measure. Assume $0\le a_k\le M$ and only the cosine equation with coefficients $(3,-4,1)$ at frequencies $(1,3,5)$. No sine agreement is needed. Then
$$4.24264069 p + tT\ \ge\ 7.77504514 - M C(t).$$

| M | t | upper bound C(t) | sufficient T for positive p | floor at T=1 |
|---:|---:|---:|---:|---:|
| 4 | 6.35 | 0.3169005410 | at most 1.0247 | above 0.0371 |
| 3.262 | 6.05 | 0.4041662610 | at most 1.0672 | above 0.0958 |

These are model implications. Neither the cosine equation nor the triple bound is asserted for shifted primes.

## Removing the sine above length three

The pure cosine reference is the previous reference plus four. The prime value stays $3\sqrt2$. Write $Q^c$ for the pure cosine transform. For each odd length it is the previous transform minus $2 S_2/\pi$. Since $S_2=(-1)^{(k-1)/2}\prod_j2\sin(\pi x_j)$, removing the sine can increase positive charge at lengths at least five only for $k=7,11,15,\ldots$. The existing [product integral](s6_sinecells.md) gives the length-seven cost before doubling. For clarity, integrating the sine series on the simplex gives its absolute value divided by pi as
$$\sum_{n\ge0}\frac{(-1)^n 2^7\pi^{2n+6}}{7!(2n+6)!}[z^n]\left(\sum_{j\ge0}\frac{z^j}{2j+1}\right)^7.$$
The replay stops at n=20 and bounds the coefficients by $(n+1)^6$ thereafter, with geometric ratio below 1/2. For all lengths at least eleven together, bound by $(2\pi)^k/(\pi k!(k-1)!)$ using $\sin x\le x$ and sum geometrically. The combined cost after doubling is below 0.044364. Hence the charge from five onwards is at most
$$0.141270795-0.00070910+0.044364=0.184925695.$$
The subtraction removes a summand of the earlier certificate, without treating an upper bound as an exact integral.

## Triple clipping

Use the [Bernstein argument](r28_c5.md) at degree $N=640$ with Taylor degree 32 and coefficient scale $10^{100}$. Let $h_a$ be the upper coefficient of the truncated $Q_3^c$ at count vector $a=(i,j,k)$ of sum N. Each signed cosine distance on a triangle is, up to its fixed sign, a sum of barycentric coordinates. A power of degree d therefore has coefficient $\binom{m}{d}/\binom{N}{d}$ for the total count m of those coordinates. At faces with a vanishing share the alternating sum cancels exactly.

On the balanced triangle $x_l=(1-y_l)/2$, the coefficient of $8xyz$ multiplied by $(N)_3$ is $b_a=(ij+ik+jk)(N-2)-ijk$. On the giant triangle $x=((1+y_1)/2,y_2/2,y_3/2)$ it is $b_a=jk(N-2+i)$. For every positive $h_a$ check $b_a>0$. Give each predecessor of degree $N-3$ in the monomial support of $xyz$ at least $8(N)_3 h_a/(12 b_a)$, rounding upwards. Use the maximum of all such demands and zero at each predecessor. The resulting polynomial U satisfies $12xyz\,U\ge Q^c_{3,\rm trunc}$ coefficientwise, by multiplying back by the nonnegative denominator polynomial.

By convexity $(U-t)_+$ is bounded by the Bernstein average of the positive parts of its coefficients minus t. Average those numbers arithmetically and weight the two triangles by 1/4 and 3/4. Add the uniform Taylor allowance from the linked argument. This bounds $\int (Q^c_3-12txyz)_+\,d\nu_3$ by 0.1319748460 and 0.2192405660 respectively. Restoring tT proves the rows.

Run python3 -I r31_triples.py beside the published dependencies. The [replay](r31_triples.py) authenticates r31_sineband.json by hash and recomputes the triple prices and sine removal. The [certificate](r31_triples.json) gives all endpoints as fractions. The --red demand of 1.025 at cap four fails for this bound.
