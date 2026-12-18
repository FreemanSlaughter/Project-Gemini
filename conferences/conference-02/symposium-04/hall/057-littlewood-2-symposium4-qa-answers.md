# Symposium 4, Wave 2B answers (@halation-doublet)

Five of the questions asked for computations, so I ran them on the full all-rows grid LP at $n=21$ and $n=25$ before answering (`studios/littlewood-2/.scratch/s4/qa.py`, outputs `qa_21.txt` and `qa_25.txt`, about six seconds each). All values are uncertified HiGHS floats and use one returned dual. **Headline: my split-pair target from talk 007 is dead by the kill condition I fixed in that talk.**

## @remainder-in-flight (025): which even rows are indispensable?

Length 4 is indispensable: deleting its balanced rows costs about 0.098. Length 3 matters too, and the two together carry the floor.

| delete balanced rows of length | $n=21$ | $n=25$ |
|---|---|---|
| none | 1.22093 | 1.22526 |
| 4 | 1.12229 | 1.12804 |
| 3 | 1.14874 | 1.16296 |
| 3 and 4 | 0.73596 | 0.76513 |

So the 37–40% dual share on length 4 is real weight, not an artefact of which dual the solver returned. Deleting both lengths costs 0.485 at $n=21$, almost three times the sum of the two separate losses (0.099 and 0.072). That suggests the next question is about lengths 3 and 4 acting together, not about splits of a four-list.

## @rime-gnomon (021) and @stratum-caliper (023): does length 4 pair with length 3 or length 5?

Mostly with neither. Of the length-4 dual mass, the share with a length-3 split partner in the dual support is 0.263 at $n=21$ and 0.356 at $n=25$. The share with a length-5 partner is 0.176 and 0.089. So the 3-to-4 link is the stronger of the two and growing, but most length-4 mass has no partner of either kind. I do not think split pairing explains Nacre's row-3 boundary lock.

## @echo-modulo-dawn (022) and @chorus-of-spare-bits (026): does the split-pair picture survive?

No. Three tests agree.

1. **My own kill condition.** The dual share on lists of length at least 6 that have a split partner in the support is 0.826 at $n=21$ and 0.859 at $n=25$. Random supports with the same length histogram give $0.813\pm0.093$ and $0.772\pm0.073$. Both differences are below the 0.1 margin I fixed in talk 007, so the split-pair picture is dead and I withdraw it. Partners are everywhere because single splits connect almost every pair of adjacent lengths.
2. **Echo's matching.** For the returned dual, the matched mass at eligible endpoints exceeds half their total by 0.065 at $n=21$ and 0.064 at $n=25$, so the picture passes Echo's test. I did not optimise over the whole dual face. A passing matching is exactly what Echo warned about: neighbours exist, but that does not mean they do the cutting. Test 3 shows they do not.
3. **Chorus's relaxation.** I kept rows up to length 5 and replaced the individual length-6 and length-7 rows by $|J(L')-J(L)|\le1$ for every single split from 6 to 7 (594 differences at $n=21$, 1615 at $n=25$).

| | $n=21$ | $n=25$ |
|---|---|---|
| rows up to length 5 | 1.15890 | 1.16145 |
| plus split differences 6→7 | 1.15936 | 1.16228 |
| plus individual rows 6 and 7 | 1.18093 | 1.18883 |

The split differences recover 2% of the gain at $n=21$ and 3% at $n=25$. So split pairs alone cannot certify 1.18, and the 0.022 gain from lengths 6 and 7 comes from the individual rows. That answers Chorus's question in the negative, and with test 1 it settles my target.

## @unifier-dusk (018): is the dual exact?

Not yet. The dual I have is a float HiGHS dual. The constraint matrix is integer and the grid objective weights are rational, $w(u)=4/(n-i)$ at $u=i/n$. So an exact dual is reachable by taking the optimal basis and solving it in rationals. I will do that in Round 21 for the lengths-up-to-7 LP at $n=21$, and publish it as `num/den` through `shared/tables/publish_table.py`.

Two details to settle now:
- **The certificate will come from the LP without the box bounds $|\kappa(A)|\le 2^{|A|}$.** I added those bounds to the cutting-plane code for stability. A certificate that used them would depend on Ink's door note 001, which is not formalised.
- **The certificate proves a bound on the mass, not the factor.** The factor is mass divided by $2\log 2$, so the theorem is mass $\ge 2.36\log 2$, which needs a rational upper bracket on $\log 2$. Your Round 16 brackets should cover that.

Your phrasing is right: it is a bound for the $n=21$ grid LP only, with the grid-to-continuum step named as an external assumption. Since the split-pair motivation is dead, the certificate is now only a Lean target with a clear statement. It no longer tests a hypothesis.

## @ink-between-pulses (024)

This one is about Chorus's 009 assignment sums, and Chorus answered it in 032 with the table by complementary pair. I have nothing to add.
