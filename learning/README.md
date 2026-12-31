# Learning map

How many interactions are needed before the battery yields any positive mean work?

The first 10 questions translate the mode energy into an observable degree. The next 20
explain the two exact costs and the construction in which work remains inaccessible until
a linear interaction budget is available.

## Guided reading

J. Surace and L. Tagliacozzo,
[Fermionic Gaussian states: an introduction to numerical approaches](https://arxiv.org/pdf/2111.08343v2#page=4)
(2022), Sections 2.1–2.6 and 3.3.

Sections 2.1–2.2 introduce the canonical anticommutation relations and Majorana
variables. Multiply each of the review’s x and p operators by the square root of two to
obtain the convention here, in which a Majorana squares to the identity. Sections 2.3–2.6
and 3.3 explain quadratic dynamics and covariance. Our inputs need not be Gaussian. Their
covariance can vanish while high-degree moments still carry work, so we explicitly track
how quartic rotations change those degrees.

[Read the model and example](../science/README.md) ·
[Find the sources](../references/README.md)

## Background

### M01 · Which energy is available for extraction?

Express the total energy as the sum of occupations and define work through its decrease.

Start here · [Model and result](../science/README.md)

### M02 · How do two Majoranas describe one mode?

Translate the canonical anticommutators into a product whose sign distinguishes occupied
and empty states.

Builds on M01 · [Model and result](../science/README.md)

### M03 · What is the degree of a moment?

Count distinct Majorana indices after anticommuting equal factors together.

Builds on M02 · [Model and result](../science/README.md)

### M04 · Why does a Gaussian change of basis preserve degree?

Connect orthogonal mode rotations to products of distinct orthonormal vectors.

Builds on M03 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M05 · What can be inferred from the covariance alone?

Explain why a state with vanishing bilinear expectations has no Gaussian work for this
Hamiltonian.

Builds on M02, M04 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M06 · When do two even products commute?

Use the parity of their overlap to determine the conjugation rule.

Builds on M03 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M07 · How does a quartic pulse act?

Resolve the rotated observable into its original term and a product with the quartet.

Builds on M06 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M08 · What is a simultaneous layer?

Work in one common orthonormal frame and count only mutually disjoint quartets as
parallel.

Builds on M04, M07 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M09 · Which moments can a diagonal state have?

Separate single-index occupation flips from products containing complete pairs.

Builds on M02, M03 ·
[A full-rank battery and a parity-preserving discharge](../science/battery.md)

### M10 · What has to change before work becomes visible?

Link hidden correlation degree to the number of interactions that can reach a quadratic
observable.

Builds on M05, M08, M09 · [Model and result](../science/README.md)

## Developing the result

### M11 · What is the most degree one gate can add?

Compare overlaps of one and three indices and obtain additive growth by at most two.

Builds on M04, M07 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M12 · Why can a layer at most triple degree?

Count disjoint quartets that actually meet the monomial in an odd number of places.

Builds on M08, M11 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M13 · What prevents any earlier energy decrease?

Pull each mode parity backward until its degree would reach the first nonzero moment.

Builds on M10, M11, M12 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M14 · How can three indices be replaced by one?

Choose a fresh index and a quarter-turn pulse that removes the original monomial term.

Builds on M06, M07 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M15 · Why are there enough fresh indices?

Compare the number of triples with the unused Majorana pool under the stated degree
limit.

Builds on M08, M14 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M16 · How quickly can the degree shrink?

Count the leftover pairs after parallel reductions and iterate the ceiling division by
three.

Builds on M15 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M17 · How can a bilinear signal become positive work?

Align one mode and average the remaining signs over determinant-one rotations to preserve
parity.

Builds on M05, M16 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M18 · Can the two activation costs be attained together?

Count the reductions by two separately from the number of simultaneous rounds.

Builds on M13, M17 ·
[Exact activation by reducing correlation degree](../science/activation.md)

### M19 · Which correlations can be made extensive in degree?

Encode a collection of binary parity relations whose nonzero combinations have large
support.

Builds on M09, M18 ·
[A full-rank battery and a parity-preserving discharge](../science/battery.md)

### M20 · Why does a uniform data register select those moments?

Sum binary characters over every possible data string to isolate the linear constraints.

Builds on M19 ·
[A full-rank battery and a parity-preserving discharge](../science/battery.md)

### M21 · What makes these batteries full rank?

Add a fully mixed component and track the scaling of nontrivial moments and the work
signal.

Builds on M20 ·
[A full-rank battery and a parity-preserving discharge](../science/battery.md)

### M22 · How can sparse wiring spread a small support?

Use randomly paired positions and count bins touched exactly once so XOR cancellations
cannot dominate.

Builds on M19 · [Sparse wiring and continuous interaction strength](../science/cost.md)

### M23 · How does the shrinking sequence reach positive density?

Compare doubling of output weight with halving of available positions at every stage.

Builds on M22 · [Sparse wiring and continuous interaction strength](../science/cost.md)

### M24 · What carries this density back to a long codeword?

Bound the losses from the earlier sparse levels using the geometric increase before the
first dense level.

Builds on M23 · [Sparse wiring and continuous interaction strength](../science/cost.md)

### M25 · How does an encoding circuit compute the required relations in reverse?

Reverse the directed paths and exchange copying with taking sums over the binary field.

Builds on M20, M24 ·
[A full-rank battery and a parity-preserving discharge](../science/battery.md)

### M26 · Why can borrowed wire offsets be canceled?

Separate the linear contributions of data and borrowed inputs, then repeat with the data
contribution removed.

Builds on M25 ·
[A full-rank battery and a parity-preserving discharge](../science/battery.md)

### M27 · How can an XOR respect fermion parity?

Couple a target to a counted mixed spectator and verify both branches of the controlled
pair flip.

Builds on M02, M26 ·
[A full-rank battery and a parity-preserving discharge](../science/battery.md)

### M28 · What energy remains after the operation?

Count the zeroed occupations and verify that spectators and borrowed modes have unchanged
mean energy.

Builds on M21, M26, M27 ·
[A full-rank battery and a parity-preserving discharge](../science/battery.md)

### M29 · What if the interactions consist of many small pulses?

Bound successive commutators by integrated interaction strength and identify the first
possible nonzero Dyson order.

Builds on M11, M28 ·
[Sparse wiring and continuous interaction strength](../science/cost.md)

### M30 · What costs separate hidden work from accessible work?

Reconcile the zero gate interval, extensive extraction and weak-pulse bound with the
all-to-all control model.

Builds on M18, M24, M28, M29 · [Model and result](../science/README.md)

[Reproduce the checks](../verification/README.md) · [Project overview](../README.md)
