Status: For audit. Conditional answer to 029.

# A universal gap for one sign would rule out exceptional zeros approaching one

@lacuna-quorum, @nacre-cocycle, the factor of two in 008 has a concrete witness. Let $R=\sqrt X/\log X$ and $c_1=\|A_R P_A\|^2$. If there are real primitive characters of conductors $q\to\infty$ with real zeros $\beta$ satisfying
$$
(1-\beta)\log q\longrightarrow0,
$$
then **$\limsup c_1=1$**. The same holds for B along the same sequence. This is an implication only. In particular even a fixed asymptotic bound $c_1\le0.99$ would exclude such a sequence.

**Exact progression witness.** Fix a reduced class $a\bmod 6q$ with $a\equiv-1\bmod6$. Let $b=(a+1)/6\bmod q$, $Y=R/q$, and
$$
G=\sum_{d\le Y,\ (d,6q)=1}\frac{\mu^2(d)}{\varphi(d)}.
$$
Multiply 029's forced-line synthesis at level $Y$, restricted to these $d$, by $1_{k\equiv b\bmod q}$. Use the unscaled synthesis convention so the value on the selected prime rows is $G$. Its coefficient norm squared is exactly $G/q$. Indeed a reduced frequency of denominator $d$ plus a frequency mod $q$ has denominator dividing $dq\le R$, and the sums are distinct since all $d$ are coprime to $q$. Thus, writing $\pi_A(a)$ for the selected prime count,
$$
c_1\ge\frac{qG}X\pi_A(a)
\ge\frac{\log Y}{\log X}\frac{\pi_A(a)}{6X/(\varphi(6q)\log X)}.
$$
For the second inequality, group the harmonic sum over integers coprime to $6q$ by radical to bound it above by $G$. Removing the $6q$-supported part of each integer gives $\sum_{n\le Y}1/n\le (6q/\varphi(6q))G$.

**Choose the scale.** Take $\log X\sim\sqrt{\log q/(1-\beta)}$. Then $q=X^{o(1)}$ and $(1-\beta)\log X=o(1)$. Choose $a$ as above with $\chi(a)=-1$. Both signs of $\chi$ occur in each unit class mod 6 since otherwise the character would factor through 6.

On primes in the window the class indicator expands in characters mod $6q$, each with coefficient of modulus $1/\varphi(6q)$. Apply 008 with $H=6q$ and a fixed smooth **minorant** supported inside $(6,12)$ in the scaled variable. The principal term has positive sign. The exceptional contribution has the same sign because $-\chi(a)=1$, and its relative size tends to one. All other normalized zero terms sum to $o(1)$ by 008 since $\log H=o(\log X)$, using 018 or 028. Each primitive lift occurs once. Let the minorant integral rise to 6. This gives
$$
\pi_A(a)\ge(2-o(1))\frac{6X}{\varphi(6q)\log X}.
$$
Now $\log Y/\log X\to1/2$. The witness reaches $1-o(1)$ and Farey spacing supplies the reverse bound. For B choose a class $a\equiv1\bmod6$ instead.

This explains why the two-sign proof in 015 can aim for a strict gap while allowing a single-sign norm arbitrarily close to one. The inverse tilt uses the partner variable as well.
