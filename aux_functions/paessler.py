"""
Pässler's dispersion-related band gap model.

R. Pässler, "Dispersion-related description of temperature dependencies of
band gaps in semiconductors," Phys. Rev. B 66, 085201 (2002), Eq. (23):

    E(T) = E(0) - alpha*Theta * { (1 - 3D^2) / (exp(Theta/T) - 1)
           + (3D^2/2) * [ (1 + c2 x^2 + c3 x^3 + c4 x^4 + x^6)^(1/6) - 1 ] }

with x = 2T/Theta, c2 = pi^2 / (3(1 + D^2)), c3 = (3D^2 - 1)/4, c4 = 8/3
(Eqs. 21-22). Valid for dispersion coefficients 0 <= D <~ 3/4.
"""

import numpy as np


def paessler_shift(T, alpha, theta, delta):
    """Gap shift E(T) - E(0) in eV (negative for a shrinking gap).

    T in K, alpha in eV/K, theta in K, delta dimensionless.
    """
    T = np.asarray(T, dtype=float)
    D2 = delta ** 2
    x = 2 * T / theta
    c2 = np.pi ** 2 / (3 * (1 + D2))
    c3 = (3 * D2 - 1) / 4
    c4 = 8 / 3
    with np.errstate(divide="ignore", over="ignore"):
        bose = 1 / np.expm1(theta / T)  # -> 0 as T -> 0
    root = (1 + c2 * x**2 + c3 * x**3 + c4 * x**4 + x**6) ** (1 / 6) - 1
    return -alpha * theta * ((1 - 3 * D2) * bose + 1.5 * D2 * root)
