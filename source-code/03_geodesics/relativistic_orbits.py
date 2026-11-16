"""Dimensionless timelike-orbit helpers for the geodesics module."""

from __future__ import annotations

from typing import Any

import numpy as np
import numpy.typing as npt
from scipy.integrate import solve_ivp


ArrayLike = npt.ArrayLike


def _validated_epsilon(epsilon: float) -> float:
    value = float(epsilon)
    if not np.isfinite(value) or value < 0.0:
        raise ValueError("epsilon must be finite and non-negative")
    return value


def orbit_rhs(
    phi: float, state: ArrayLike, epsilon: float
) -> npt.NDArray[np.float64]:
    """Return ``(dw/dphi, d2w/dphi2)`` for the dimensionless orbit equation."""
    del phi
    eps = _validated_epsilon(epsilon)
    values = np.asarray(state, dtype=float)
    if values.shape != (2,) or not np.all(np.isfinite(values)):
        raise ValueError("state must contain finite values (w, dw/dphi)")
    w, derivative = values
    return np.array([derivative, 1.0 - w + 3.0 * eps * w**2])


def orbit_invariant(
    w: ArrayLike, derivative: ArrayLike, epsilon: float
) -> npt.NDArray[np.float64]:
    """Return the conserved first integral of the dimensionless orbit ODE."""
    eps = _validated_epsilon(epsilon)
    w_values = np.asarray(w, dtype=float)
    derivative_values = np.asarray(derivative, dtype=float)
    return (
        0.5 * derivative_values**2
        + 0.5 * w_values**2
        - w_values
        - eps * w_values**3
    )


def perihelion_event(phi: float, state: ArrayLike, epsilon: float) -> float:
    """Return ``dw/dphi``; decreasing zero crossings are perihelia."""
    del phi, epsilon
    return float(np.asarray(state)[1])


perihelion_event.direction = -1
perihelion_event.terminal = False


def integrate_orbit(
    epsilon: float,
    eccentricity: float,
    *,
    orbit_count: int = 8,
    rtol: float = 1.0e-10,
    atol: float = 1.0e-12,
    max_step: float = 0.1,
) -> Any:
    """Integrate a bound orbit starting at a perihelion-like turning point.

    The Newtonian initial condition is ``w(0)=1+e`` and ``w'(0)=0``. For the
    relativistic case, the same values provide a controlled comparison rather
    than an assertion that ``e`` remains an exact relativistic orbital element.
    """
    eps = _validated_epsilon(epsilon)
    e = float(eccentricity)
    if not np.isfinite(e) or not 0.0 < e < 1.0:
        raise ValueError("eccentricity must satisfy 0 < eccentricity < 1")
    if not isinstance(orbit_count, int) or orbit_count < 1:
        raise ValueError("orbit_count must be a positive integer")
    if not np.isfinite(rtol) or not np.isfinite(atol) or rtol <= 0.0 or atol <= 0.0:
        raise ValueError("rtol and atol must be finite and positive")
    if not np.isfinite(max_step) or max_step <= 0.0:
        raise ValueError("max_step must be finite and positive")

    initial_w = 1.0 + e
    initial_acceleration = 1.0 - initial_w + 3.0 * eps * initial_w**2
    if initial_acceleration >= 0.0:
        raise ValueError(
            "the supplied parameters do not make the initial turning point a perihelion"
        )

    solution = solve_ivp(
        orbit_rhs,
        (0.0, 2.0 * np.pi * (orbit_count + 1.5)),
        np.array([initial_w, 0.0]),
        args=(eps,),
        events=perihelion_event,
        dense_output=True,
        rtol=rtol,
        atol=atol,
        max_step=max_step,
        method="DOP853",
    )
    if not solution.success:
        raise RuntimeError(f"orbit integration failed: {solution.message}")
    return solution


def perihelion_angles(solution: Any) -> npt.NDArray[np.float64]:
    """Return recorded perihelion angles, including the initial one at zero."""
    if not solution.success:
        raise RuntimeError(f"orbit integration failed: {solution.message}")
    if not solution.t_events or solution.t_events[0].size < 2:
        raise RuntimeError("fewer than two perihelia were detected")
    angles = np.asarray(solution.t_events[0], dtype=float)
    if not np.isclose(angles[0], 0.0, rtol=0.0, atol=1.0e-12):
        raise RuntimeError("the initial perihelion event was not recorded")
    return angles


def perihelion_advances(solution: Any) -> npt.NDArray[np.float64]:
    """Return the angular advance beyond ``2*pi`` for each complete orbit."""
    return np.diff(perihelion_angles(solution)) - 2.0 * np.pi


def weak_field_precession(epsilon: float) -> float:
    """Return the leading-order perihelion advance ``6*pi*epsilon``."""
    return 6.0 * np.pi * _validated_epsilon(epsilon)


def circular_orbit_residual(w: ArrayLike, epsilon: float) -> npt.NDArray[np.float64]:
    """Evaluate the circular-orbit equation ``1 - w + 3*epsilon*w**2``."""
    eps = _validated_epsilon(epsilon)
    values = np.asarray(w, dtype=float)
    return 1.0 - values + 3.0 * eps * values**2


def circular_orbit_reference(epsilon: float) -> npt.NDArray[np.float64]:
    """Return analytical positive circular-orbit roots as a reference."""
    eps = _validated_epsilon(epsilon)
    if eps == 0.0:
        return np.array([1.0])
    discriminant = 1.0 - 12.0 * eps
    if discriminant < 0.0:
        return np.array([], dtype=float)
    square_root = np.sqrt(discriminant)
    smaller = 2.0 / (1.0 + square_root)
    larger = (1.0 + square_root) / (6.0 * eps)
    if np.isclose(smaller, larger, rtol=1.0e-13, atol=0.0):
        return np.array([smaller])
    return np.array([smaller, larger])


def circular_stability_coefficient(w: ArrayLike, epsilon: float) -> npt.NDArray[np.float64]:
    """Return the linear coefficient in ``delta_w'' = coefficient*delta_w``."""
    eps = _validated_epsilon(epsilon)
    return -1.0 + 6.0 * eps * np.asarray(w, dtype=float)
