"""Small numerical helpers for the special-relativity notebooks."""

from __future__ import annotations

import numpy as np
import numpy.typing as npt


ArrayLike = npt.ArrayLike


def _validated_beta(beta: ArrayLike) -> npt.NDArray[np.float64]:
    """Return finite dimensionless speeds satisfying ``abs(beta) < 1``."""
    values = np.asarray(beta, dtype=float)
    if not np.all(np.isfinite(values)):
        raise ValueError("beta must contain only finite values")
    if np.any(np.abs(values) >= 1.0):
        raise ValueError("beta must satisfy abs(beta) < 1")
    return values


def lorentz_factor(beta: ArrayLike) -> npt.NDArray[np.float64]:
    """Compute the Lorentz factor for the dimensionless speed ``beta``.

    The factored denominator avoids forming ``1 - beta**2`` directly, which
    loses more information when ``beta`` is close to one.
    """
    values = _validated_beta(beta)
    return 1.0 / np.sqrt((1.0 - values) * (1.0 + values))


def lorentz_boost(beta: ArrayLike) -> npt.NDArray[np.float64]:
    """Return boost matrices for coordinates ordered as ``(ct, x)``."""
    values = _validated_beta(beta)
    gamma = lorentz_factor(values)
    matrices = np.empty(values.shape + (2, 2), dtype=float)
    matrices[..., 0, 0] = gamma
    matrices[..., 0, 1] = -gamma * values
    matrices[..., 1, 0] = -gamma * values
    matrices[..., 1, 1] = gamma
    return matrices


def transform_events(events: ArrayLike, beta: ArrayLike) -> npt.NDArray[np.float64]:
    """Apply boosts to events whose final axis contains ``(ct, x)``."""
    coordinates = np.asarray(events, dtype=float)
    if coordinates.ndim == 0 or coordinates.shape[-1] != 2:
        raise ValueError("events must have a final axis of length 2")
    if not np.all(np.isfinite(coordinates)):
        raise ValueError("events must contain only finite values")
    return np.einsum("...ij,...j->...i", lorentz_boost(beta), coordinates)


def spacetime_interval(events: ArrayLike) -> npt.NDArray[np.float64]:
    """Return the squared interval ``(ct)**2 - x**2`` for each event."""
    coordinates = np.asarray(events, dtype=float)
    if coordinates.ndim == 0 or coordinates.shape[-1] != 2:
        raise ValueError("events must have a final axis of length 2")
    return coordinates[..., 0] ** 2 - coordinates[..., 1] ** 2


def energy_momentum_invariant(
    energy: ArrayLike, momentum: ArrayLike, *, speed_of_light: float = 1.0
) -> npt.NDArray[np.float64]:
    """Return ``E**2 - (p*c)**2`` in mutually consistent units."""
    if not np.isfinite(speed_of_light) or speed_of_light <= 0.0:
        raise ValueError("speed_of_light must be finite and positive")
    energy_values = np.asarray(energy, dtype=float)
    momentum_values = np.asarray(momentum, dtype=float)
    return energy_values**2 - (momentum_values * speed_of_light) ** 2
