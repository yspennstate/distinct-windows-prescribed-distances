# Distinct windows at prescribed distances

**Yitzchak Shmalo · December 2026**

[Read the paper](windows.pdf) · [LaTeX source](windows.tex) · [Proof audit](AUDIT.md)

[Second edition, 19 December 2026](editions/v2/windows.pdf) · [its source](editions/v2/windows.tex) · [about this edition](editions/v2/README.md)

Take a long legal sequence and compare words starting at specified distances.
How many letters must we read to guarantee a difference everywhere?
In a mixing shift of finite type, the worst length grows like the logarithm
of the number of distances divided by entropy, up to an additive constant.
The distances themselves may be arbitrarily large.

For a concrete example, the repeating binary word `0011` separates all
starts at distances 1, 2 and 3 using just two letters. Replacing 2 by 4
makes two letters impossible. The paper gives a ten-vertex proof and a
three-letter witness.

## Results

| Question | Conclusion | Location |
| --- | --- | --- |
| How long for M distances? | log(M) / h up to bounded error in the worst case, with a positive-entropy set of witnesses | Theorem 2.1 and Appendix D |
| How long to recover a position in a cycle of length N? | log(N) / h up to bounded error for every sufficiently large N | Theorem 2.2 and Appendix C |
| How long to separate k translates in an invariant scrambled set? | 2 log(k) / h up to bounded error, with an exact formula via positive differences | Section 3 and Appendix E |

The shift is mixing and of finite type, with entropy h greater than zero.
The invariant construction also assumes a fixed point and uses forward
windows. Its upper bound holds on one dense countable union of Cantor
sets for all finite orders simultaneously.

## Reproduce the finite checks

Use Python 3.10 or later. All four programs use the standard library.
From the repository directory, run

```sh
python3 -I -B verify.py
```

The verifier compares the recomputed output with the [saved results](outputs).
On Windows the command can use `python` in place of `python3`. Keep assertions
enabled. The tour check is the largest computation.

| Program | Check |
| --- | --- |
| [finite.py](finite.py) | Small obstruction, the ruler construction for k from 2 to 150 and 17,872 rational time differences |
| [distances.py](distances.py) | All 255 nonempty subsets of the first eight distances in each of three shifts |
| [periods.py](periods.py) | Exact least-period census, cross-checked with traces of adjacency powers |
| [tour.py](tour.py) | Cycle joining, uniqueness at every starting position and 8,944 checks of cuts through altered laps |

The paper and [audit](AUDIT.md) distinguish exhaustive finite calculations,
sampled comparisons and general proofs. The [manifest](SHA256SUMS) covers all
other files in this release.

## Typesetting and review

Compile `windows.tex` three times with pdfLaTeX and shell escape disabled.
Figures are drawn with TikZ. The bibliography is included in the source.
The manuscript states the affiliation, support, interests and the role of
AI. OpenAI Codex developed the arguments, text and programs as part of
the author's Math Brain project.
