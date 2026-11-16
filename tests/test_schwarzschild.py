from __future__ import annotations

import numpy as np
import pytest


def test_time_dilation_has_correct_large_radius_limit(schwarzschild) -> None:
    result = schwarzschild.gravitational_time_dilation(1.0e12)
    np.testing.assert_allclose(result, 1.0, rtol=0.0, atol=6.0e-13)


@pytest.mark.parametrize("radius", [0.5, 1.0, np.nan, np.inf])
def test_static_observer_domain_is_enforced(schwarzschild, radius) -> None:
    with pytest.raises(ValueError):
        schwarzschild.gravitational_time_dilation(radius)


@pytest.mark.parametrize("inner,outer", [(1.0, 2.0), (1.001, 3.0), (4.0, 10.0)])
def test_numeric_proper_distance_matches_analytic(schwarzschild, inner, outer) -> None:
    numeric, estimated_error = schwarzschild.proper_radial_distance_numeric(inner, outer)
    analytic = schwarzschild.proper_radial_distance_analytic(inner, outer)
    np.testing.assert_allclose(numeric, analytic, rtol=2.0e-11, atol=2.0e-11)
    assert estimated_error < 1.0e-8


def test_proper_distance_exceeds_coordinate_distance(schwarzschild) -> None:
    inner, outer = 1.1, 2.1
    proper, _ = schwarzschild.proper_radial_distance_numeric(inner, outer)
    assert proper > outer - inner


def test_flamm_height_has_two_symmetric_branches(schwarzschild) -> None:
    radii = np.array([1.0, 2.0, 5.0])
    upper = schwarzschild.flamm_height(radii, branch=1)
    lower = schwarzschild.flamm_height(radii, branch=-1)
    np.testing.assert_allclose(upper, -lower)
    assert upper[0] == 0.0
