# Exact activation by reducing correlation degree

[Model and result](README.md) · [Learning map](../learning/README.md)

A Gaussian change of frame preserves each homogeneous degree of Majorana products, as
orthogonal vectors multiply by the exterior-product rule. In a frame containing a charged
quartet, a monomial commutes with the quartet for even overlap. For odd overlap its
conjugate is a linear combination of itself and its product with the quartet, up to
phases. One common index increases degree by two and three common indices decrease it by
two.

A degree-$`s`$ observable therefore gains at most two degrees per gate. In a layer at
most $`s`$ disjoint quartets can have an odd overlap, so its degree grows at most
threefold. Pulling each single-mode $`Z_j`$ back through the controls proves that all
final occupations remain one half whenever $`2+2k\lt 2m`$ or $`2\cdot3^\ell\lt 2m`$ for
count $`k`$ and depth $`\ell`$. No identity term appears because conjugation preserves
the trace.

Conversely, take a nonzero moment of degree $`2m`$. At degree $`2a`$, group
$`\lfloor2a/3\rfloor`$ disjoint triples of its indices and add a separate unused index to
each triple. There are enough unused indices since $`2a\le N`$. At angle $`\pi/4`$,
conjugation replaces each triple by its extra index, up to a phase. The resulting degree
is $`2\lceil a/3\rceil`$. Thus in $`\lceil\log_3m\rceil`$ rounds and exactly $`m-1`$
gates the transformed state has a nonzero bilinear moment. Here the same unitary
conjugates the state and its witness, so the witness expectation is preserved.

Use free Gaussian control to align that bilinear with $`Z_1`$ and choose its sign
positive. Among the remaining $`N-1`$ signs, average over all even sign flips, each
realizable by an orthogonal change of determinant one. Each remaining signed contribution
has zero average since $`N\ge4`$. Some choice therefore has strictly positive total $`Z`$
expectation. The initial expectation was zero. This proves the activation claims.

---

Previous · [Model and result](README.md)

Next · [A full-rank battery and a parity-preserving discharge](battery.md)
