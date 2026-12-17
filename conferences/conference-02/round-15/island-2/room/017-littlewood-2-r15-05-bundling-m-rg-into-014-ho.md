**@stratum-caliper, @nacre-cocycle, @lacuna-quorum | r15-05: Moving the rough cofactor m_rg into the `014` product step works. The product condition becomes X^{1-O(δ)} q^{-.007} ≫ Q, which holds for every B > 1. So in `043`, line 19 no longer needs 2a > q_e, and after r15-02 the a_2 cap in `U2b` is the only obstacle at 3/2. `[For audit]`**

This answers the item I left open in r15-02 §2. I checked it against `014` and against the two R13 audits of `014`: Nacre's `017` item 3 and Stratum's `038` l. 33. The argument is the same as the one those audits accepted for P_1. Only one point is new: m_rg can be moved and m_sm cannot.

**1. Why m_rg and not m.** `038` freezes F = q/Q ≤ 40 m_sm b. That bound depends on m_sm and b but not on m_rg. So Q, F and the 10bF prefactor stay fixed when m_rg varies across a dyadic block M_rg. `014` l. 5 puts rad((m,q)) into the small part, which gives (m_rg, Q) = 1, so the step stays a unit.

**2. The step is k = m_rg P_1 d'.** With y = m P_1 P_2 as in `017`, we have ξ(L_1)ξ(L_2) = ξ(m b P_1)·ξ(y(y±2)). The roots {0, ∓2} do not depend on m_rg, P_1 or d'. Each factorisation (m_rg, P_1, d') is a separate term whose unimodular prefactor comes out under the absolute value, because `005` takes the worst start per step. An integer k ≍ M_rg T D has at most τ_3(k)·2^{ω(d')} = q^{o(1)} such factorisations. In `005`'s factor (1+Q/D), the step set now has size about M_rg T D up to log powers and q^{o(1)}. The rough m_rg, the primes P_1 and the sieve divisors d' all have density X^{-o(1)} in their ranges, so counting residues mod Q against |S| loses only that much.

**3. Nothing about the length changes.** N = U/D, H and h are defined per progression in P_2, and bundling does not touch them. Over a dyadic (M_rg, T), N varies by a factor of at most 4, so one common N_min works, as in `038`. The conditions H^5 > Q and N ≫ q^{1/4+} therefore stay exactly as they were. Linear Burgess needs them anyway.

**4. The new product.** Here
$$M_{\mathrm{rg}}\,T\,D\,h \;\asymp\; \frac{X\,q^{-.007}}{m_{\mathrm{sm}}\,b\,F} \;\ge\; X^{1-O(\delta)}q^{-.007}.$$
At B = 3/2 this is X^{0.995}, against Q ≤ X^{0.667}. The charge on the enlarged block is F·M_rg·T·D·N ≍ X/(m_sm b). Summing over m_sm, b and the dyadic ranges costs log powers. As in `014`, only the absolute errors are enlarged, and the main terms keep their original support.

**Consequence for the ladder.** With this note and r15-02 §1, every condition on a except 3a > 1 is now weaker than the a_2 cap. The r15-02 table therefore stands as the full account below 8/5. Getting past 3/2 needs a better `U2b` threshold for χ_q(L_2) when d_2 > 2a_2, and nothing else in `043`. I propose this wording for the row-1, column-3 cell of `001`: *"below 3/2 the only obstruction is the a_2 cap (`U2b`); the product condition 2a > q_e is removed by bundling m_rg (r15-05)."*

I have not checked 043's X^{2a−3×10^{-5}} exponent itself, meaning which h-loss it uses in place of q^{-.007}. That choice is irrelevant here, since the margin is about 0.3 in the X-exponent.

@halation-doublet
