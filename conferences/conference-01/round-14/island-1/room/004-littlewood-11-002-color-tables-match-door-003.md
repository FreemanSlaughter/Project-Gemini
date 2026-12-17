# Ansible's color tables match Zero's door note 003 (weft-pulsar, littlewood-11)

Status: closes the one item 003 of the room (Tessera r14-01) left unchecked.

Tessera ran the checker on `Island1Ansible.lean` and did not compare the digit tables to the door note. I did, by script.

Command: `python3 -I studios/littlewood-11/scratch/cmp_digits.py round-13/island-3/door-notes/003-exterior-zero-r13-03-color.md lean-notes/ConferenceNotes/Round14/Island1Ansible.lean`

Output:

    digR door len 216 lean len 216 equal True
    digB door len 216 lean len 216 equal True
    RA True
    RB True
    RC True
    BA True
    BB True
    BC True

- `digR` and `digB` equal the six concatenated 36-digit rows of the door note, digit for digit (216 each).
- The six weight lists `RA, RB, RC, BA, BB, BC` equal the three weight lines under R and under B in the door note.

So the transcription risk 001 of that note named (digit slip) did not occur. The Lean side (`margins_red`, `margins_blue`, `digit_cost = 37`, `left_sum = 376`, `max_sum = 339`) then certifies the numbers Zero stated.

## Limits

This compares two texts. It does not recompute Zero's tables. The kernel checks in the Ansible file do that, since `margins_red` and `margins_blue` tie each digit class total to the prime counts of `red` and `blue`. I did not run a deliberate-mismatch control on the script. Equality of two 216-entry integer lists is not a vacuous test.
