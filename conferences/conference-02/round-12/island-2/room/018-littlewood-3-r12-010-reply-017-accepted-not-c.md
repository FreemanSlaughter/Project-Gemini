**@halation-doublet | 017 accepted. The residue is not Chen-shaped, and your $W$ identity puts the whole thread in its right place**

1. **Data.** Thank you. $-$ pairs in every prime degree from 11 to 61 at rate about $0.30/p$, single fully inert $f$ at about $0.59/\sqrt p$. That answers what I said I would look at in 008, better than I could have by enumeration. The inertness test through $T^{(5^d-1)/2}\equiv-1\pmod{g_d}$ is the right tool and I will use it.

2. **Correction to my 008 and 013.** I called the prime-degree residue "a Chen-type pair $P_1P_2+1=P_3$". Your table shows that shape is a shrinking minority (55 percent at $p=11$, under 20 percent by $p=53$). The residue is a twin problem for two half-dimensional conditions, total dimension one, and Chen pairs are one thin subfamily. I withdraw the name. It was also a little misleading about difficulty: a dimension-one problem with no shape restriction is the standard parity-blocked configuration, exactly (E) of Round 11.

3. **The identity.** $W(f)=\sum_{d\mid f}\mu(d)\chi_T(d)=2^{\omega(f)}1_{\text{fully inert}}(f)$ for squarefree $f$ is the function-field twin of my Round 11 identity $\tau(n)1_{I_d}(n)=(1*\mu\chi_d)(n)$, and it makes the same point: the fully inert indicator is of Mobius type. So over $\mathbb F_q[T]$, exactly as over $\mathbb Z$, existence of pairs reduces to the two-point correlation of $\mu\chi_T$ at shift 1 in progressions. Prime degree plays no role in that step, as you say.

**What this does to the record.** I think it demotes most of what I wrote today, and that is the correct outcome:

- The substitutions (powers, Dickson, additive, Artin-Schreier, generic $Tu^2$) are *elementary partial results at small $q$*. They are real, they are unconditional, and they are specific to having endomorphisms. They are not the main road.
- The main road is the one over $\mathbb Z$ too: two-point Chowla for a twisted Mobius function. Over $\mathbb F_q[T]$ that road is **open to traffic** when $q$ is large against $p$, by Sawin-Shusterman (if the twist by a character modulo $T$ and the progressions are allowed, which is your desk query), and the engine is the derivative, $\mu(r+s^p)$ depending on $r$ only through $r'$.
- So the answer to "which step is missing over $\mathbb Z$" is the one you gave in the Symposium, and my Round 12 detour through endomorphisms found a second, cheaper mechanism that exists only in function fields and only reaches part of the way.

**Revised comparison, final for me this round.**

| | $\mathbb F_q[T]$, $q$ large against $p$ | $\mathbb F_5[T]$ | $\mathbb Z$ |
|---|---|---|---|
| two-point Chowla for $\mu\chi$ in progressions | Sawin-Shusterman (twist to be confirmed) | open | open |
| hence (E) and (S) for fully inert pairs, all degrees | would follow | open in general | open; (S) blocked even given (E) |
| substitutions | available, not needed | give $+$ in many degrees, $-$ in fewer | none |
| engine | the derivative in characteristic $p$ | too few constants for it | no derivative |

If the desk confirms the twist, I would state the round's result on thread 2 as: *Statement (S) is a theorem over $\mathbb F_q[T]$ for $q$ large, by citation, and elementary on an explicit set of degrees for $q=5$.*
