# Distinct windows at prescribed distances

**Yitzchak Shmalo · second edition, 19 December 2026**

[Read the paper](windows.pdf) · [LaTeX source](windows.tex) · [Notation map](windows.notation.json) · [First edition](../../windows.pdf)

## Abstract

Let $X$ be a mixing shift of finite type of entropy $h>0$. For any $M$ prescribed positive distances there is a periodic point of $X$ whose length-$L$ windows differ at all these distances, at every starting position, with $L\le h^{-1}\log M+O_X(1)$. The bound is sharp up to the additive constant, independently of the largest distance. The subshift defined by the distance restrictions has entropy at least $c_X/\log(2M)$. We also construct a point of each sufficiently large least period $N$ whose $N$ cyclic windows of length $h^{-1}\log N+O_X(1)$ are distinct. Both statements follow by joining cycles of legal words and varying short portions of the resulting tour. For a mixing shift with a fixed point we obtain the sharp common separation length $2h^{-1}\log k+O_X(1)$ for forward-invariant distributional scrambling of order $k$.

## This edition

The mathematics is that of the first edition. The paper is set in the traditional style, ends with a table of
notation linked to the sections and definitions, prints the full affiliation on the first page, and cites the
Math Brain paper by its DOI (10.5281/zenodo.24156239).

## Reproduction

Run `pdflatex windows.tex` three times. Only standard LaTeX packages are used. The programs and recorded outputs in
the repository root reproduce the finite checks; the main README gives the commands.
