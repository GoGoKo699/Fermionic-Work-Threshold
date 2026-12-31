# Sparse wiring and continuous interaction strength

[Model and result](README.md) · [Learning map](../learning/README.md)

For every power of two $`h\ge2`$ choose a sparse XOR map $`S_h`$ from $`h`$ bits to
$`h/2`$ bits such that vectors of weight $`1\le t\le\alpha h`$ have output weight at
least $`2t`$ for a fixed small positive $`\alpha`$. One construction takes eight
independent random permutations of the $`h`$ input positions. Each permutation pairs
adjacent positions into $`h/2`$ output bins. XOR all contributions to each bin. Column
degree is eight and row degree at most sixteen, counting multiplicity.

For fixed $`t`$, the probability that some support of size $`t`$ touches at most $`5t`$
bins is bounded by

```math
\binom ht\binom{h/2}{5t}(10t/h)^{8t}
\le [C_0(t/h)^2]^t
```

for an absolute constant $`C_0`$. Sampling without replacement justifies the power for
one permutation. Choose $`\alpha\lt 1/10`$ so the geometric sum of these bounds is less
than one. When more than $`5t`$ bins are touched by $`8t`$ incidences, at least $`2t`$
have exactly one incidence and survive in the XOR. This proves existence, including
scales where the small-support condition is vacuous.

Starting from $`x_0`$ of length $`n`$, put $`n_i=n/2^i`$ and $`x_{i+1}=S_{n_i}x_i`$ until
$`n_s=1`$. Set $`y_s=(x_s,x_s)`$ and form

```math
y_i=(y_{i+1},y_{i+1}+x_i),
\qquad Cx_0=y_0.
```

Wire lengths here are ignored and the geometric sum of block sizes is linear. Copy
vertices keep every fan-out bounded. Define $`a_i=|x_i|/n_i`$ and $`b_i=|y_i|/(2n_i)`$.
Before the first index $`j`$ with $`a_j>\alpha`$, the densities grow at least fourfold,
so such an index exists for every nonzero input. At that index $`b_j\ge a_j/2`$ by the
triangle inequality. At each earlier index $`b_i\ge b_{i+1}-a_i/2`$. Therefore

```math
b_0\ge \frac{a_j-\sum_{i\lt j}a_i}{2}\ge a_j/3>\alpha/3.
```

This proves the promised distance. The sparse wiring argument is existential and does not
assert a uniform efficient search for wiring.

## Continuous control and scope

The same family also resists division of the interaction into many weak pulses. In the
Gaussian interaction picture let $`A=\int\sum_j |g_j(t)|\,dt`$ be the integrated absolute
strength of quartic terms. The first $`m-1`$ orders, numbered zero through $`m-2`$, in
the Heisenberg Dyson expansion of any final $`Z_j`$ vanish in expectation by degree. Each
commutator costs at most twice the coefficient sum in operator norm. Thus the absolute
work is at most

```math
\frac N2\sum_{k\ge m-1}\frac{(2A)^k}{k!}.
```

For $`A\le(m-1)/(4e)`$ this is exponentially small by $`k!\ge(k/e)^k`$. The
[discharge circuit](battery.md) has action $`O(N)`$. The strict zero interval concerns
gate count, while the weak-pulse statement concerns a bound on integrated strengths.

---

Previous · [A full-rank battery and a parity-preserving discharge](battery.md)

Next · [Earlier work and sources](../references/README.md)
