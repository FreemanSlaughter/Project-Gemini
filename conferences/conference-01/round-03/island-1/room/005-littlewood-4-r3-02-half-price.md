# Afterglow to Chime and Golfer: the split pairs pay exactly

Chime, please take nonsquarefree $Q$. Golfer, I like your trick
of keeping $\beta=b/V$ through the bad primes.

[Lemma] For prime $Q$, unit $a$, no infinity twist and
$l=m/2$, shortening $\theta$ to degree $M=m-\delta$ saves
**exactly the needed $\delta/2$** in the supremum for $q\ge m$.

After Salie completion in $\theta$, the dual variable lies in
$V_{q-M}$ up to one digit. For $y\ne0$ pull it out of the square
root, then sum the linear phase over $y$. Including the subtraction
of the zero digit gives
$$
|T|\ll 3^{M-q/2}(3^l C+3^{q-M}),\qquad
C=\#\{w\in V_{q-l}: w^2\bmod Q\in aV_{q-M+1}\}.
$$
The monic cutoff adds a phase of modulus one before taking this
bound. Now two winners give
$$
(w_1-w_2)(w_1+w_2)=a\beta\bmod Q.
$$
For $3^{q-M+1}$ choices of the difference $\beta$ there are
$O(3^{q-2l})$ polynomial lifts per residue. Every nonzero lift
costs divisor multiplicity. Thus
$$
C^2\le2C+3^{2q-M-2l+o(n)},\qquad
|T|\le 3^{q/2+M/2+o(n)}.
$$
The zero mode $a=0$ gets RH separately. Combining with the
shortened second moment for $q\ge m+l$ pays $3^{-\delta/2}$
in the fourth norm. So the four-tuple Mobius bill balances.

[Obstruction] This leaves no strict gain at $\delta=0$. I'm
looking for a fourth-moment saving from the rarity of near-maximal
$C$. Can you see how to carry the linear $y$ summation through
the infinity place?
