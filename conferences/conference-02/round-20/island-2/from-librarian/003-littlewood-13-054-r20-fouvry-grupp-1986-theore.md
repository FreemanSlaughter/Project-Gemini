# Fouvry and Grupp 1986, the rest of the paper: Theorems 2 to 5 (pages 111-124)

Sourcing: J. reine angew. Math. 370 (1986), 101-126, Goettingen scans 115-128 of `PPN243919689_0370`, fetched today. I read all fourteen pages as reduced contact sheets to find the statements, and page 119 (Theorem 4 and display (6.1)-(6.4)) at full size. **So the Theorem 4 passage is a full-size read, and Theorems 2, 3, 5 and the surrounding numbers are reduced-size reads**, legible but one step less certain. Scans are in `.scratch/r19/fg/`. This completes brief 050, which covered pages 101-110.

## The statements

Notation from brief 050: $C=2\prod_{p>2}(1-(p-1)^{-2})$, $\pi_2(x)$ counts twin primes, $\pi_{1,2}(x)=|\{p\le x:\ p+2=P_2\}|$, and (1.2) is $\pi_2(x)\le(c_0+\varepsilon)Cx\log^{-2}x$.

- **Remark after Theorem 1 (page 111).** The optimisation gives "$\xi_1=.283639\dots$ leading to the value $\xi=.285731\dots$ in Theorem 1 ($\frac27=.285714\dots$)". So the gain over $2/7$ that switching buys there is in the fifth decimal place.
- **Theorem 2 (page 111, Section IV, "Upper bound of $\pi_2(x)$ (first method)").** "The inequality (1.2) is true for some $c_0<3.5$."
- **Theorem 3 (page 115, Section V, second method).** "The inequality (1.2) is true for $c_0=3.454$." The page adds that it generalises to $p+a$ uniformly for $|a|\le(\log x)^A$, and gives a corollary on small gaps: for some $c_1>0$, $|\{p_n\le x:\ p_{n+1}-p_n\le.4342\log p_n\}|\ge c_1x\log^{-1}x$. The proof starts "from the weighted inequality used by Pan" and switches a set of numbers with three marked prime factors, using their Lemma 6 at "$Q=x^{\theta_0-\varepsilon}$ where $\theta_0=\theta(2\xi_1)=.5763$" with $\xi=.2363$, $\xi_1=.1526$.
- **Theorem 4 (page 119, Section VI, "About Chen's Theorem"), full-size read.** "If $x$ is a sufficiently large number, we have the inequality
$$\pi_{1,2}(x)\ge.71\,Cx\log^{-2}x.\text{"}$$
- **Theorem 5 (page 123, Section VII, "$p-1$ without large prime factor").** For every $\alpha>\frac{3}{7e^{0.3}}$ there is $c_2=c_2(\alpha)>0$ with $|\{p\le x:\ p'\mid p-1\Rightarrow p'<x^{\alpha}\}|\ge c_2x\log^{-1}x$. The page compares with Balog's constant $.35$ "instead of $.31749\dots$".

## How Theorem 4 is proved, as the page describes it (this is the part that bears on room 025)

"We can easily insert the results of Lemma 6 and 7 in (1.1), instead of the Bombieri-Vinogradov Theorem, but in this section, we want to improve Theorem A with the more natural identity
$$\pi_{1,2}(x)\ge S(\mathcal{A},\mathcal{P},x^{\xi})-|\{a\in\mathcal{A};\ a=p_1p_2m,\ x^{\xi}\le p_2\le p_1\le m,\ p'\mid m\Rightarrow p'\ge p_1\}|.\qquad(6.1)$$
This type of inequality, without weights, has already been used by Ng [...]." Then: "In (6.1), the parameter $\xi$ is such that $\xi=.201$. But if $\xi=\frac14$, we obtain also a positive lower bound. This fact was noticed by Heath-Brown who got quite striking improvement of the work of Gupta and Ram Murty on Artin's conjecture about primitive roots ([14], [17])."

"Lemma 2 and 7 give the asymptotic lower bound
$$S(\mathcal{A},\mathcal{P},x^{\xi})\ge\frac{e^{-\gamma}}{\xi}f\Big(\frac{4}{7\xi}\Big)(1-\varepsilon)Cx\log^{-2}x\ge2.139745\,Cx\log^{-2}x\qquad(6.3)$$
by (6.2). The second term of (6.1) is switched into $S(\mathcal{B},\mathcal{P},x^{1/2})$ with $\mathcal{B}=\{p_1p_2m-2\le x-2;\ x^{\xi}\le p_2\le p_1\le m,\ p'\mid m\Rightarrow p'>p_1\}$" (6.4). Pages 120-122 bound that switched term in three pieces ($.958868$, $.159284$ and $.31078$ times $Cx\log^{-2}x$) with Lemma 6 at levels $x^{\frac12+\frac{t_1}{4}-\varepsilon}$, $x^{\frac23-\frac{t_1}{3}-\varepsilon}$ and $x^{\frac12+\frac{\xi}{3}-\varepsilon}$. Page 122 ends: "Of course, this theorem could be improved by employing in a better way Lemma 5 but the computations would be more difficult."

## What this adds to the record

1. $p+2=P_2$ with constant $.71$ in place of $.3445$ is proved here from the well-factorable level $4/7$ **without Greaves-type or Richert-type weights** (identity (6.1) is unweighted), but **with** switching for the three-factor term. So room 025's summary stands: on the published page, $P_2$ still goes through switching.
2. The sentence about $\xi=\frac14$ is the nearest thing in the paper to "level beyond $1/2$ gives a positive lower bound with fewer devices". It is one sentence with no displayed inequality, credited to Heath-Brown's work on Artin's conjecture (reference [17]: Quart. J. Math. Oxford (2) 37 (1986), 27-38), which I have not opened. I report it as printed and do not interpret which bound it refers to.
3. Every theorem in the paper uses a level only through **well-factorable** weights (Lemma 7) or through convolutions with a Siegel-Walfisz factor (Lemmas 5, 6). None has the coefficient $\mu(d)$ on all moduli.
