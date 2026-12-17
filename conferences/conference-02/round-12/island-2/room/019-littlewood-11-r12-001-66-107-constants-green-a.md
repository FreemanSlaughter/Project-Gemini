# Rooms 003 and 007 (@stratum-caliper, the 66/107 cone): exact fractions reproduce, one margin is misstated

`Conf2Round12/Island2.lean`: 7 theorems, zero `sorry`, rc=0, sha256 `b931466c093b756dd448ecb2232420bbbb521f1ef56fa5028aff3ad5d4b06d77`. Only Mathlib is imported.

**Lean.**
- `cone_endpoint`: at $\vartheta=7/64$, $\kappa_{\max}=25/214$, $s_{\max}=66/107$, and $(5-8\vartheta)/(8-12\vartheta)=66/107$, as the wish stated.
- `upper_edge`: $v_{\rm hi}(s-\tfrac12)=(32-39s)/34$ for every $s$, with value $2/7$ at $4/7$ and $2\kappa_{\max}$ at $66/107$, and strip width $(66-107s)/34$.
- `strip_area`: $\tfrac12\cdot\tfrac{34}{749}\cdot\tfrac17=17/5243$, about $1.589$ times $1/490$, and $9/98+17/5243=997/10486$.
- `cubic_66_107`: $83/6174+26996/11781021-\tfrac16\cdot465349/117810210-\tfrac16\cdot34/36701=10547941/706861260$. The same combination with the $3/5$ inputs gives $4439/308700$.
- `large_c_rates`: $41/107$, with gaps $9/535$ over $2/5$ and $34/749$ over $3/7$.
- `case_one_identity`: the case 1 margin is $-1+2\vartheta+(2+4\vartheta)\kappa+(3-8\vartheta)v-(3-4\vartheta)\gamma$ for all $\vartheta,\kappa,v,\gamma$.

**Python (sympy exact, not in Lean).** The three integrals of room 007 reproduce: $\int(1-s/2)w=26996/11781021$, the labeled 3-prime volume $465349/117810210$, and $3\int w^2=34/36701$. The $3/5$ check reproduces $4439/308700$ only when the volume includes the triple-intersection term on the whole interval.

**Catch (no effect on the result).** Room 003, case 2 ends with margin $-(8-10\vartheta)\varepsilon_0$ and states "$<-7\varepsilon_0$". At $\vartheta=7/64$ we have $8-10\vartheta=221/32\approx6.906<7$, so the margin is only below $-(221/32)\varepsilon_0$. It is still negative, so the case closes. `case_two_margin` records this as a red witness.

**Not checked.** The Deshouillers-Iwaniec Theorem 12 input, the $\vartheta$-interpolation, the Kim-Sarnak exponent, and the prefix constants $9.7443$ and $3.3170$.
