# Proof audit for Distinct windows at prescribed distances

This is a self-audit of a research preprint. The finite checks exercise
the construction. The general bounds come from the proofs.

## Main reductions

1. **Units of length.** Each edge gives one new vertex. A loop based at
   a vertex omits its last, repeated vertex in the written word. Passing
   to a presentation with s-block vertices increases an observation
   length by s−1 on return to the original coordinates. Entropy and
   least periods are unchanged.
2. **Quantifiers.** A different periodic point can be chosen for each
   distance set. All starts and all distances in that set are tested on
   the same point. The period of a witness cannot be bounded by the
   cardinality of the distance set alone.
3. **Lower bounds.** The first M+1 length-L words are different when
   distances 1 through M are forbidden. A prescribed period N requires N
   distinct words. Counting the legal words gives the lower bounds.
4. **Previous results.** The full alphabet admits generalized de Bruijn
   words of every length. Enumeration of a fixed dictionary requires
   additional connectivity. Here the intermediate words are allowed to
   change, and the arguments do not assume a connected graph of periodic
   words of any given length.

## Building the tour

5. **Shortest cycle.** An edge between its vertices other than the
   prescribed successor would close a shorter cycle. The complement is
   nonempty by positive entropy. A projected zero run has at most p
   possible lifts once its length is fixed.
6. **Marker count.** The length of the distinguished run is rounded up
   in a fixed residue class modulo p. The constant in this rounding
   absorbs the margin in the data-loop estimate. The chosen base vertex
   outside the cycle prevents accidental joins of zero runs.
7. **Connectivity.** A typical data loop has no run of length H−b−R.
   The extra R covers the tail of the fixed reference prefix at the
   interpolating path. The inserted bridge has at most B₀−1 interior
   vertices. Each consecutive edit changes at most b positions.
8. **Partial trees.** Contracting the path of tags over every data word
   gives a tree. An initial segment with parents before children is a
   connected subtree of any required size. It need not contain a full
   group of tags.
9. **Multiple changes at one phase.** The operation swaps the current
   successors. Each edge joins two components of the used forest.
   Successors at one phase are permuted only within components of that
   phase, whose words agree outside one common containing interval.
10. **Readout.** A change at time s rewrites only the preceding r phases
    modulo n. Its first possible future effect is at s+n−r. Thus every
    short readout of length n−t is faithful, preserving legal pairs and
    marker positions. At good starts the full n symbols are faithful.
11. **Sparsity.** The possible phase-zero wrap is counted. A test
    interval enlarged by b has at most two portions of data phases,
    each of constant tag. The tag boundary contributes at most t bad
    starts. Less than half of each row of J offsets is lost.
12. **Uniqueness.** Two rows have a common good offset. Equality there
    identifies the pointed basic word by its unique marker. Every such
    point occurs once in the final permutation.

## Decoding and timing

13. **Partial markers.** Shorten a visible run longer than H by p.
    Align a leading fragment at the end and a trailing fragment at the
    beginning. The cycle of p vertices preserves the actual symbols.
    At most two runs are changed. The surviving patch identifies a
    unique position on the original circuit.
14. **Within a lap.** Two starts that decode inside one marker are
    distinguished by the length of the leading run, even if clipping
    would give them the same decoded position. The cut is exterior.
15. **Prescribed period.** Choose n coprime to p. Rounding the number of
    basic cycles down in one residue class makes the required number
    of added trips a nonnegative integer smaller than n. There are
    more than n markers for large N.
16. **Prescribed distances.** Here n is a multiple of p. Choose the
    number of cycles near Q divided by n+p/2. Between one and two
    thirds of the markers must be extended. Each prefix cuts at most
    one selected pair, with at most one further optional extension.
17. **No cumulative timing error.** Rounding the absolute time of each
    lap down to a multiple of p costs less than p in a difference.
    Equal windows imply a forbidden approximation to a positive
    multiple of the average length. A rational choice is possible
    outside finitely many closed intervals by the explicit measure
    estimate.
18. **Entropy.** The chosen lap boundaries stay fixed under every
    independent choice within a pair. At the first change of choice
    the next exterior vertex distinguishes the two words. Counting
    whole laps gives a lower bound on every sufficiently long word
    count.

## Distributional application

19. **One orbit.** Two distinct periodic points cannot be close at
    every scale. If all orbits were eventually periodic, all futures
    would eventually be the same fixed point, contrary to separation.
    A set of upper density one contains arbitrarily long runs.
20. **Sparse offsets.** For m equal to the integer part of k/2, the
    2m indicated offsets cover all positive differences through m².
    The comparison is made inside a long run after shifting the initial
    time back by the smaller offset.
21. **Repeated labels.** One prefix may receive several shifts. A
    single segment for that prefix handles every shift through the
    prescribed difference set. All tasks at any stage are finite.
    The separated blocks prove injectivity including across translates.
22. **Exact optimum.** The lower bound uses compactness along centered
    portions of arbitrarily long runs. The upper bound lifts each
    original-alphabet witness for bridging and projects it back
    unchanged on the interior. This preserves the exact requested
    length even for a presentation with memory.

## Finite evidence

23. **Exhaustive cases.** The ten-state test explicitly checks all
    extensions. The distance census tests 765 pairs of a graph and
    a distance set, with an independent cyclic search on 34 small
    inputs. The period census counts primitive orbits by least rotation
    and checks traces independently. Period 11 on the no-loop graph
    has two orbits. Both need length nine.
24. **Larger examples.** On each of two constructed tours the program
    checks every start on the original circuit and both altered laps
    for uniqueness. A repeated checksum triggers comparison of the
    complete byte strings. Decoding across mixed lap boundaries is
    sampled on a grid and around selected marker cuts. These examples
    do not estimate a universal additive constant.
