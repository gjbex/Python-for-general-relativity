"""Dimensionless null-orbit helpers for the gravitational-lensing module."""

from __future__ import annotations

from typing import Any

import numpy as np
import numpy.typing as npt
from scipy.integrate import solve_ivp


ArrayLike = npt.ArrayLike
CAPTURED = "captured"
SCATTERED = "scattered"
UNDETERMINED = "undetermined"


def _validated_impact_parameter(impact_parameter: float) -> float:
    value = float(impact_parameter)
    if not np.isfinite(value) or value <= 0.0:
        raise ValueError("impact_parameter must be finite and positive")
    return value


def photon_rhs(phi: float, state: ArrayLike) -> npt.NDArray[np.float64]:
    """Return ``(du/dphi, d2u/dphi2)`` for a Schwarzschild null orbit."""
    del phi
    values = np.asarray(state, dtype=float)
    if values.shape != (2,) or not np.all(np.isfinite(values)):
        raise ValueError("state must contain finite values (u, du/dphi)")
    u, derivative = values
    return np.array([derivative, -u + 3.0 * u**2])


def photon_first_integral_residual(
    u: ArrayLike, derivative: ArrayLike, impact_parameter: float
) -> npt.NDArray[np.float64]:
    """Return the residual of ``u'^2 + u^2 - 2u^3 = 1/B^2``."""
    parameter = _validated_impact_parameter(impact_parameter)
    u_values = np.asarray(u, dtype=float)
    derivative_values = np.asarray(derivative, dtype=float)
    return (
        derivative_values**2
        + u_values**2
        - 2.0 * u_values**3
        - 1.0 / parameter**2
    )


def incoming_initial_state(
    impact_parameter: float, *, initial_u: float = 0.01
) -> npt.NDArray[np.float64]:
    """Map impact parameter ``B`` to an inward state at finite radius."""
    parameter = _validated_impact_parameter(impact_parameter)
    u0 = float(initial_u)
    if not np.isfinite(u0) or not 0.0 < u0 < 1.0 / 3.0:
        raise ValueError("initial_u must satisfy 0 < initial_u < 1/3")
    radicand = 1.0 / parameter**2 - u0**2 + 2.0 * u0**3
    if radicand <= 0.0:
        raise ValueError("impact parameter and initial_u do not define an incoming ray")
    return np.array([u0, np.sqrt(radicand)])


def integrate_photon(
    impact_parameter: float,
    *,
    initial_u: float = 0.01,
    phi_max: float = 60.0,
    rtol: float = 1.0e-10,
    atol: float = 1.0e-12,
    max_step: float = 0.05,
) -> tuple[Any, str]:
    """Integrate until horizon capture, outward escape, or ``phi_max``.

    ``B = b*c**2/(G*M)`` is the dimensionless impact parameter and
    ``u = G*M/(r*c**2)``. Capture is registered at the Schwarzschild horizon
    ``u=1/2``. Escape is registered just outside the finite starting radius on
    the outgoing branch. A trajectory that reaches neither event is explicitly
    classified as undetermined rather than guessed from its final state.
    """
    parameter = _validated_impact_parameter(impact_parameter)
    u0 = float(initial_u)
    initial_state = incoming_initial_state(parameter, initial_u=u0)
    if not np.isfinite(phi_max) or phi_max <= 0.0:
        raise ValueError("phi_max must be finite and positive")
    if not np.isfinite(rtol) or not np.isfinite(atol) or rtol <= 0.0 or atol <= 0.0:
        raise ValueError("rtol and atol must be finite and positive")
    if not np.isfinite(max_step) or max_step <= 0.0:
        raise ValueError("max_step must be finite and positive")

    def horizon_event(phi: float, state: ArrayLike) -> float:
        del phi
        return float(np.asarray(state)[0] - 0.5)

    horizon_event.direction = 1
    horizon_event.terminal = True

    escape_u = u0 * (1.0 - 1.0e-6)

    def escape_event(phi: float, state: ArrayLike) -> float:
        del phi
        return float(np.asarray(state)[0] - escape_u)

    escape_event.direction = -1
    escape_event.terminal = True

    solution = solve_ivp(
        photon_rhs,
        (0.0, phi_max),
        initial_state,
        events=(horizon_event, escape_event),
        dense_output=True,
        rtol=rtol,
        atol=atol,
        max_step=max_step,
        method="DOP853",
    )
    if not solution.success:
        raise RuntimeError(f"photon integration failed: {solution.message}")
    if solution.t_events[0].size:
        classification = CAPTURED
    elif solution.t_events[1].size:
        classification = SCATTERED
    else:
        classification = UNDETERMINED
    return solution, classification


def estimate_critical_impact_parameter(
    lower: float = 5.0,
    upper: float = 5.5,
    *,
    tolerance: float = 1.0e-6,
    initial_u: float = 0.01,
    phi_max: float = 60.0,
    rtol: float = 1.0e-10,
) -> tuple[float, float]:
    """Bisect a captured/scattered bracket and return estimate and half-width."""
    lower_value = _validated_impact_parameter(lower)
    upper_value = _validated_impact_parameter(upper)
    if lower_value >= upper_value:
        raise ValueError("require lower < upper")
    if not np.isfinite(tolerance) or tolerance <= 0.0:
        raise ValueError("tolerance must be finite and positive")

    lower_class = integrate_photon(
        lower_value, initial_u=initial_u, phi_max=phi_max, rtol=rtol, atol=rtol * 0.01
    )[1]
    upper_class = integrate_photon(
        upper_value, initial_u=initial_u, phi_max=phi_max, rtol=rtol, atol=rtol * 0.01
    )[1]
    if lower_class != CAPTURED or upper_class != SCATTERED:
        raise ValueError("the bracket must start with captured and end with scattered")

    while upper_value - lower_value > 2.0 * tolerance:
        midpoint = 0.5 * (lower_value + upper_value)
        midpoint_class = integrate_photon(
            midpoint,
            initial_u=initial_u,
            phi_max=phi_max,
            rtol=rtol,
            atol=rtol * 0.01,
        )[1]
        if midpoint_class == CAPTURED:
            lower_value = midpoint
        elif midpoint_class == SCATTERED:
            upper_value = midpoint
        else:
            raise RuntimeError(
                "classification remained undetermined; increase phi_max or loosen tolerance"
            )
    estimate = 0.5 * (lower_value + upper_value)
    return estimate, 0.5 * (upper_value - lower_value)
