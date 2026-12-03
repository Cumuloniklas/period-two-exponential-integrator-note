#!/usr/bin/env python3
"""Focused checks for the fixed two-state counterexample."""

from math import exp, log


def q(p):
    return 1.0 / (1.0 + exp(8.0 * (p - 0.5)))


def step(p, r):
    return r * p + (1.0 - r) * q(p)


def period_function(p, r):
    return step(step(p, r), r) - p


def generator(p, lam):
    value = q(p)
    return [
        [-lam * (1.0 - value), lam * value],
        [lam * (1.0 - value), -lam * value],
    ]


def matrix_vector(matrix, vector):
    return [sum(matrix[i][j] * vector[j] for j in range(2)) for i in range(2)]


def exponential_action_taylor(matrix, h, vector):
    total = list(vector)
    term = list(vector)
    for k in range(1, 200):
        product = matrix_vector(matrix, term)
        term = [h * value / k for value in product]
        total = [total[i] + term[i] for i in range(2)]
        if max(abs(value) for value in term) < 1e-16:
            return total, k
    raise RuntimeError("Matrix-exponential Taylor action did not reach tolerance")


def main():
    lam = 1.0
    h = log(10.0) / lam
    r = exp(-lam * h)
    p_test = 0.55

    f_left = period_function(p_test, r)
    f_right = period_function(1.0, r)
    if not (f_left > 0.0 and f_right < 0.0):
        raise RuntimeError("The analytically certified period-function bracket failed numerically")

    print(f"target: lambda={lam:.1f}, h={h:.12f}, r={r:.12f}")
    print(f"F(0.55)={f_left:.15g}; F(1)={f_right:.15g}")

    matrix = generator(p_test, lam)
    y0 = [p_test, 1.0 - p_test]
    direct, terms = exponential_action_taylor(matrix, h, y0)
    scalar = [step(p_test, r), 1.0 - step(p_test, r)]
    matrix_error = max(abs(direct[i] - scalar[i]) for i in range(2))
    mass_error = abs(sum(direct) - 1.0)
    if matrix_error > 1e-13 or mass_error > 1e-13 or min(direct) < 0.0:
        raise RuntimeError("Direct matrix-exponential check failed")
    print(
        "direct expm action at p=0.55: "
        f"y1={direct[0]:.15g}, y2={direct[1]:.15g}, "
        f"terms={terms}, scalar-map error={matrix_error:.3e}, mass error={mass_error:.3e}"
    )

    lo, hi = 0.55, 1.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if period_function(mid, r) > 0.0:
            lo = mid
        else:
            hi = mid
    p_plus = 0.5 * (lo + hi)
    p_minus = step(p_plus, r)
    cycle_residual = max(
        abs(step(p_plus, r) - p_minus),
        abs(step(p_minus, r) - p_plus),
    )
    if cycle_residual > 1e-12:
        raise RuntimeError("Bisection cycle residual exceeded tolerance")
    print(
        f"bisection localization only: p+={p_plus:.12f}, p-={p_minus:.12f}, "
        f"cycle residual={cycle_residual:.3e}"
    )


if __name__ == "__main__":
    main()
