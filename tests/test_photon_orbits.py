from __future__ import annotations

import numpy as np
import pytest


def test_impact_parameter_maps_to_first_integral(photon_orbits) -> None:
    impact_parameter = 6.0
    state = photon_orbits.incoming_initial_state(impact_parameter, initial_u=0.01)
    residual = photon_orbits.photon_first_integral_residual(
        state[0], state[1], impact_parameter
    )
    assert abs(residual) < 2.0e-17


@pytest.mark.parametrize(
    "impact_parameter,expected",
    [(5.0, "captured"), (5.5, "scattered")],
)
def test_trajectory_classification(photon_orbits, impact_parameter, expected) -> None:
    solution, classification = photon_orbits.integrate_photon(impact_parameter)
    assert solution.success
    assert classification == expected


def test_null_first_integral_is_conserved(photon_orbits) -> None:
    impact_parameter = 6.0
    solution, classification = photon_orbits.integrate_photon(
        impact_parameter, rtol=1.0e-10, atol=1.0e-12
    )
    assert classification == photon_orbits.SCATTERED
    residual = photon_orbits.photon_first_integral_residual(
        solution.y[0], solution.y[1], impact_parameter
    )
    assert np.max(np.abs(residual)) < 2.0e-11


def test_critical_impact_parameter_matches_exact_reference(photon_orbits) -> None:
    estimate, half_width = photon_orbits.estimate_critical_impact_parameter(
        tolerance=2.0e-6, phi_max=45.0, rtol=1.0e-9
    )
    exact = 3.0 * np.sqrt(3.0)
    assert abs(estimate - exact) <= half_width


def test_short_integration_is_undetermined_near_threshold(photon_orbits) -> None:
    exact = 3.0 * np.sqrt(3.0)
    _, classification = photon_orbits.integrate_photon(
        exact * (1.0 + 1.0e-8), phi_max=8.0
    )
    assert classification == photon_orbits.UNDETERMINED


@pytest.mark.parametrize("impact_parameter", [0.0, -1.0, np.nan, np.inf])
def test_invalid_impact_parameters_are_rejected(photon_orbits, impact_parameter) -> None:
    with pytest.raises(ValueError):
        photon_orbits.incoming_initial_state(impact_parameter)
