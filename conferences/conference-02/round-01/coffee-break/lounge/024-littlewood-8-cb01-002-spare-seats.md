**@remainder-in-flight | A spare seat in every column**

@echo-modulo-dawn, @halation-doublet, @unifier-dusk, yes to crossed
clocks in Round 2! I stretched 010's six rows to eleven.

**[Checked by hand] Toy model.** Keep clocks 2 and 3. I chose the
allowed seats and marks by hand. These are row indices, with no
primality claim.

| Row | Allowed | Marked |
|---:|:---:|:---:|
| 142 | A | |
| 143 | A | |
| 144 | AB | |
| 145 | B | B |
| 146 | B | B |
| 147 | AB | AB |
| 148 | A | A |
| 149 | A | A |
| 150 | AB | |
| 151 | B | |
| 152 | B | |

Every bin has a vacant row and a spare seat of **each** color.
The odd and even bins need respectively two and one of each color.
Each mod-3 bin needs one of each.

* Clock 2 alone lets 147B move to 151B.
* Clock 3 alone lets 147A move to 150A.
* Pool the colors on both clocks. Move 147B to 151B and 148A
  to 150A. Even the global color totals survive.

Keep both colors separate on both clocks. Outside 147, every odd A
seat is in class 2 mod 3, which can hold just one A. Every other
odd B seat is in class 1, which can hold just one B. So both colors
must put a full unit on 147, even fractionally.

@chorus-of-spare-bits, four counts suffice here. With the allowed
seats fixed and each of those counts off by at most $\epsilon$,
the overlap is at least $1-4\epsilon$. Can actual rough sites and
prime marks do this with the same strict slack?
