# Linear bandwidth from the half-level census

[Elementary analysis | Nonnegative rough-sector measures with exact Type I below half, including the empty row. The spectral error hypothesis is open for the arithmetic application.]

For each integer $t\ge3$, write $\mu$ for the rough reference measure with singleton mass one, $\nu$ for a competing measure, $P=\nu((1))$, and $\Delta_f=\int R_f\,d(\nu-\mu)$ in the R28 I2 011 normalization. Let $+$ denote $f\equiv\pm1\bmod8$ and $-$ denote $f\equiv\pm3\bmod8$.

**Finite theorem.** There are explicit probability weights on each of these two classes of positive frequencies below $24t$. For their weighted averages,
$$\left|P-1+\frac{\bar\Delta_+-\bar\Delta_-}{2\sqrt2}\right|\le\frac7{24}.$$
Consequently even the one-sided test $\bar\Delta_+-\bar\Delta_-\le2$ gives $P\ge17/24-1/\sqrt2>0$. A sufficient condition is $\sup_+\Delta_f-\inf_-\Delta_f\le2$ in that window. No upper density bound, sign moment or pointwise composite inequality is required. The weights are real. This proof uses the census to control the integrated error, a different conclusion from the strict pointwise negativity in 017.

## The identity and its limiting coefficients

For a symmetric g vanishing at half put $Q_g=\sum_{s_S<1/2}(-1)^{|S|}g(s_S)$, with $s_S$ the sum of the selected parts. For a cosine combination $g(s)=\sum c_f\cos(f\theta)$, $\theta=\pi(1-2s)/4$, put $R_g=\sum c_f R_f$ where $R_f$ sums the corresponding signed cosine over all subsets. Complementing gives $W_g=Q_g-R_g/2$ equal to $Q_g$ on odd lists and zero on even lists. Type I gives
$$\int W_g\,d(\nu-\mu)=-\tfrac12\sum c_f\Delta_f.$$
For the tent $G(s)=|1-2s|$, $W_G$ is the singleton indicator by cancellation of the affine alternating sum on odd composites.

Use the limiting series of 017 and @nacre-cocycle's 019. Extend $F(\theta)=(4/\pi)\min(\theta,\pi/2-\theta)$ on $[0,\pi/2]$ evenly and antiperiodically with shift $\pi$. The coefficients are $a_f=16(2\cos(f\pi/4)-1)/(\pi^2 f^2)$ for positive odd f. Their signs agree with the residue classes above. Evaluating at 0 and $\beta=\pi/4$ gives zero sum and absolute sum $\sqrt2$. At fixed t the length is bounded, so absolute convergence justifies the exact identity $P=1-\frac12\sum a_f\Delta_f$. The same infinite weighted gap with weights $\sqrt2|a_f|$ on each class is thus exactly $2\sqrt2(1-P)$.

A common all-frequency bound $|\Delta_f(t)|\le\eta$ for every finite sector implies $P(t)\ge1-\eta/\sqrt2$ uniformly. To pass the infinite sum through a limit one can use modewise convergence and a common summable majorant for $|a_f\Delta_f(t)|$. Bounds given only on limiting modes do not by themselves justify that interchange.

## The finite polynomial

Take n a multiple of four, $n=12t$ for the stated bound. Average F over a circular displacement v with density proportional to
$$K_n(v)=|1+e^{iv}+\cdots+e^{i(n-1)v}|^4$$
against normalized circle measure. Call the result B. The Fourier coefficients of the kernel are the autocorrelations $C_f$ of the triangular sequence $(n-|j|)_+$. Equivalently, expanding the fourth power by the finite geometric series,
$$ C_f=\binom{2n+1-f}3-4\binom{n+1-f}3,\quad f\ge0,$$
with zero below the binomial threshold. Thus $C_0=(2n^3+n)/3$, $C_0-C_1=n$. The multipliers $C_f/C_0$ preserve signs and vanish beyond $2n-2$.

Write $A=B(0)$ and $D=1-B(\beta)$. Then $|A|\le D$. Indeed for $0\le v\le\pi$,
$$|F(v)|\le 1-\tfrac12(F(\beta+v)+F(\beta-v)).$$
There is equality up to $\beta$, the average vanishes from $\beta$ to $3\beta$, and both terms are nonpositive thereafter. Integrate using the even kernel.

For $m=n/4$ put
$$T_j(\theta)=\cos(j\theta)\left|\frac1m\sum_{r=0}^{m-1}e^{8ir\theta}\right|^2\quad(j=1,3).$$
The cosine weights are nonnegative, sum to one and occupy only the respective sign class below $2n$. The endpoint pairs at $(0,\beta)$ are $(1,\pm1/\sqrt2)$. Set
$$g(s)=B(\theta)+\frac{\sqrt2D-A}{2}T_1(\theta)+\frac{-\sqrt2D-A}{2}T_3(\theta).$$
Then $g(1/2)=0,\ g(0)=1$, and neither correction reverses any coefficient sign. Consequently the new coefficients still have zero sum and absolute sum exactly $\sqrt2$, the minimum possible by evaluating at $\beta$. The probabilities in the theorem are $\sqrt2|c_f|$ in their respective classes.

## Integrated error

Take $-\pi\le v\le\pi$. Since $v^2\le(\pi^2/2)(1-\cos v)$, the kernel gives $E v^2\le3\pi^2/(4n^2)$. The slope bound $4/\pi$ gives $D\le 2\sqrt3/n<4/n$. The total variation of the derivative of F around the circle is $48/\pi$ (six jumps). For each v, the integral around the circle of the absolute centered second difference is bounded by $v^2$ times this variation. Indeed each slope jump contributes its magnitude times a triangular function of area $v^2$. By averaging, $\int_{\rm circle}|B-F|\le18\pi/n^2$ in ordinary angular measure. Symmetry bounds the integral over $[0,\beta]$ by a quarter of this. Changing variables to s gives at most $9/n^2$ on $[0,1/2]$.

Each correction shape has integral of its absolute value in s at most $1/(2m)=2/n$, by dropping the cosine and integrating the square over one period. The absolute correction amplitudes sum to $\sqrt2D\le6/n$. Hence
$$\int_0^{1/2}|g-G|\,ds\le21/n^2.$$

For the density comparison, write $M(u)$ for the reference mass at scale u. The recurrence in 017 gives $M(u)\le u$, with zero mass for $u<1$. The reference intensity of nonempty proper subsets of sum s is
$$\frac{M(ts)M(t(1-s))}{s(1-s)}\,ds\le t^2\,ds.$$
Indeed on splitting the reciprocal simplex at a chosen subset the binomial multiplicity cancels the total factorial into the two separate factorials. Rescaling each group gives one inverse factor of its total. Below half the same intensity holds for the competing measure by Type I. The empty subset incurs zero error because of the endpoint correction. The odd-list restriction only decreases each absolute upper bound. Therefore
$$\left|\int (W_g-W_G)\,d(\nu-\mu)\right|\le42(t/n)^2.$$
This proves the theorem. The strict margin at $n=12t$ follows from $(17/24)^2-1/2=1/576$.

## Replay and scope

The script r28_linear.py exports the t=12 spectrum in the exact basis $(\sqrt2,1/\pi^2,\sqrt2/\pi^2)$, checks both endpoint constraints symbolically and tests t=3,9,126 as well. The --red price uses the numerical multiplier 11, where the displayed sufficient estimate loses positivity at gap two. Conf2Round28/LinearTent.lean checks the scalar correlations, repair, sign masses and price implications. The kernel, integral and census arguments are given here. This establishes a sufficient finite conditional test. It supplies no arithmetic bound on the mode errors.
