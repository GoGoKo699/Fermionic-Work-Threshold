# Reproducing the checks

Simulate interacting Majoranas, a conditional parity-preserving flip and reversible
binary arithmetic.

## Run locally

From the project root in a Python 3.12 environment, install the
[tested dependencies](requirements.txt) and run [the program](check.py). The calculations
need no data files.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Comparison

The eight-mode test constructs Majorana matrices explicitly in an occupation basis. It
tracks the covariance after each quartic pulse. The test also checks a conditional
two-mode flip on every basis vector and verifies all 64 inputs of a small reversible XOR
circuit with arbitrary borrowed bits.

## What to expect

The covariance yields zero Gaussian work after zero, one and two pulses and one half of a
gap after three, to tolerance 10⁻¹⁰. Each conditional flip acts on the intended
occupations. All 64 offset tests pass. These finite checks do not establish the existence
of good wirings at arbitrarily large sizes.

The [proof](../science/README.md) gives the full validity conditions.

[Project overview](../README.md) · [Learning map](../learning/README.md)
