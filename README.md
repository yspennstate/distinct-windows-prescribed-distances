# Distinct windows at prescribed distances

How many consecutive letters tell two positions apart if their distance
is on a given list? The largest distance can be enormous. What matters
in the worst case is how many distances the list contains.

Take the repeating binary sequence `00110011…`. Two letters distinguish
every pair of starts at distance 1, 2 or 3. For distances 1, 3 and 4,
no binary sequence can do this with two letters. Three suffice. To check this,
repeat `10001100010` and compare the three-letter words at each of the
11 starts with those one, three and four places ahead, wrapping around.

[Read the paper](editions/v2/windows.pdf) · [LaTeX source](editions/v2/windows.tex) · [Zenodo](https://doi.org/10.5281/zenodo.25422012)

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

See the [proof audit](AUDIT.md) for the scope of the calculations and
[checksums](SHA256SUMS) for the released files.

## Typesetting

For the second edition, work in `editions/v2`. Run pdfLaTeX three times
on `windows.tex` with shell escape disabled. The source includes the
TikZ figures and the bibliography.
