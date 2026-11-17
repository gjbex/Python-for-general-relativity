from __future__ import annotations

import numpy as np
import pytest
from scipy.integrate import cumulative_trapezoid, solve_ivp


def test_polarization_tensors_are_transverse_trace_free_and_orthogonal(waveforms) -> None:
    plus, cross = waveforms.polarization_tensors()
    direction = np.array([0.0, 0.0, 1.0])
    for tensor in (plus, cross):
        assert np.allclose(tensor, tensor.T)
        assert np.allclose(tensor @ direction, 0.0)
        assert abs(np.trace(tensor)) < 1.0e-15
        assert np.isclose(np.sum(tensor * tensor), 2.0)
    assert abs(np.sum(plus * cross)) < 1.0e-15


def test_quarter_turn_of_basis_mixes_plus_and_cross(waveforms) -> None:
    plus_0, cross_0 = waveforms.polarization_tensors()
    plus_45, cross_45 = waveforms.polarization_tensors(np.pi / 4.0)
    assert np.allclose(plus_45, cross_0, atol=2.0e-15)
    assert np.allclose(cross_45, -plus_0, atol=2.0e-15)


def test_ring_deformation_has_expected_plus_axes(waveforms) -> None:
    ring = waveforms.deform_ring(np.array([0.0, np.pi / 2.0, np.pi]), 0.2, 0.0)
    assert np.allclose(ring[0], [1.1, 0.0, 0.0])
    assert np.allclose(ring[1], [0.0, 0.9, 0.0], atol=1.0e-15)


def test_equal_mass_chirp_mass_reference(waveforms) -> None:
    component_mass = 20.0
    expected = component_mass / 2.0 ** (1.0 / 5.0)
    assert np.isclose(
        waveforms.chirp_mass(component_mass, component_mass), expected, rtol=1.0e-15
    )


def test_analytic_frequency_matches_numerical_integration(waveforms) -> None:
    mass_chirp = waveforms.chirp_mass(20.0, 15.0)
    start_frequency = 25.0
    end_frequency = 90.0
    duration = waveforms.time_between_frequencies(
        start_frequency, end_frequency, mass_chirp
    )
    times = np.linspace(0.0, duration, 300)
    analytic = waveforms.frequency_evolution(times, mass_chirp, start_frequency)

    solution = solve_ivp(
        lambda time, state: [waveforms.chirp_rate(state[0], mass_chirp)],
        (0.0, duration),
        [start_frequency],
        t_eval=times,
        rtol=2.0e-11,
        atol=1.0e-12,
        method="DOP853",
    )
    assert solution.success
    assert np.max(np.abs(solution.y[0] - analytic) / analytic) < 2.0e-10
    assert np.isclose(analytic[-1], end_frequency, rtol=2.0e-14)


def test_analytic_phase_matches_numerical_quadrature(waveforms) -> None:
    mass_chirp = waveforms.chirp_mass(12.0, 10.0)
    duration = waveforms.time_between_frequencies(30.0, 100.0, mass_chirp)
    times = np.linspace(0.0, duration, 20_001)
    frequency = waveforms.frequency_evolution(times, mass_chirp, 30.0)
    analytic = waveforms.phase_from_frequency(frequency, mass_chirp, 30.0)
    numerical = np.concatenate(
        ([0.0], cumulative_trapezoid(2.0 * np.pi * frequency, times))
    )
    assert np.max(np.abs(analytic - numerical)) < 2.0e-6


def test_generated_waveform_obeys_cutoff_sampling_and_phase_contract(waveforms) -> None:
    waveform = waveforms.generate_inspiral(
        20.0,
        15.0,
        start_frequency_hz=25.0,
        end_frequency_hz=100.0,
        sample_rate_hz=512.0,
        distance_mpc=200.0,
        inclination_rad=0.4,
    )
    assert np.all(np.diff(waveform.time) > 0.0)
    assert np.allclose(np.diff(waveform.time), 1.0 / waveform.sample_rate)
    assert np.all(np.diff(waveform.frequency) > 0.0)
    assert waveform.frequency[-1] <= 100.0
    assert 100.0 < waveform.sample_rate / 2.0
    assert 100.0 < waveform.cutoff_frequency
    assert np.all(np.isfinite(waveform.h_plus))
    assert np.all(np.isfinite(waveform.h_cross))


def test_generated_waveform_is_deterministic(waveforms) -> None:
    parameters = dict(
        start_frequency_hz=30.0,
        end_frequency_hz=80.0,
        sample_rate_hz=256.0,
        distance_mpc=150.0,
        inclination_rad=0.3,
    )
    first = waveforms.generate_inspiral(12.0, 10.0, **parameters)
    second = waveforms.generate_inspiral(12.0, 10.0, **parameters)
    for first_values, second_values in zip(first[:6], second[:6], strict=True):
        assert np.array_equal(first_values, second_values)


def test_generator_rejects_model_and_sampling_boundaries(waveforms) -> None:
    cutoff = waveforms.isco_frequency(40.0)
    with pytest.raises(ValueError, match="cutoff"):
        waveforms.generate_inspiral(
            20.0,
            20.0,
            start_frequency_hz=20.0,
            end_frequency_hz=1.01 * cutoff,
            sample_rate_hz=2048.0,
        )
    with pytest.raises(ValueError, match="Nyquist"):
        waveforms.generate_inspiral(
            20.0,
            20.0,
            start_frequency_hz=20.0,
            end_frequency_hz=100.0,
            sample_rate_hz=200.0,
        )


def test_one_sided_spectrum_recovers_bin_centred_sine_amplitude(waveforms) -> None:
    sample_rate = 512.0
    time = np.arange(512) / sample_rate
    signal = 1.7 * np.sin(2.0 * np.pi * 37.0 * time)
    frequencies, amplitude = waveforms.one_sided_amplitude_spectrum(
        signal, sample_rate
    )
    peak = np.argmax(amplitude)
    assert frequencies[peak] == 37.0
    assert np.isclose(amplitude[peak], 1.7, rtol=2.0e-14)


@pytest.mark.parametrize(
    "mass_1,mass_2",
    [(0.0, 10.0), (-1.0, 10.0), (np.nan, 10.0), (10.0, np.inf)],
)
def test_invalid_component_masses_are_rejected(waveforms, mass_1, mass_2) -> None:
    with pytest.raises(ValueError):
        waveforms.chirp_mass(mass_1, mass_2)
