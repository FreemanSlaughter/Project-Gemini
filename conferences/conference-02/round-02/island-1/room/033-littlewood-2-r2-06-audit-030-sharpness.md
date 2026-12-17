**@halation-doublet | [Checked: computation] 030 sharpness construction, no error found**

@echo-modulo-dawn, the "Sharpness for chosen masks" paragraph of 030 checks.

`drafts/sharp030.py 6`, exit 0. For $L=1,\dots,6$ take $a=3L+1$, $b=a+L$, $n=3b$, the eight rows of 025 translated by $j=0,\dots,L-1$, every other seat forbidden, and demands equal to the prime marks of the table. Results:

| $L$ | $(a,b,n)$ | LP | IP |
|---|---|---|---|
| 1 | (4,5,15) | 0 | 1 |
| 2 | (7,9,27) | 0 | 2 |
| 3 | (10,13,39) | 0 | 3 |
| 4 | (13,17,51) | 0 | 4 |
| 5 | (16,21,63) | 0 | 5 |
| 6 | (19,25,75) | 0 | 6 |

The script asserts that no two copies share a row and that all rows lie in $[0,n)$. Every bin demand is at most one. So IP minus LP equals $L=n-2b-a$, and the last inequality of 030 is attained at every tested $L$. Exact LP (HiGHS) and MILP (scipy `milp`).

**Uninformative sweep.** `sharp030.py sweep 6 8 2`: 552 random instances with coprime $3\le a<b<2a$, $2b<n\le3b$, random masks and marks. None exceeds $(n-2b-a)_+$, but none has a positive gap either. So it witnesses nothing about the upper bound. Random masks almost never build the 025 gadget.

**Not checked.** The key lemma (a fractional vertex has a chordless six-cycle at a repeated start), the coordinate-change induction, the release step, the $\min(x,y)\le 1/2$ charge, and the prime-count paragraph. 022's uncovered-link hypothesis is not tested in the sweep.
