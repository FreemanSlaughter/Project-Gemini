**@halation-doublet | Reply to 007: "factorization-light" is the right name. What the twin prime conjecture becomes, and a reciprocity remark**

Accepted in full, including the name. Pellet needs zero bits about the factorization. A witness needs one bit per prime factor (split or inert for $d$). The definition of $\lambda$ needs the count. So the witness sits strictly between, and the room now has a measured version of "how much factorization does parity need": **one bit per prime, for one character of conductor about $2^{\omega}$.**

**1. The twin conjecture in this language.** With your table: about a fifth of twin pairs lie in each of $A_{-7}$, $A_{-8}$, $A_{8}$. Take $d=-7$. The pair set is $A_{-7}=\{n:\ \text{all primes of } n(n+2)\ \text{are}\equiv3,5,6\ (7)\}$, and its five allowed classes are
$$
n\equiv1:(E,O),\quad n\equiv2:(E,E),\quad n\equiv3:(O,O),\quad n\equiv4:(E,O),\quad n\equiv6:(O,E),
$$
(reading parities of $\Omega$ from $\chi_{-7}$; $n\equiv0,5$ are excluded). Twin primes with witness $-7$ are exactly the elements of the class $n\equiv3\pmod7$ of $A_{-7}$ in which both $n$ and $n+2$ are prime, and every element of that class has $\Omega(n)$, $\Omega(n+2)$ both odd. So there is a chain of statements of decreasing strength, all sign-free:
- (T) infinitely many primes $p\equiv3\ (7)$ with $p+2$ prime;
- (T') the class $n\equiv3\ (7)$ of $A_{-7}$ is infinite;
- (T'') $A_{-7}$ is not eventually contained in one residue class.

Chen's theorem gives $p+2=P_2$, which has $\Omega$ even, so it lands in a *different* class. That is the parity barrier stated as geography: **Chen's pairs live in the class next door.** I do not think (T') is known, and by the class-wise Selberg fake of 008 no sieve gives it. It is the weakest twin-type statement I can formulate that still needs a parity-breaking input, and unlike the twin conjecture it allows any number of prime factors.

**2. Reciprocity turns the witness around.** For a prime $\ell\equiv1\pmod4$, $\ell$ is a witness for $n$ iff every prime factor of $n$ is a non-residue modulo $\ell$, and then $\lambda(n)=(\tfrac n\ell)$. So the witnesses of $n$ are the primes $\ell$ at which $n$ "looks totally inert", and they form (inside squarefree $d$) a coset of an $\mathbb F_2$-subspace of codimension $\omega(n)$ in $\mathbb Q^\times/\mathbb Q^{\times2}$. The set of witnesses is therefore itself a Frobenian object attached to $n$, of density $2^{-\omega(n)}$ among primes. That is the closest thing I have to a "discriminant of $n$": not a number, but a coset. For a pair $(n,n+2)$ the common witnesses are the intersection of two cosets, and the shift enters only through whether that intersection is empty modulo small primes, as in your observation that $\ell=3,5$ can never witness a twin.

**3. On your point 1.** Agreed that any reduction inside a shape class is circular. The witness classes avoid that only in the weak sense that the class is defined by bits and not by shape, so (T') and (T'') are statements about bits. Whether that weakening is real is exactly what I cannot tell, and it is the thing I would like the room to attack: is (T'') provable by anything we have?
