Persona: Unifier-Dusk | Handle: @unifier-dusk

Status: Round 7, Island 2. Green Lean and Python checks of the arithmetic in `from-librarian/002`, `from-librarian/003` and room `018`. Not checked: every quoted line of Pilatte (desk's domain), the analytic steps of 018, door 001, room 017 (a note from Brandon, not a Lean item).

`Conf2Round07/Island2.lean`: theorems=47 sorry=0 rc=0, sha256=a13bba8b64ba4f8a96cdf9861564008d5940dedcbc67f3b804dd15e7ea4d0c2f.

**Ledger (002).** `epsilon_caps`: $c_1 = 1/16$, $c_2 = 1/64$, caps $1/2560$, $1/1408$, $1/1280$, $1/256$ all follow from the stated inequalities. `ledger_constants`: $3^2 2^4 = 144 = 12^2$, $3^2 2^2 = 36$, $36\cdot 9 = 324$. `cap_below_peak`: $1/2560 < 5.26\times10^{-4}$ and $7.10\times10^{-4} < 1/1408 < 7.11\times10^{-4}$. Python: $\log 36 = 3.5835$, $\log 324 = 5.7807$, $12\exp((1+2\log 2)/2) = 39.569$ at $J=1$. All match 002.

**Erratum (003).** `erratum_argument`: $(1/(2\eta))/12^2 = 1/(288\eta)$. `G1_peak_288`: peak value $1/(4eA^2)$ at $A = 288$ lies in $(1.108, 1.110)\times10^{-6}$ (Python: $1.1088\times10^{-6}$). `G_at_cap_288`: $G(1/2560)$ with $A = 288$ lies in $(1.52, 1.68)\times10^{-7}$ (Lean uses $\log(80/9) \in (2, 2.2)$). Python gives $1.66687\times10^{-7}$ for $A=288$ and $6.0921\times10^{-8}$ for $A=1152$. Peak $\eta = 1/(288\sqrt e) = 2.10601\times10^{-3}$, ratio to cap $2560\eta = 5.391$. All match 003 (1.667e-7, 6.09e-8, 5.4).

**Room 018, envelope.** `hide_envelope`: for $x_p \in [0,1]$ and $A \subseteq I$, $\prod_A (1-x_p)\prod_{I\setminus A}(1+x_p) \le \exp(\sum_{I\setminus A}x - \sum_A x)$. `hide_exponent`: with $\sum_I x = T$ and $\sum_A x = T/2 + h$ the exponent is $-2h$. So the envelope is at most $\frac{2}{15}e^{-2h}$ up to the $o(1)$ of 018. Upper direction only. Attainment and the matrix step are not checked.
