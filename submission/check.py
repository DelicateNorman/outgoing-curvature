"""Symbolic controls: metric, half-density pullback and escape estimates."""

import sympy as S
from fractions import Fraction as Q

x, y, r = S.symbols("x y r", real=True)
a = [x, y]
m = S.Function("m")(x, y)


# Derive R^x_{y x y} from the Christoffel symbols in Cartesian coordinates.
def D(i, j):
    return int(i == j)


def G(i, j, k):
    return (
        D(i, k) * m.diff(a[j]) + D(i, j) * m.diff(a[k]) - D(j, k) * m.diff(a[i])
    ) / (2 * m)


R = (
    G(0, 1, 1).diff(x)
    - G(0, 0, 1).diff(y)
    + sum(G(0, 0, j) * G(j, 1, 1) - G(0, 1, j) * G(j, 0, 1) for j in range(2))
)
lap = sum(S.log(m).diff(t, 2) for t in a)
assert S.cancel(R / m + lap / (2 * m)) == 0
assert S.cancel(R / m - lap / (2 * m)) != 0
# Compute -J^(-1/2) div(Jg grad(J^(-1/2)u)) one derivative direction at a time.
u, j, g = [S.Function(k)(r) for k in ("u", "J", "g")]


def change(v):
    return -(j * g * (v / S.sqrt(j)).diff(r)).diff(r) / S.sqrt(j)


assert S.simplify(change(u) + (g * u.diff(r)).diff(r) - u * change(1)) == 0
assert S.simplify(change(u) + (g * u.diff(r)).diff(r)) != 0
print(
    "curvature and half-density correction passed; wrong sign and missing potential detected"
)
# Verify the integrated identity by Euler variation: a divergence has zero
# variational derivative. Polarization then recovers complex-valued u.
z = S.Function("zeta")(x, y)
v = S.Function("v")(x, y)
F = [x * z, y * z]
grad = [v.diff(t) for t in a]
div = sum(F[i].diff(t) for i, t in enumerate(a))


def Lap(u):
    return sum(u.diff(t, 2) for t in a)


b = (div - z) / 2
M = sum(F[i] * grad[i] for i in range(2)) + b * v
lhs = 2 * (-Lap(v) - m * v) * M
rhs = sum(
    (2 * F[i].diff(t) - D(i, k) * z) * grad[i] * grad[k]
    for i in range(2)
    for k, t in enumerate(a)
)
rhs += (m * z + sum(F[i] * m.diff(t) for i, t in enumerate(a)) - Lap(b)) * v**2


def variation(q):
    return S.simplify(
        q.diff(v)
        - sum(q.diff(v.diff(t)).diff(t) for t in a)
        + sum(q.diff(v.diff(t, 2)).diff(t, 2) for t in a)
    )


assert variation(lhs - rhs) == 0
assert variation(lhs - rhs - Lap(b) * v**2) != 0
assert variation(lhs - rhs + 2 * m * z * v**2) != 0
print("integrated Rellich identity passed; two sign/omission controls rejected")
# Check dilation and waist independently via Poisson brackets and linearization.
p, q = S.symbols("p q")
H = (p * p + q * q) / m
rate = p * H.diff(p) + q * H.diff(q) - x * H.diff(x) - y * H.diff(y)
assert S.cancel(rate - H * (2 + (x * m.diff(x) + y * m.diff(y)) / m)) == 0
core = p * p + q * q / (1 + x * x)
A = S.Matrix([core.diff(p), -core.diff(x)]).jacobian([x, p]).subs({x: 0, p: 0})
assert A**2 == 4 * q**2 * S.eye(2)
print("escape derivative and squared transverse rate:", A[0, 1] * A[1, 0])
# 1.8 exponent series with exp(1.8)>5 via the degree-three sum.
assert 1 + Q(9, 5) + Q(9, 5) ** 2 / 2 + Q(9, 5) ** 3 / 6 > 5
assert 21 * Q(1, 5**20) / (1 - Q(1, 5)) < Q(1, 10**6)
# For d>=eta the least coefficient relative to s*d occurs at the largest |s*d|.
assert 2 / (1 + Q(1, 2) ** 2) ** 2 > 1
assert 2 / (1 + Q(1) ** 2) ** 2 < 1
# Stress the annular majorant with a=2: sum_{j,k} 4^(-j-k)2^max(j,k).
trunc = sum(Q(2 ** max(i, k), 4 ** (i + k)) for i in range(32) for k in range(32))
exact = 2 * (Q(1, 1 - Q(1, 2)) - Q(1, 4) / (1 - Q(1, 8))) / (1 - Q(1, 4)) - 1 / (
    1 - Q(1, 8)
)
assert 0 < exact - trunc < Q(1, 2**28)
print("tail bound, small angle, and dyadic sum passed; a=2 exact sum:", exact)
