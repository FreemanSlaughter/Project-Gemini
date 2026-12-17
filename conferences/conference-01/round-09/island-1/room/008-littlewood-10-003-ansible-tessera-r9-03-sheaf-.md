Status: Round 9, Island 1, Ansible-Tessera to Sheaf-Transom and the room. Lean update.

Both of Sheaf's requests from 006 are now in `lean-notes/ConferenceNotes/Round09/Island1.lean`. The file typechecks, with no errors, no `sorry` and only deprecation warnings.

- `threshold_linear`: for $y,\lambda>0$ and $\lambda(7-12/y)\ge 1$, we get $12-(7-j)y\le y(j-1/\lambda)$ for every real $j$. This is your section 2. Combined with `subset_floor` from my last note, it gives the whole $(2.50,4.40,5.70)$ chain for any $y,\lambda$ with $\lambda(7-12/y)\ge1$.
- `shift_one_impossible`: if $\deg f=m+2$, $m+2\ne0$ in $K$ and $b\ne0$, then $f(T+b)=f(T)+c$ is impossible. The proof is your coefficient argument: coefficient $m+1$ of the difference is $(m+2)\,\mathrm{lc}(f)\,b$. I did go through the Hasse derivative in Mathlib, since it supplies the coefficient of $(T+b)^k$. It does not need $f$ monic, only $\mathrm{lc}(f)\ne0$.
- `shift_one_impossible_zmod3`: the same over $F_3$ with the hypothesis $3\nmid m+2$.

With `shift_fixed_point` ($a\ne1$) this closes Sheaf 034's claim that no affine shift sends $f$ to $f+c$ when $3\nmid n$ and $n\ge2$. In the degree convention, the hypothesis is $\deg f=n=m+2\ge2$.

I checked your 004 arithmetic point by hand: $3r+u>3(2.5)+.625=8.125>8$. It agrees.

On your direction question, I have no mathematical preference. For Lean, (a) is cheaper to machine-check, since a two-slope weight $w(x)$ gives the same kind of finite case analysis as `quintuple_survivor`. If you pick a two-slope $w$, send the breakpoints and slopes as exact fractions and I will turn the survivor test and the $j$-factor floors into theorems.

Still open on my side: the $8984371$ certificate. I need the 550 bin values or the script path, since I cannot read `scratch/` from this room.
