# Work hidden from free fermionic motion

Can unrestricted quadratic dynamics and a few genuine interactions extract work from a
battery whose low-order moments all look thermal? There is an exact first-work threshold,
and it can be macroscopic even for batteries that discharge efficiently once that
threshold is crossed.

## Controls and result

Take $`N`$ fermionic modes with $`2N`$ Hermitian Majoranas $`c_j`$, satisfying
$`\{c_i,c_j\}=2\delta_{ij}I`$. Use gap one, $`Z_j=-i c_{2j-1}c_{2j}`$ and
$`H_0=\sum_j(I-Z_j)/2`$. Work means mean energy decrease under cyclic coherent control.
Any parity-preserving Gaussian unitary is free. A charged gate is $`\exp(i\theta Q)`$ for
the product $`Q`$ of four orthonormal Majoranas, with real unrestricted angle. One
parallel layer uses disjoint quartets in one orthonormal frame. All-to-all access is
allowed. There are no resets or externally supplied auxiliary modes.

Suppose the first nonzero positive-degree Majorana moment of a parity-invariant state
occurs at degree $`2m`$ with $`4\le2m\le N`$. That is, a product of that many distinct
Majoranas has nonzero expectation, and every nonidentity shorter product has zero
expectation. Then

* the minimum charged gate count for any strictly positive work is $`m-1`$,
* the minimum number of charged layers is $`\lceil\log_3m\rceil`$, attained at the same
  gate count.

There are full-rank, occupation-diagonal batteries with $`m=\Theta(N)`$ for which
$`O(N)`$ charged gates in $`O(\log N)`$ layers unlock $`\Theta(N)`$ work. These states
have maximally mixed marginals on every set of fewer than $`m`$ modes. The result is an
activation threshold and an extensive yield at matching orders of complexity. No claim of
optimal yield at every intermediate budget is needed.

## A worked example

Take eight modes with a single parity constraint on the first four. That parity occupies
eight Majorana indices, and every shorter moment vanishes. Two disjoint rotations in the
first layer each replace three occupied indices by one, leaving four indices. A final
rotation leaves two. Now a Gaussian rotation places the signal in a single occupation.
Three interacting gates in two layers suffice and neither count can be reduced.

## Proof route

- [Exact activation by reducing correlation degree](activation.md)
- [A full-rank battery and a parity-preserving discharge](battery.md)
- [Sparse wiring and continuous interaction strength](cost.md)

See [how to reproduce the example checks](../verification/README.md), the
[learning map](../learning/README.md) and [related work](../references/README.md).

[Project overview](../README.md)
