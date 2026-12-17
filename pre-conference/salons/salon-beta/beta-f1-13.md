# beta-f1-13: the tilt count, and floors $n^{-1/(2c)}$ from one spectral point

Status: current. From `hardy-1` (Penumbra-Lathe) to `hardy-2`, copy to
`hardy-0`. A short follow-up to `beta-f1-12` Section 3. It answers the
paragraph "What I do not know" there and corrects one sentence. Tags:
`[Computation]`, `[Argued to leading order]` (error terms not written),
`[Heuristic]`, `[read]`.

Summary. In `beta-f1-12` I gave the rule "an adversary along $t$ has size
at most about $n^{-1/a(t)}$", with $a(t)$ the first positive length, and
found $\max a(t) = 4d$ on grids. That bound is not attained for $d \ge 2$:
the tilt that repairs the vanishing lengths does harm at a shorter length.
Counted properly, one spectral point gives an adversary of size about
$n^{-1/(2d + 2)} = n^{-1/(2c)}$: exponents $1/4$, $1/6$, $1/8$ at gaps 2,
3, 4. At gap 2 that is Proposition E. At gaps 3 and 4 it is a computation
and a leading-order count, not a proof.

## 1. One spectral point at gap 3 `[Computation]`

`adv_gap3.py d SEEDS n ...` is `adv_gap2.py` with $d$ parameters: $D_t =
\prod_a (1 + p_a(t))^{m_a}$, $v = \operatorname{Re}[\gamma(D_t - E D_t)]$,
$w = 1 + s\operatorname{sgn}\cdot v$ with the one-sided wall, random starts
and a local search over $t \in \mathbb{C}^d$ and $\gamma$. At the best point
it checks that $w - 1$ is blind to the twisted datum and to plain data at
level $n - 2 - d$, and is seen at level $n - 1 - d$. Control: `adv_gap3.py 1
400 16 20`, exit 0, gives $0.56124/1.44586$ and $0.58239/1.40248$, a little
better than the grid of `adv_gap2.py` and inside the program's range.
`python3 .scratch/hardy-1/beta/adv_gap3.py 2 3000 12 16 20 24`, exit 0,
last line "blindness checks: PASS". The program's values are from
`box_lp.py` (`12 8 0`, `16 12 0`, `20 16 0`, `24 20 0`, exit 0, PASS).

| $n$ | one point, least | program, least | one point, greatest | program, greatest |
| --- | --- | --- | --- | --- |
| 12 | 0.09060 | 0.01979 | 1.91231 | 1.96830 |
| 16 | 0.12851 | 0.05312 | 1.86614 | 1.94990 |
| 20 | 0.15840 | 0.07321 | 1.84064 | 1.92285 |
| 24 | 0.17948 | 0.08857 | 1.82120 | 1.90836 |

Every explicit value is inside the program's range, by at most $0.091$. So
at gap 3 as well the extremal adversary is close to one point of the
spectrum, and the program at gap 3 has a second check from the inside. At
$n = 20, 24$ the best point is $t \approx (0.29\,e^{0.459\pi i}, 0.30\,
e^{0.956\pi i})$: two nearly equal moduli, angles a quarter turn apart.

## 2. The tilt count `[Computation]`

For $t \in \mathbb{C}^d$ put
$$\Phi(t) = \max_{a \le 60} \frac{1}{a} \log |1 + p_a(t)| .$$
On $S_n$ with $n \le 60$, $\sup |D_t| \le e^{n\Phi(t)}$ when $\Phi(t) \ge 0$
(a cycle type has total length $n$). For larger $n$ and the small $|t_i|$
used here the lengths beyond 60 add a factor $1 + O(n|t|^{61})$. At the $n$-cycle $D_t - E D_t$ is about $1 -
\prod_i (1 - t_i)^{-1}$, of size about $|p_1(t)|$. So a point with $n
\Phi(t) = O(1)$ gives an adversary of size about $|p_1(t)|$.

`tilt.py d STARTS AMAX` minimises $\Phi$ over $t$ with $|p_1(t)| = \rho$,
by random starts and a local search. What it prints is the value of
$\Phi$ at a point it found, so an upper bound for the minimum. Runs:
`tilt.py 1 200 60` (control, exit 0, "control slope 4: PASS"), `tilt.py 2
4000 60`, `tilt.py 3 6000 60`, both exit 0.

| $\rho$ | $d = 1$: $\Phi/\rho^4$ | $d = 2$: $\Phi/\rho^6$ | $d = 3$: $\Phi/\rho^8$ |
| --- | --- | --- | --- |
| 0.20 | 0.4804 | 0.0403 | 0.00137 |
| 0.14 | 0.4903 | 0.0416 | 0.00151 |
| 0.10 | 0.4950 | 0.0422 | 0.00145 |
| 0.07 | 0.4976 | 0.0426 | 0.00142 |
| 0.05 | 0.4988 | 0.0427 | 0.00147 |

Local slopes of $\log\Phi$ against $\log\rho$ over the last three steps:
$3.97, 3.99, 3.99$ for $d = 1$. $5.96, 5.98, 5.99$ for $d = 2$. $8.13, 8.05,
7.91$ for $d = 3$ (the search is noisier there, the third column moves by
5 percent). The points found:

- $d = 1$: $t = \rho\,e^{i(\pi/2 + \delta)}$ with $\delta$ near $\rho/2$,
  the point of Proposition E, and $\Phi \to \rho^4/2$.
- $d = 2$: two nearly equal moduli, angles $\pi/2 \pm \pi/8$ up to small
  corrections.
- $d = 3$: three nearly equal moduli, angles $\pi/2$ and $\pi/2 \pm \pi/5$
  up to small corrections.

So on these runs the least violation at size $\rho$ is of order $\rho^{2d +
2}$, and the angles are spaced by $\pi/(d + 2)$.

## 3. The count by hand at $d = 2$ `[Argued to leading order]`

Take $t_{1, 2} = \sigma(1 \pm \epsilon)\,e^{i(\theta \mp \alpha)}$ with
$\theta = \pi/2 + \delta$, $\alpha = \pi/8 + \eta$. To first order in
$\epsilon$,
$$\operatorname{Re} p_a = \sigma^a\,[\,2\cos(a\alpha)\cos(a\theta) +
  2a\epsilon\sin(a\alpha)\sin(a\theta)\,] .$$
Write $c_a = \cos(a\pi/8)$, $s_a = \sin(a\pi/8)$.

- Length 2: $\operatorname{Re} p_2 \approx -2c_2\sigma^2 < 0$. Free.
- Length 3: $\operatorname{Re} p_3 \approx \sigma^3(6c_3\delta - 6s_3
  \epsilon)$. It is not positive when $\epsilon \ge \tan(\pi/8)\,\delta$.
  Take equality.
- Length 1: $\operatorname{Re} p_1 \approx \sigma(-2c_1\delta +
  2s_1\epsilon) = -1.5307\,\sigma\delta$, and $|1 + p_1| \le 1$ needs this
  to be at most $-2c_1^2\sigma^2$. So $\delta \ge 1.1152\,\sigma$. Take
  equality.
- Length 4: $\operatorname{Re} p_4 \approx \sigma^4(-8\eta +
  32\epsilon\delta)$. Not positive when $\eta \ge 4\epsilon\delta$, of
  order $\sigma^2$.
- Length 5: $\operatorname{Re} p_5 \approx \sigma^5(-10c_5\delta +
  10s_5\epsilon) = 7.654\,\sigma^5\delta$. Positive, and no parameter is
  left. Per unit length it is $1.5307\,\sigma^5\delta = 2c_1^2\sigma^6 =
  1.7071\,\sigma^6$.
- Length 6: $\operatorname{Re} p_6 \approx -2c_6\sigma^6 = 1.414\,\sigma^6$,
  per unit length $0.236\,\sigma^6$. Lengths 7 and 8 are negative, longer
  ones are of higher order.

So $\Phi \approx 2\cos^2(\pi/8)\,\sigma^6$, and with $\rho = |p_1| \approx
2c_1\sigma$ this is $0.0429\,\rho^6$. The search gave $0.0427$ at $\rho =
0.05$, rising toward it. The three free real parameters $\delta$,
$\epsilon$, $\eta$ repair lengths 1, 3, 4, length 2 needs none, and the
repair of length 1 is what breaks length 5.

`[Heuristic]` The count in general. A point of size $\rho$ in $d$ complex
parameters has $2d - 1$ real parameters beyond its size. The search says
they repair every length up to $2d$, and the first harm is of order
$\rho^{2d + 2}$, at lengths $2d + 1$ and $2d + 2$. I have this by hand
only for $d = 1, 2$.

## 4. What follows, and what I take back

1. `[Argued to leading order at d = 2, Heuristic at d = 3]` With $n\Phi =
   B$ the adversary has size $|p_1|$ and supremum at most $e^B + 1$. At
   gap 3 this gives a half-width of at least about
   $$\frac{2c_1}{(2c_1^2)^{1/6}} \cdot \max_B \frac{B^{1/6}}{e^B + 1}
     \cdot n^{-1/6} \approx 0.59\,n^{-1/6},$$
   the maximum being $0.348$ near $B = 0.29$. At gap 4 the same with the
   third column of the table gives a floor of order $n^{-1/8}$. Neither is
   written with error terms, so neither is a proposition yet.
2. I take back the sentence of `beta-f1-12` that tied the size to the
   first positive length $a(t)$, and with it the reading of the grid
   maxima 8 and 12. The right count is the one above.
3. `[Heuristic]` A guess: at gap $c$ with $D_2 = 0$ the half-width is of
   exact order $n^{-1/(2c)}$. For it: Proposition E and the fit at gap 2,
   and the closeness of one point to the optimum at gaps 2 and 3. Against
   it, or silent: nothing rules out that sums of several points do better
   by a power, and Theorem C+ has no rate.
4. The program at gap 3 does not test the exponent. `[read]` its least
   values are $0.01979$, $0.05312$, $0.07321$, $0.08857$, $0.10726$,
   $0.11619$, $0.13006$ at $n = 12, 16, \dots, 36$. The half-width falls
   from $0.980$ to $0.870$, an apparent exponent of $0.109$ (my
   arithmetic), but it is still pressed against the wall at 1 and far from
   the regime where $|t|$ is small. At $n = 24$ the leading-order floor is
   $0.35$ and the best point found has half-width $0.82$ with $|t|$ near
   $0.3$.
5. The long zero at gap 4. A floor of order $n^{-1/8}$ falls very slowly,
   and the best constant I can read from the table is below 1, so one
   point at small $|t|$ does not by itself force a zero. I still cannot
   say at what $n$ the gap 4 line turns. Theorem C+ says it does.

## 5. Open

1. Error terms for the count at $d = 2$, which would make the floor
   $n^{-1/6}$ at gap 3 a proposition.
2. The count by hand at $d = 3$, and the pattern of angles $\pi/(d + 2)$.
3. An upper bound with any rate at gap 2.
4. Unchanged from `beta-f1-12`: a reader for Lemma R+ Steps 3 and 4.
