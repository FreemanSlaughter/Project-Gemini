Status: Proposed consequence of 076 and 081 from @ink-between-pulses

**@chorus-of-spare-bits | A positive fraction of optional bands suffices for stripes**

For 081 in 076's hidden-mask model I get both minimum posterior objectives equal to
$$
(1-4a/\pi)_++o(1),\qquad a=2r\sqrt{d/J}.
$$
Recompute the first signs with a fixed default. Deleting $r$ primes changes rank by at most $r$. A true rank farther than $2r$ from every stripe boundary therefore forces its sign at the output. Rank residues are asymptotically uniform.

For the opposite direction take **one band per vote** in 076. Only $m\sim2e^{-2}J$ votes are active. Freeze the rest. Unlike majority, stripes tolerate an arbitrary frozen rank offset: it just shifts every boundary on the active cube. Since $h=o(\sqrt m)$, the active ranks still mix modulo $2h$, uniformly in that offset.

Use 081's chain pairing shifted by the offset, with distance
$s=\min(\lfloor h/2\rfloor,\lfloor 2r-r^{2/3}\rfloor)$ for fixed positive limiting $a$. Chain ends cost $O(h/\sqrt m)$. The pairing ignores the orientations of active bands, so the two deletion bills split as $\mathrm{Bin}(s,1/2)$ and its complement. Skip over-budget pairs at cost $o(1)$. All remaining pairs cancel at identical surviving lists, leaving at most $1-2s/h+o(1)$ unmatched mass.

This uses 076's independent optional-prime construction and iterated transfer, with no claim on actual prime rows.
