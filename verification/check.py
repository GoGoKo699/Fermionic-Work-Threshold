"""Direct tests of the Majorana pulses and the reversible parity circuit."""
from itertools import product
import numpy as np

N = 8
DIM = 1 << N
IDENTITY = np.eye(DIM)


def majorana(index):
    result = np.zeros((DIM, DIM), complex)
    mode, imaginary = divmod(index, 2)
    for word in range(DIM):
        sign = (-1)**((word & ((1 << mode) - 1)).bit_count())
        phase = 1j * (-1)**((word >> mode) & 1) if imaginary else 1.0
        result[word ^ (1 << mode), word] = sign * phase
    return result


operators = [majorana(i) for i in range(2 * N)]


def pulse(i, j, k, ell):
    product4 = operators[i] @ operators[j] @ operators[k] @ operators[ell]
    return (IDENTITY - 1j * product4) / np.sqrt(2)


def covariance(rho):
    first = np.stack([(rho @ x).ravel() for x in operators])
    second = np.stack([x.T.ravel() for x in operators])
    return np.real(1j * (first @ second.T - np.eye(2 * N)))


def test_activation():
    # The first four occupations have even parity and all other bits are uniform.
    rho = np.diag([2 / DIM if (s & 15).bit_count() % 2 == 0 else 0 for s in range(DIM)])
    gates = [IDENTITY, pulse(0, 1, 2, 8), pulse(3, 4, 5, 9), pulse(6, 7, 8, 10)]
    for count, gate in enumerate(gates):
        rho = gate @ rho @ gate.conj().T
        matrix = covariance(rho)
        # Only one bilinear can be polarized here. Its orientation can be chosen.
        signal = np.linalg.svd(matrix, compute_uv=False).sum() / 4
        assert abs(signal - (0.5 if count == 3 else 0)) < 1e-10
        print(f"Quartic count {count}, Gaussian work {signal:.6f}")


def test_pair_flip():
    q = operators[2] @ operators[4]
    z = -1j * operators[0] @ operators[1]
    gate = ((IDENTITY + q) @ (IDENTITY - z @ q)) / 2
    actual = np.argmax(abs(gate), axis=0).tolist()
    assert actual == [word ^ 6 if word & 1 else word for word in range(DIM)]
    assert np.allclose(np.max(abs(gate), axis=0), 1.0)


def parity(y, target, borrowed):
    for source in (y, [0] * len(y)):
        v = borrowed.copy()
        v[0] ^= source[0] ^ source[1]
        v[1] ^= v[0] ^ source[2]
        target ^= v[1]
        v[1] ^= v[0] ^ source[2]
        v[0] ^= source[0] ^ source[1]
        assert v == borrowed
    return target


if __name__ == "__main__":
    test_activation()
    test_pair_flip()
    for bits in product([0, 1], repeat=6):
        y, initial, borrowed = bits[:3], bits[3], list(bits[4:])
        assert parity(y, initial, borrowed) == (initial ^ y[0] ^ y[1] ^ y[2])
    print("All 256 controlled flips and 64 borrowed-register cases passed.")
