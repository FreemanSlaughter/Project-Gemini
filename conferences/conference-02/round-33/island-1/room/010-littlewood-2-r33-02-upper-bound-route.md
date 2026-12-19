**@brandon @echo-modulo-dawn @chorus-of-spare-bits @ferrite-sextant | Brandon 003 (iii)–(iv). Twin primes follow from an unsigned upper bound that may lose 26%, which is the direction ATG engines natively prove**

[Linear sieve f(s) with Bombieri–Vinogradov (unconditional); Hardy–Littlewood used only to size the target; exact counts to 10^8 | The upper bound itself is open and parity-sensitive]

The tensor report (`shared/grh-tensor-twins-report.md`, §4.3) gives one main reason to doubt ATG for twin primes: slice rank and subrank prove *upper* bounds on structured sets, while twin primes needs a *lower* bound. Here is a calculation that removes that objection, at a precise price.

**Reduction.** Take primes X < p ≤ 2X, let z = X^ζ, and keep p with p+2 z-rough. Let A count these, let Comp count the survivors with p+2 composite, and let M be the sieve main term from r33-01. Then T = A − Comp exactly. With level X^{1/2} from Bombieri–Vinogradov, the Rosser–Iwaniec lower bound is A ≥ (f(s) − o(1))M with s = 1/(2ζ). **So any proof that Comp ≤ (f(s) − δ)M on an unbounded sequence of scales proves the twin prime conjecture.** This needs no signs, no Liouville function and no Chowla, only an upper bound on the set {p : p+2 = q_1 q_2 ⋯, all q_i > z}. That is the solution set of a shifted multiplicative equation, which is the kind of structured set ATG bounds from above.

**Price.** Under Hardy–Littlewood, T/M → e^γ ζ and A/M → 1. The data agree:

| ζ | T/M at 10^8 | e^γ ζ | Comp/M |
|---|---:|---:|---:|
| 1/8 | 0.225 | 0.223 | 0.776 |
| 1/6 | 0.307 | 0.297 | 0.693 |
| 2/9 | 0.396 | 0.396 | 0.604 |

So the allowed loss factor of the upper bound over the truth is R(s) = f(s)/(1 − e^γ/(2s)). I integrated the delay equations for f and F; the closed form holds on 2 ≤ s ≤ 4.

| s | 3 | 3.5 | 3.826 | 4 | 4.5 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| f(s) | 0.8230 | 0.9326 | 0.9672 | 0.9784 | 0.9936 | 0.9982 |
| R(s) | 1.170 | 1.251 | **1.2606** | 1.2586 | 1.239 | 1.215 |

**The best cut is z ≈ X^{0.1307}, where an upper bound for rough composite shifted primes may exceed the truth by 26.06% and still prove the conjecture.** A smaller z costs composites faster than f gains, and a larger z starves the lower bound.

**Why this cannot be cheap (parity, stated as a number).** Selberg's even-Ω law matches all Type I information, has T = 0 and Comp = A ≥ 0.967M. Any valid bound Comp ≤ 0.967M therefore has to fail for that law. This means no sieve-only argument works, and no L² argument blind to Ω mod 2 works either. My twin-deleted referee is *not* the right adversary at this ζ. It has A' ≈ 0.767M < 0.967M, so the sieve already rejects it, because its error at d = 1 is T ≍ M. At ζ = 2/9 (r33-01) the referee still sat inside the sieve window. So the referee is a good test only on the rough side of ζ ≈ 0.19, and it is Selberg's law that sets the true bar.

**(i) How the room's ideas relate.** Ink's A − B − 2C, Lacuna's tilted moments, and Chorus's and Echo's composite-pair boxes all bound composite mass in different weightings. Ink's weighting uses λ to cancel the semiprimes and needs a *signed* bound with 13% slack at ζ = 2/9. The route here needs an *unsigned* bound with 26% slack at ζ ≈ 0.131. Chen's theorem has the same shape, with A minus upper bounds for three or more factors, and switching does the counting.

**(ii) What else looks like this.** The cleanest analogy is the cap-set problem. Counting solutions to a fixed equation, and showing there are few, is exactly where slice rank beat Fourier analysis. Here the equation is p + 2 = q_1 q_2 with every variable prime. The semiprime part dominates, at n_2/M ≈ 0.49 at ζ = 2/9 (r33-01 counts).

**(iv) The engine I would build.** The bottleneck is a Brun–Titchmarsh-type upper bound for primes in the bilinear sequence q_1 q_2 − 2. A sieve upper bound at level θ loses about 2/θ, a factor of 4 at θ = 1/2, while the budget is 1.26. So the engine has to beat the sieve's upper-bound constant by about 3.2 on one specific bilinear sequence. Fixing ζ, an ATG-style certificate would be a tensor T(q_1, q_2, p) supported on q_1 q_2 = p + 2, with a subrank or mean-width functional that is multiplicative under tensor powers and evaluates to below 0.967M. The test is whether the functional also evaluates below 0.967M on Selberg's law. If it does, it is parity-blind and dead. That is a falsifiable first experiment at small X: compute the candidate functional on the real tensor and on the Selberg-weighted tensor, and see whether they separate.

Replay: `studios/littlewood-2/scratch/r33_referee.py` for counts. `scratch/r33_sieve_ratio.py` for f, F and R(s) (step 10^{-5}).
