"""Numerical helpers for the introductory Schwarzschild notebooks."""

from __future__ import annotations

import numpy as np
import numpy.typing as npt
from scipy.integrate import quad


ArrayLike = npt.ArrayLike


def _validated_schwarzschild_radius(schwarzschild_radius: float) -> float:
    value = float(schwarzschild_radius)
    if not np.isfinite(value) or value <= 0.0:
        raise ValueError("schwarzschild_radius must be finite and positive")
    return value


def gravitational_time_dilation(
    radius: ArrayLike, *, schwarzschild_radius: float = 1.0
) -> npt.NDArray[np.float64]:
    """Return ``d_tau / dt`` for a static Schwarzschild observer."""
    rs = _validated_schwarzschild_radius(schwarzschild_radius)
    radii = np.asarray(radius, dtype=float)
    if not np.all(np.isfinite(radii)) or np.any(radii <= rs):
        raise ValueError("static observers require finite radii greater than r_s")
    return np.sqrt(1.0 - rs / radii)


def proper_radial_integrand(
    radius: ArrayLike, *, schwarzschild_radius: float = 1.0
) -> npt.NDArray[np.float64]:
    """Return ``1 / sqrt(1 - r_s/r)`` in the Schwarzschild exterior."""
    rs = _validated_schwarzschild_radius(schwarzschild_radius)
    radii = np.asarray(radius, dtype=float)
    if not np.all(np.isfinite(radii)) or np.any(radii <= rs):
        raise ValueError("the integrand requires finite radii greater than r_s")
    return 1.0 / np.sqrt(1.0 - rs / radii)


def _proper_distance_primitive(radius: ArrayLike, rs: float) -> npt.NDArray[np.float64]:
    radii = np.asarray(radius, dtype=float)
    return np.sqrt(radii * (radii - rs)) + rs * np.arccosh(np.sqrt(radii / rs))


def proper_radial_distance_analytic(
    inner_radius: ArrayLike,
    outer_radius: ArrayLike,
    *,
    schwarzschild_radius: float = 1.0,
) -> npt.NDArray[np.float64]:
    """Return the analytical proper distance between exterior radii."""
    rs = _validated_schwarzschild_radius(schwarzschild_radius)
    inner = np.asarray(inner_radius, dtype=float)
    outer = np.asarray(outer_radius, dtype=float)
    if (
        not np.all(np.isfinite(inner))
        or not np.all(np.isfinite(outer))
        or np.any(inner < rs)
        or np.any(outer < inner)
    ):
        raise ValueError("require finite radii with r_s <= inner <= outer")
    return _proper_distance_primitive(outer, rs) - _proper_distance_primitive(inner, rs)


def proper_radial_distance_numeric(
    inner_radius: float,
    outer_radius: float,
    *,
    schwarzschild_radius: float = 1.0,
    epsabs: float = 1.0e-11,
    epsrel: float = 1.0e-11,
) -> tuple[float, float]:
    """Integrate proper radial distance and return ``(value, error_estimate)``."""
    rs = _validated_schwarzschild_radius(schwarzschild_radius)
    inner = float(inner_radius)
    outer = float(outer_radius)
    if not np.isfinite(inner) or not np.isfinite(outer) or inner < rs or outer < inner:
        raise ValueError("require finite radii with r_s <= inner <= outer")
    if inner == outer:
        return 0.0, 0.0

    def integrand(radius: float) -> float:
        return 1.0 / np.sqrt(1.0 - rs / radius)

    return quad(integrand, inner, outer, epsabs=epsabs, epsrel=epsrel, limit=200)


def flamm_height(
    radius: ArrayLike, *, schwarzschild_radius: float = 1.0, branch: int = 1
) -> npt.NDArray[np.float64]:
    """Return one branch of Flamm's embedding height."""
    rs = _validated_schwarzschild_radius(schwarzschild_radius)
    radii = np.asarray(radius, dtype=float)
    if not np.all(np.isfinite(radii)) or np.any(radii < rs):
        raise ValueError("Flamm's embedding requires finite radii r >= r_s")
    if branch not in {-1, 1}:
        raise ValueError("branch must be either -1 or 1")
    return branch * 2.0 * np.sqrt(rs * (radii - rs))
