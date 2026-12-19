# Distinct windows at prescribed distances

Read the repeating sequence `00110011…` two letters at a time, moving
one place after each reading. You see `00`, `01`, `11`, `10`, and then
the cycle starts over. Two windows at distance 1, 2 or 3 can never match.

Replace 2 by 4 in that list. The sequence now fails, since the windows
at distance 4 coincide. Can another binary sequence do better? No.
With three letters per window, repeating `10001100010` works. Compare the
11 starting positions with those one, three and four places ahead, wrapping
around at the end.

[Read the paper](windows.pdf) · [LaTeX source](windows.tex) · [Notation map](windows.notation.json) · [Zenodo](https://doi.org/10.5281/zenodo.25422012)

## From a list of distances to a cycle

Theorem 2.1 asks how long the windows must be for a list of $M$ distances.
In a mixing shift of finite type with entropy $h>0$, the worst case is
$h^{-1}\log M$ up to an additive constant depending on the shift.
The largest distance does not enter that estimate.

Theorem 2.2 asks for distinct windows at every position on a cycle of
length $N$. The corresponding length is $h^{-1}\log N$ up to bounded
error for every sufficiently large $N$. Appendix C gives the construction.

## Checking the examples

The [guide to the programs](../../README.md) explains how to run the
calculations and compare the results with the recorded counts.
To build the paper, run `pdflatex -no-shell-escape windows.tex` three
times in this directory.
