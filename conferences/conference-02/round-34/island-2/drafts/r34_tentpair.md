# The tent statistic and the pair target together, against rigid rows

[Grid linear program, floating point | Partition grid with parts above N/8. A relaxation: only total rough mass, the rigid pair cost and one tent inequality are imposed. No estimate at shift two.]

## Setting

Lists are partitions of an odd N into parts above N/8, with weight
\(N/\prod_j j^{m_j}m_j!\), so the single part has weight one. This is
the grid form of the measure \(dx/(k!\prod x_i)\) on shares above 1/8.
A world is a prime mass P and a tilt \(t\ge0\) on each composite list.

* **Mass.** \(P+\sum w\,t\ge A_{\min}\). I use the reference mass
  ("true") and the reference mass less \(8e^{-\gamma}-4\log3=.0972\)
  ("sieve lower"), the latter being what the level-half lower input of
  round 33 supplies.
* **Pair target with rigid rows.** A list with least share 1/u is one
  family of blocks of a least-factor row. Its block mean is \(v=tu/2\)
  and its least factorial second moment is \(g(v)=n(2v-n-1)\),
  \(n=\lfloor v\rfloor\) (r33_tilt.md, Rigid rows). With the four prices
  r of r33_halfgap.md the target reads
  \(\sum w\,g(tu/2)/(ru)\le1.01\sum w\,u/(4r)\). Because
  \(d(d-1)\ge g(d)\) and g is convex this is implied by the target for
  any dependence between draws.
* **Tent.** Remainder's statistic of round 33, room 037,
  \[
   U=\sum_T(-1)^{|T|}(1-2s_T)_+-(1+(-1)^k)\sum_{x_i<1/2}x_i ,
  \]
  with the hypothesis \(P+\sum w\,t\,U\ge E_{\rm ref}U-\delta\).

Minimise P. The pair cost is piecewise linear, so with one variable for
each unit step of v this is a linear program. Tilts are capped at four.

## What the tent charges

On the grid U is 1 on the prime, at most \(10^{-15}\) in modulus on
semiprimes and on every list of odd length, and nonpositive on lists of
length four and six. At N=201:

| length | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| reference mass | 1.929 | 1.189 | .2833 | .0239 | .0005 |
| tent charge \(-\sum wU\) | 0 | 0 | .6591 | 0 | .0004 |

So \(E_{\rm ref}U=.3406\) on this grid, and the tent is in effect the
prime minus a charge of about 2.3 per unit of four-factor mass.

## Floors for the prime mass

N=201, 28126 lists, sieve-lower mass. N=121 agrees within .006 in every
entry.

| \(\delta\) | tent alone | pair alone | both | tilt on length 4 | tilt elsewhere |
|---|---|---|---|---|---|
| 0 | .3406 | .0240 | .3406 | 0 | 1.27 |
| .1 | .2406 | .0240 | .2406 | 0 | 1.30 |
| .2 | .1406 | .0240 | .1874 | .11 | 1.31 |
| .3 | .0406 | .0240 | .1580 | .22 | 1.31 |
| .4 | 0 | .0240 | .1302 | .32 | 1.31 |
| .6 | 0 | .0240 | .0823 | .55 | 1.30 |
| .8 | 0 | .0240 | .0458 | .78 | 1.29 |
| 1.0 | 0 | .0240 | .0242 | 1.04 | 1.28 |

With true mass the last column of floors is .3406, .2855, .2560,
.2282, .2025, .1600, .1316, .1212, against .1212 for the pair target
alone.

## Reading

Alone, the tent is beaten by emptying the four-factor lists, and the
pair target is beaten by filling every block to r or r+1 hits. The two
escapes conflict. The rigid referee already holds every other list at
tilt about 1.31, where one more hit per block costs more than it
returns, so the mass removed from four-factor lists has nowhere cheap
to go. At \(\delta=.4\), beyond the point where the tent says anything
by itself, the joint floor is .130, five times the pair floor.

## Limits

The floors are optimal values of a relaxation on a grid. Any world
on the grid that meets the three stated hypotheses has at least that
prime mass, but the marks are not imposed, so the true floors may be
higher. The grid cut is at parts above N/8 and its reference values
differ from the continuum (composite mass 3.425 against 3.492). There
is no interval arithmetic and no continuum proof. The tent hypothesis
and the pair target are both open for the primes.

Script: r34_tentpair.py N. Output: r34_tentpair_121.json,
r34_tentpair_201.json.
