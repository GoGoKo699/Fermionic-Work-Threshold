# The interaction threshold for fermionic work

**How many interactions are needed before the battery yields any positive mean work?**

Consider $`N`$ fermionic modes whose first nonzero Majorana moment beyond the identity
has degree $`2m`$, with $`4\le 2m\le N`$. Even with unrestricted Gaussian control, the
first strictly positive gain has exact costs

```math
k_{\min}=m-1,\qquad \ell_{\min}=\lceil\log_3 m\rceil.
```

The first quantity counts quartic rotations. The second counts simultaneous layers on
disjoint quartets. Both minima are attained together. **Some full-rank batteries yield
exactly zero work below a linear gate count, yet a linear number of gates unlocks
extensive work.**

Work is the net decrease of mean occupation energy with unit gaps. The model permits
all-to-all controls. Extra working and spectator modes in the construction count toward
the battery size.

## What does an interaction buy?

Gaussian rotations preserve the degree of a Majorana monomial. A quartic rotation can
reduce it by two. Parallel rotations can replace triples of indices simultaneously.
Running the process down to degree two converts hidden correlations into an ordinary
occupation imbalance.

## Read the argument

- [Model, main result and example](science/README.md)
- [Exact activation by reducing correlation degree](science/activation.md)
- [A full-rank battery and a parity-preserving discharge](science/battery.md)
- [Sparse wiring and continuous interaction strength](science/cost.md)
- [Learning map and guided reading](learning/README.md)
- [Related results and bibliography](references/README.md)
- [Question index](llms.txt)

## Reproduce the checks

Simulate interacting Majoranas, a conditional parity-preserving flip and reversible
binary arithmetic. Run these commands from the project root with Python 3.12.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

See the [verification guide](verification/README.md) for the comparison and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
