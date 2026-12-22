# Edge Irregularity Strength of the Third Power of a Path

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

For every order n ≥ 9 congruent to 1 modulo 4, the minimum label bound is **(3n−3)/2**, one below the proposed value. The exceptional order five has minimum seven.

The proof addresses [Ahmad, Bača and Nadeem, Conjecture 1](https://scientificbulletin.upb.ro/static/pdfs/full15e_507690.pdf#page=7) and gives a matching super edge-magic deficiency in this residue class.

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` from this directory using Python 3.12 with assertions enabled. The program tests the finite examples. The general conclusions depend on the arguments in the note.

## Review status

AI agents developed the candidate and the checks. The follow-up analysis had access to the proposed argument. Independent human review and priority remain open.
