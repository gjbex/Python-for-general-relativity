from __future__ import annotations

import numpy as np
import pytest


def test_newtonian_limit_matches_kepler_orbit(relativistic_orbits) -> None:
    eccentricity = 0.2
    solution = relativistic_orbits.integrate_orbit(
        0.0,
        eccentricity,
        orbit_count=1,
        rtol=1.0e-11,
        atol=1.0e-13,
        max_step=0.05,
    )
    phi = np.linspace(0.0, 2.0 * np.pi, 401)
    expected = 1.0 + eccentricity * np.cos(phi)
    np.testing.assert_allclose(solution.sol(phi)[0], expected, rtol=0.0, atol=2.0e-11)


def test_orbit_invariant_is_conserved(relativistic_orbits) -> None:
    epsilon = 0.005
    solution = relativistic_orbits.integrate_orbit(
        epsilon, 0.2, orbit_count=5, rtol=1.0e-10, atol=1.0e-12
    )
    invariant = relativistic_orbits.orbit_invariant(
        solution.y[0], solution.y[1], epsilon
    )
    assert np.ptp(invariant) < 2.0e-11


def test_weak_field_precession_agrees_with_leading_order(relativistic_orbits) -> None:
    epsilon = 1.0e-4
    solution = relativistic_orbits.integrate_orbit(
        epsilon,
        0.2,
        orbit_count=8,
        rtol=1.0e-11,
        atol=1.0e-13,
        max_step=0.05,
    )
    measured = np.median(relativistic_orbits.perihelion_advances(solution))
    expected = relativistic_orbits.weak_field_precession(epsilon)
    np.testing.assert_allclose(measured, expected, rtol=1.0e-3, atol=2.0e-8)


@pytest.mark.parametrize("epsilon", [0.0, 0.005, 0.02, 1.0 / 12.0])
def test_circular_reference_roots_satisfy_original_equation(
    relativistic_orbits, epsilon
) -> None:
    roots = relativistic_orbits.circular_orbit_reference(epsilon)
    residuals = relativistic_orbits.circular_orbit_residual(roots, epsilon)
    np.testing.assert_allclose(residuals, 0.0, rtol=0.0, atol=3.0e-13)


def test_circular_roots_have_expected_stability(relativistic_orbits) -> None:
    epsilon = 0.02
    roots = relativistic_orbits.circular_orbit_reference(epsilon)
    coefficients = relativistic_orbits.circular_stability_coefficient(roots, epsilon)
    assert coefficients[0] < 0.0
    assert coefficients[1] > 0.0


@pytest.mark.parametrize(
    "epsilon,eccentricity",
    [(-1.0e-3, 0.2), (0.0, 0.0), (0.0, 1.0), (0.1, 0.01)],
)
def test_invalid_orbit_parameters_are_rejected(
    relativistic_orbits, epsilon, eccentricity
) -> None:
    with pytest.raises(ValueError):
        relativistic_orbits.integrate_orbit(epsilon, eccentricity)
