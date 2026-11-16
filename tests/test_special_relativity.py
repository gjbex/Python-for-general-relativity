from __future__ import annotations

import numpy as np
import pytest


def test_lorentz_factor_known_values(special_relativity) -> None:
    result = special_relativity.lorentz_factor([0.0, 0.6])
    np.testing.assert_allclose(result, [1.0, 1.25], rtol=0.0, atol=1.0e-14)


@pytest.mark.parametrize("beta", [-1.0, 1.0, 1.1, np.nan, np.inf])
def test_lorentz_factor_rejects_invalid_speeds(special_relativity, beta) -> None:
    with pytest.raises(ValueError):
        special_relativity.lorentz_factor(beta)


def test_boost_preserves_minkowski_metric(special_relativity) -> None:
    metric = np.diag([1.0, -1.0])
    boost = special_relativity.lorentz_boost(0.8)
    np.testing.assert_allclose(boost.T @ metric @ boost, metric, atol=2.0e-15)


def test_batch_transform_preserves_interval(special_relativity) -> None:
    events = np.array([[10.0, 2.0], [5.0, -3.0], [4.0, 4.0]])
    transformed = special_relativity.transform_events(events, 0.6)
    np.testing.assert_allclose(
        special_relativity.spacetime_interval(transformed),
        special_relativity.spacetime_interval(events),
        rtol=2.0e-14,
        atol=2.0e-14,
    )


def test_energy_momentum_invariant(special_relativity) -> None:
    mass = 2.0
    speed_of_light = 3.0
    momentum = np.array([0.0, 4.0, 10.0])
    rest_energy = mass * speed_of_light**2
    energy = np.sqrt((momentum * speed_of_light) ** 2 + rest_energy**2)
    invariant = special_relativity.energy_momentum_invariant(
        energy, momentum, speed_of_light=speed_of_light
    )
    np.testing.assert_allclose(invariant, rest_energy**2, rtol=2.0e-15)
