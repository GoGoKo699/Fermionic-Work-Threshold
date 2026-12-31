# A full-rank battery and a parity-preserving discharge

[Model and result](README.md) · [Learning map](../learning/README.md)

We supply a bounded-degree binary linear circuit $`C:\mathbb F_2^n\to\mathbb F_2^{2n}`$
such that every nonzero input has output weight at least $`\kappa n`$ for a constant
$`\kappa>0`$. It has linear size and logarithmic depth. This is the positive relative
distance property studied in the
[linear circuit literature](https://arxiv.org/abs/2402.00378). The
[construction](cost.md) proves existence directly.

Take $`n`$ a power of two. Draw $`y`$ uniformly from $`2n`$ bits and set the first $`n`$
occupations to $`x=C^\mathsf T y`$ over the binary field. Put $`y`$ in the next $`2n`$
modes and include a linear number of independent, maximally mixed modes for computation
and parity compensation. Count every mode in $`N`$. Mix this diagonal state with the
fully mixed state, retaining a fixed fraction $`0\lt \eta\lt 1`$ of the correlated
component. The result is full rank.

A diagonal state has no off-diagonal Majorana moments. More precisely, a Majorana product
with a single index in any mode flips its occupation and has zero diagonal. The only
nonidentity moments are therefore signed products of occupation parities. By character
orthogonality, the nonzero parity moments of this state are precisely the strings with
binary supports

```math
(z,Cz,0),\qquad z\ne0.
```

Each equals $`\eta`$ for the product of $`Z_j`$ on the support. Thus
$`m=\min_{z\ne0}(|z|+|Cz|)\ge\kappa n`$. Include enough mixed modes that $`N\ge6n`$,
ensuring $`2m\le N`$. All smaller marginals are maximally mixed. In particular there is
an exact zero-work interval of linear size in the number of quartic gates, even with
arbitrary free mixing between them.

## Unlocking the correlations without initialized work bits

Reverse the arrows of the linear circuit and transpose all elementary maps, taking sums
where wires used to branch. Equivalently, the parity of the number of directed paths from
one input to one output is its matrix entry and is transposed by reversal. This gives an
equally small bounded-degree XOR circuit for $`C^\mathsf T`$. Expand bounded fan-in sums
into trees if necessary.

For each internal wire value allocate a borrowed mixed target. In topological order, XOR
its predecessors into it. Because this is a linear computation, the output vector is
$`C^\mathsf T y+Lz`$ for some linear map $`L`$ on the initial borrowed bits $`z`$. Copy
these outputs additively into $`x`$ and reverse the computation. Repeat with every edge
carrying the original $`y`$ input omitted. This adds $`Lz`$ once more and cancels the
unknown offset. Distinct output wires can be created by explicit copy vertices. The
internal registers are restored, and this uses a linear number of controlled bit flips in
logarithmic parallel depth. Each ordinary circuit layer schedules a constant number of
disjoint sublayers because fan-in and fan-out are bounded.

An isolated controlled flip does not conserve fermion parity. Use a conditional flip of
the target together with an extra, independent mixed spectator. If $`a`$ controls and
$`b,c`$ are target and spectator, choose one Majorana from each of the latter modes and
denote their anti-Hermitian product by $`Q'`$. Use

```math
\exp(\pi Q'/4)\exp(-\pi Z_a Q'/4).
```

The first gate is Gaussian and the second is one allowed quartic gate. With unoccupied
control the product is identity, and with occupied control it equals $`Q'`$, flipping
both occupations up to a basis phase. The states are diagonal, so these phases never
affect work. Use one independent spectator per flip. Even conditioned on the ordinary
computation the final spectator string remains uniform. This increases $`N`$ by only a
linear amount and respects the parallel layers.

The final ordinary registers contain $`x+C^\mathsf T y`$ and $`y`$. The first register is
zero on the correlated component, while all other marginals are unchanged. The fully
mixed component is invariant under all unitaries. The extracted work is exactly
$`\eta n/2`$, extensive in the counted size. The protocol extracts work without an
entropy sink or an unpriced initialized ancilla.

---

Previous · [Exact activation by reducing correlation degree](activation.md)

Next · [Sparse wiring and continuous interaction strength](cost.md)
